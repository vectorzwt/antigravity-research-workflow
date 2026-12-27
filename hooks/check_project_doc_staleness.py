"""Read-only Antigravity SessionStart hook: warn if core docs/*.md are newer than PROJECT.md."""

from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import urllib.parse

STALE_GRACE_SECONDS = 300.0
MAX_PARENT_DEPTH = 4
MAX_AGENTS_BYTES = 16384
CORE_STATUS_DOCS = frozenset({"experiments.md", "decisions.md", "paper_map.md", "ideas.md"})
ANCHOR_BACKTICK_RE = re.compile(
    r"`((?:[A-Za-z]:[\\/]|~/|/)[^`*\"'<>|\r\n]+?[\\/]PROJECT\.md)`"
)
ANCHOR_RE = re.compile(
    r"(?:[A-Za-z]:[\\/]|~/|/)[^\s`*\"'<>|]+?[\\/]PROJECT\.md"
)


def _normalize_path(raw: str) -> Path | None:
    if not raw or not isinstance(raw, str):
        return None
    text = raw.strip()
    if text.lower().startswith("file://"):
        parsed = urllib.parse.urlparse(text)
        netloc = urllib.parse.unquote(parsed.netloc or "")
        path_str = urllib.parse.unquote(parsed.path or "")
        if netloc and netloc.lower() != "localhost":
            text = f"//{netloc}{path_str}"
        else:
            if os.name == "nt" and len(path_str) >= 3 and path_str[0] == "/" and path_str[2] == ":":
                path_str = path_str[1:]
            text = path_str
    else:
        text = os.path.expanduser(text)
    try:
        return Path(os.path.normpath(text))
    except OSError:
        return None


def _fmt_ts(ts: float) -> str:
    return dt.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M")


def _resolve_project_roots(ws: Path) -> list[Path]:
    """Find enclosing PROJECT.md (up to MAX_PARENT_DEPTH) or follow secondary AGENTS.md anchor."""
    cur = ws if ws.is_dir() else ws.parent
    for _ in range(MAX_PARENT_DEPTH + 1):
        if (cur / "PROJECT.md").is_file():
            return [cur]
        parent = cur.parent
        if parent == cur:
            break
        cur = parent

    agents_md = (ws if ws.is_dir() else ws.parent) / "AGENTS.md"
    roots: list[Path] = []
    try:
        if agents_md.is_file() and agents_md.stat().st_size <= MAX_AGENTS_BYTES:
            body = agents_md.read_text(encoding="utf-8", errors="ignore")
            matches = ANCHOR_BACKTICK_RE.findall(body) + ANCHOR_RE.findall(body)
            for match in matches:
                p = Path(os.path.normpath(os.path.expanduser(match.strip())))
                if p.is_file():
                    roots.append(p.parent)
    except OSError:
        pass
    return roots


def _check_project_root(root: Path) -> str | None:
    project_md = root / "PROJECT.md"
    docs_dir = root / "docs"
    if not project_md.is_file() or not docs_dir.is_dir():
        return None
    try:
        proj_mtime = project_md.stat().st_mtime
    except OSError:
        return None

    newer: list[tuple[float, str]] = []
    try:
        with os.scandir(docs_dir) as it:
            for entry in it:
                if not entry.is_file() or entry.name.lower() not in CORE_STATUS_DOCS:
                    continue
                try:
                    mtime = entry.stat().st_mtime
                except OSError:
                    continue
                if mtime - proj_mtime > STALE_GRACE_SECONDS:
                    newer.append((mtime, entry.name))
    except OSError:
        return None

    if not newer:
        return None

    newer.sort(reverse=True)
    shown = [f"docs/{name} ({_fmt_ts(ts)})" for ts, name in newer]
    return f"- {project_md} ({_fmt_ts(proj_mtime)}) lags behind: {', '.join(shown)}"


def main() -> None:
    try:
        raw_in = sys.stdin.read()
        payload = json.loads(raw_in) if raw_in.strip() else {}
        if not isinstance(payload, dict):
            print("{}")
            return

        candidates: list[str] = []
        ws_list = payload.get("workspacePaths")
        if isinstance(ws_list, list):
            candidates.extend(x for x in ws_list if isinstance(x, str))
        cwd = payload.get("cwd")
        if isinstance(cwd, str) and cwd:
            candidates.append(cwd)

        seen_roots: set[str] = set()
        findings: list[str] = []
        for raw in candidates:
            ws = _normalize_path(raw)
            if ws is None:
                continue
            for root in _resolve_project_roots(ws):
                try:
                    key = os.path.normcase(str(root.resolve()))
                except OSError:
                    key = os.path.normcase(str(root))
                if key in seen_roots:
                    continue
                seen_roots.add(key)
                note = _check_project_root(root)
                if note:
                    findings.append(note)

        if not findings:
            print("{}")
            return

        msg = (
            "[Project Doc Sync Reminder] `PROJECT.md` is older than core `docs/` ledger updates:\n"
            + "\n".join(findings)
            + "\nDo not interrupt urgent tasks; when wrapping up a milestone or summarizing status, "
              "verify the newer docs and refresh `PROJECT.md` (or suggest `/sync-project`)."
        )
        print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": msg}}]}, ensure_ascii=False))
    except Exception:
        print("{}")


if __name__ == "__main__":
    main()
