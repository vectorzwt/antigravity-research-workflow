---
name: log-remote-exp
description: >-
  Inspects completed remote GPU training or evaluation runs over SSH and records verified milestone metrics, configs, and log paths into local docs/experiments.md, docs/paper_map.md, and PROJECT.md.
  Use when a formal baseline, ablation, or evaluation run finishes on a remote server and needs traceable local documentation.
  Don't use for initializing a new project (use init-project instead), general roadmap/idea sync without new experiment runs (use sync-project instead), manuscript claim auditing (use paper-trace instead), or submitting/debugging active training jobs.
---

# Log Remote Experiment

Maintain local `docs/experiments.md` as the traceable experiment ledger while leaving heavy checkpoints and raw logs on remote GPU servers.

## Steps

1. **Read local protocol first**: Check the project's `PROJECT.md` (Remote Compute Map) and `docs/decisions.md` to confirm the SSH host alias, remote paths, and locked evaluation protocol.
2. **Verify remote artifacts (read-only)**: Run read-only SSH commands to inspect the actual run directory on the remote host:
   - Resolved config / hyperparameters and key script version (or git commit if available)
   - Final/best evaluation metrics directly from saved logs, JSON/CSV summaries, or stdout logs
   - Exact absolute remote paths to logs and checkpoints
   - Never rely on memory or unverified chat numbers; if a run is incomplete or failed, record or report honestly without cherry-picking.
3. **Check comparability**: Compare dataset split, preprocessing, seeds, and metric definitions against prior runs in `docs/experiments.md`. Explicitly tag `[INCOMPARABLE]` with the reason if protocol changed.
4. **Record milestone runs only**: Skip transient debug runs. Append one structured entry to local `docs/experiments.md` containing: `Run ID`, `Date`, `Host & Remote Log Path`, `Code/Config Snapshot`, `Protocol/Split`, `Key Metrics`, and `1-Line Conclusion`.
5. **Sync paper map & `PROJECT.md` (mandatory linkage)**: If the run populates or supersedes a paper Table/Figure/Claim, update `docs/paper_map.md`. Whenever the logged run advances a milestone, changes current focus, or resolves/adds a blocker, **explicitly refresh `PROJECT.md`'s Current Snapshot / Milestone Table（当前快照 / 里程碑总表）last** in the same turn so `PROJECT.md` never lags behind `docs/experiments.md`.
6. **Verify**: Confirm every written metric matches the remote raw output verbatim and report the exact updated entries to the user.
