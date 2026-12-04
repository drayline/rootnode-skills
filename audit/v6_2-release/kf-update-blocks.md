# Catalog v6.2 — knowledge-file changes

| # | Target | Action | Route | Status |
|---|---|---|---|---|
| 1 | `root_SKILL_BUILD_DISCIPLINE.md` §4.7 | REVISE: "The 27 Skills ship…" → "The Skills ship… (27 at v6.0; the current roster is in `audit/repo-catalog/`)" | staged at `design/staging-kf/`, synced to `audit/canonical-kfs/` in this PR | applied in the repo; seed copy: operator uploads the merged file to the Project |
| 2 | `root_SKILL_BUILD_DISCIPLINE.md` §6.3 | ADD: a Skill first built after v6.0 carries no `metadata.predecessor`; the notes generator lists it as new | same | same |
| 3 | `root_build_context.md` | ADD: decision record for file-transport v1.0 and a "file-transport changes" propagation trigger | seed Project only (not mirrored) | applied by the design session |

KF propagation chain (AEA §5.5): (1) seed Project — rows 1–3; (2) repo mirror — rows 1–2 in this PR; (3) installed Skills — the 6.3.0 and 6.2.0 plugins; (4) global `~/.claude/CLAUDE.md` — not applicable: the always-on trigger lives in User Preferences (spec D1.1).
