---
name: sync-project
description: >-
  Incrementally synchronizes verified research decisions, rejected ideas, local milestone experiments, and milestone status into a project's PROJECT.md and docs/ after a working session or milestone.
  Use when wrapping up a discussion, phase transition, or major update to keep project memory current and concise.
  Don't use for initializing an unconfigured project (use init-project instead), pulling/logging remote GPU experiment runs (use log-remote-exp instead), auditing paper numbers against logs (use paper-trace instead), or capturing agent behavior/workflow corrections (use /learn instead).
---

# Sync Project Memory

Keep the project's local `PROJECT.md` (single source of truth) and `docs/` up to date without turning them into bloated logs.

## Steps

1. **Locate anchor docs**: Read `PROJECT.md` in the project root (for multi-folder projects, use the designated primary anchor stated in `AGENTS.md`). Check which `docs/` files exist (`ideas.md`, `decisions.md`, `experiments.md`, `paper_map.md`).
2. **Distill durable changes only**: Extract from the current session or verified workspace files:
   - New or revised research hypotheses / rejected ideas with concrete rationale (`docs/ideas.md`)
   - Method, data, schema, or metric-protocol decisions with date and evidence (`docs/decisions.md`)
   - Verified local milestone experiment results with exact script/output paths (`docs/experiments.md`; for remote SSH runs use `log-remote-exp`)
   - Milestone status transitions, current main focus, and top 1–3 blockers (`PROJECT.md`)
3. **Filter out noise**: Never write temporary debugging attempts, failed trial-and-error steps, routine shell commands, or raw logs into `PROJECT.md` or `docs/`.
4. **Enforce slimness**: Keep `PROJECT.md` concise (target ~80–120 lines). Move detailed specs, patch histories, or long runbooks into dedicated `docs/` files and link them in `PROJECT.md`'s navigation table.
5. **Preserve invariants**: Never silently alter frozen baselines, SHA-256 fingerprints, or deprecated-doc warnings unless explicitly confirmed by the user and verified on disk.
6. **Write order & verify**: Write `docs/*.md` updates first and refresh `PROJECT.md` last so file timestamps stay cleanly ordered. Review the updated `PROJECT.md` and `docs/` for contradictions (ensure no outdated status remains) and summarize the exact files and sections updated.
