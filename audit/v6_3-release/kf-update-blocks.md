# Catalog v6.3 — knowledge-file changes

| # | Target | Action | Route | Status |
|---|---|---|---|---|
| 1 | `root_SKILL_BUILD_DISCIPLINE.md` §6.3 | REVISE: "`generate_release_notes.py` lists it as new." → "…lists it as new in the release whose config names it in `new_skills`, and with a dash in later releases." | staged at `design/staging-kf/`, synced to `audit/canonical-kfs/` in this PR | applied in the repo; seed copy: operator uploads the merged file to the Project |
| 2 | `root_AUDIT_FRAMEWORK.md` | NONE: the two conditional file-transport checks live in the `project-audit` and `global-audit` Skills only | — | not applied. They check one tool's setup, not Project structure; the Anti-Pattern Checklist stays at seven and the cross-layer failure modes at eight. |
| 3 | `root_build_context.md` | ADD: the record of this cycle; the "file-transport changes" propagation trigger gains `pack_session.py` and method v1.1 | seed Project only (not mirrored) | applied by the design session after the release |

KF propagation chain (AEA §5.5): (1) seed Project — rows 1 and 3; (2) repo mirror — row 1 in this PR; (3) installed Skills — the 6.4.0 and 6.2.0 plugins; (4) global `~/.claude/CLAUDE.md` — not applicable, nothing here is a rule for every repository.
