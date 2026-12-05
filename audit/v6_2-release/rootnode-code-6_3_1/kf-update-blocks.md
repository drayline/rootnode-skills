# rootnode-code 6.3.1 — knowledge-file changes

| # | Target | Action | Route | Status |
|---|---|---|---|---|
| 1 | `root_CC_ENVIRONMENT_GUIDE.md` §3.5 | CANDIDATE ADD: a reviewer run with `claude -p` names each command it must execute in `--allowedTools`; without it the run can wait on a permission prompt and return no verdict | none in this cut | not applied. One observation (Claude Code 2.1.332, 2026-12-04), a dated product fact. Its home is `cc-design` `references/cc-delegation-patterns.md` §4. Promote to the knowledge file after a second observation on another version. |
| 2 | `root_build_context.md` | ADD: the record of this cut | seed Project only (not mirrored) | applied by the design session after the release |

KF propagation chain (AEA §5.5): (1) seed Project — row 2; (2) repo mirror — no change, no mirrored knowledge file is edited; (3) installed Skills — the 6.3.1 plugin; (4) global `~/.claude/CLAUDE.md` — not applicable, nothing here is a rule for every repository.
