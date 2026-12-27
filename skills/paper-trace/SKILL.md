---
name: paper-trace
description: >-
  Audits quantitative claims, tables, figures, and cohort counts in a research manuscript or rebuttal against docs/paper_map.md, docs/experiments.md, and underlying raw result files.
  Use before drafting results sections, before submission, or when responding to reviewers to guarantee full numerical traceability.
  Don't use for initializing a project (use init-project instead), logging newly finished experiments (use log-remote-exp instead), or updating general project status (use sync-project instead).
---

# Paper Claim & Number Traceability Audit

Ensure every number, comparison, and figure in the manuscript traces cleanly to verified experiment outputs with consistent protocols.

## Steps

1. **Identify audit scope**: Locate the target manuscript files (`paper/**/*.tex`, Markdown draft, or slides) and read `docs/paper_map.md` and `docs/experiments.md`.
2. **Extract verifiable claims**: List every quantitative figure in scope—cohort sizes, split counts, baseline vs. proposed metrics, confidence intervals / p-values, ablation deltas, and figure/table captions.
3. **Trace to primary evidence**: For each item, verify against `docs/paper_map.md` and the referenced primary result files (local JSON/CSV/logs, or read-only SSH check on remote servers if raw outputs reside there).
4. **Classify each item**:
   - `VERIFIED`: Matches primary evidence verbatim under the stated protocol.
   - `MISMATCH`: Differs in value, rounding, split definition, or metric protocol (show expected vs. found).
   - `UNTRACED`: Missing Run ID, missing source file, or unverified provenance.
5. **Produce concise audit report**: Output a table highlighting all `MISMATCH` and `UNTRACED` items first with exact file paths/line numbers and recommended fixes. Never silently alter manuscript numbers without citing the verified source.
6. **Sync mapping**: After resolving gaps with the user, update `docs/paper_map.md` so the verified mapping is preserved for submission and rebuttal.
