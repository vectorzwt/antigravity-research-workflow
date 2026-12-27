---
name: init-project
description: >-
  Scaffolds a new or existing long-term research project with concise AGENTS.md, PROJECT.md, layered docs/ ledgers (ideas, decisions, experiments, paper_map), and modular .agents/rules/ following Antigravity best practices.
  Use when starting a long-term research project or standardizing an unstructured research repository.
  Don't use for temporary scratch directories, pure output folders, multi-project aggregator parent folders, or updating an already-initialized project (use sync-project instead).
---

# Initialize Research Project Architecture

Bootstrap a clean, low-bloat, Antigravity-native project memory and guardrail layout grounded in the repository's actual contents.

## Steps

1. **Inspect before writing (read-only)**: List the workspace root (and any attached folders in multi-folder projects), check for existing `AGENTS.md`, `GEMINI.md`, `PROJECT.md`, `.agents/`, `docs/`, scripts, and design notes.
2. **Guard scope & confirm**:
   - Never initialize inside a multi-project aggregator parent directory, temporary folder, or raw output folder.
   - If the workspace has multiple folders (e.g., data/training + evaluation) or uses remote GPU servers, briefly confirm with the user which folder is the **single `PROJECT.md` anchor** and record the SSH host alias/paths if known (never guess unverified paths).
   - If scattered historical design/handoff `.md` files exist at root, ask whether to archive them into `docs/archive/` before moving anything.
3. **Scaffold core files**: Use the bundled starter templates in `./resources/templates/` (falling back to `../../templates/` if absent) as reference (adapting them strictly to verified local facts—never leave fake metrics):
   - Root `AGENTS.md` (≤ 30 lines, using `@PROJECT.md` and `@docs/...` pointers with surrounding spaces; never inline bulky docs with `@[label](path)`).
   - Root `PROJECT.md` (≤ 100 lines: SSOT notice, Current Snapshot, Milestone Table, Docs Navigation, Frozen Assets/SHA-256 if any, and Remote Compute Map if applicable).
   - `docs/ideas.md`, `docs/decisions.md`, `docs/experiments.md`, `docs/paper_map.md`.
   - Flat 1-level `.agents/rules/`: `experiment-integrity.md` (`trigger: glob`), `paper-writing.md` (`trigger: glob`), `submission-audit.md` (`trigger: manual`).
   - For multi-folder projects: place a short secondary `AGENTS.md` (pointing to the primary `PROJECT.md` anchor—never create a second `PROJECT.md`) and `.agents/rules.json` inheriting shared integrity rules.
4. **Verify**: Confirm every `.agents/rules/*.md` has valid YAML frontmatter (quoted `*`-leading globs), no broken paths were introduced, and summarize all created files for the user.
