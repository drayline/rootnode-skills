# root_DESIGN_catalog_v6_3.md — design spec (LOCKED 2026-12-06)

**Status:** locked by A. Long, 2026-12-06 (decisions D1–D12 as presented in the design conversation; reply "Locked. Proceed.").
**Scope:** `rootnode-code` 6.3.1 → 6.4.0 (`file-transport` only); `rootnode-projects` 6.1.0 → 6.2.0 (`project-audit`, `global-audit`); `generate_release_notes.py`; one knowledge-file sentence; release docs.
**Base:** `main` at `7ab652554a24085e4846aa15d493c9aa33a293e2`. Repo facts below were read from a clone of that commit on 2026-12-06.
**Delivery:** every file this spec names ships complete in the build bundle, with LF digests in `audit/v6_3-release/build.manifest`. The session places and verifies files; it does not author Skill content.

## D1 — Decisions

| # | Decision | Reason |
|---|---|---|
| D1 | `file-transport` ships a generic pack tool, `scripts/pack_session.py`. `rootnode-code` goes to 6.4.0. | Method §6.7 was a behavior spec only, so each repo had to write its own tool. A new shipped script is a minor change. |
| D2 | Python, standard library only, written new for this repo. | Runs on Windows and Linux. No file from the origin project is copied (D1.6 of `root_DESIGN_file_transport.md`). |
| D3 | Inputs: `--out` (must be outside the repo), `--include` (repeatable; a file, a folder or a glob), `--never` (repeatable folders; `.git` always), `--report` or `--report-dir` (newest `*.md`), `--max-bytes` (default 1,000,000), `--name`. An include that reaches a never folder stops the run. | The §6.7 behaviors. A silent skip of a never folder would hide a wrong include list. |
| D3a | A file whose name marks access values (`.env`, `.env.*`, `*.pem`, `*.key`, `credentials.json`, `settings.local.json`) also stops the run. | Method rule 4: access values never travel. Added while building, within the intent of D3. |
| D4 | Output as §6.7: `PACK_MANIFEST.txt` at the zip root (a `#` header line, then LF digest lines), one `PACK` line, one `SUMMARY` line. Exit 0 complete; 1 written but the report is missing or a file was skipped; 2 refused, nothing written. | The `#` header lets `check_manifest.sh` check an extracted pack unchanged. `repo-hygiene` Cat 13 check 3 reads the same file. |
| D5 | The method goes to v1.1. | §6.7 names a shipped tool and §8 gains a default for the pack tool. No rule changes. Each project's parameter block then names v1.1. |
| D6 | Method §9 check 4 (the Custom Instructions hold the §8 block at the current method version) goes into `project-audit` as a conditional check after the anti-pattern sweep. | It reads Custom Instructions, which that Skill already parses. It is not an eighth anti-pattern. |
| D7 | Check 5 (User Preferences carry the trigger line) goes into `global-audit` as a conditional check in Stage 2. | User Preferences are a global layer. It is not a ninth cross-layer failure mode. |
| D8 | Check 6 gets no audit step. Method §9 says the `session-handoff` completeness gate applies it. | That gate requires a route for every repo file (`session-handoff` SKILL.md, "The completeness gate runs before emit", read on the base commit). |
| D9 | D6 and D7 run only for a setup that uses file transport. `rootnode-projects` goes to 6.2.0; `project-audit` and `global-audit` take 6.2.0, the other five Skills keep 6.1.0. | A Project with no repo must not get a finding. SBD §6.6. |
| D10 | `generate_release_notes.py` prints "new" only for a Skill the config names in `new_skills`; another Skill with no predecessor gets a dash. | Refute finding 1 of PR #39. The repo files cannot say which release added a Skill. A rerun of an older config prints a dash where its committed note says "new"; the committed notes are not regenerated. |
| D11 | A new test script, `audit/v6_3-release/file-transport-pack-tests.sh`, 15 cases. | Each refusal case is paired with the complete pack of case 1. |
| D12 | Build route: the design session builds every file by script; one bundle, one Claude Code prompt, standard rigor, one stop at the merge gate. | D-FT3. |
| D13 | The `ICON_MISSING` line from `claude plugin validate --strict` is not acted on. | It is an advisory plugin-directory check for a listing icon (read from the validator's own output on Claude Code 2.1.337, 2026-12-06). An icon is a brand decision and is not in this cut. |
| D14 | The root README changes in one place: the version badge, v6.2 → v6.3. | The umbrella moves. No other README line names a version. |

## D2 — Pre-build gates (SBD §2)

No new Skill. Gate 1: `pack_session.py` is a tool the method already describes, shipped inside the Skill that owns the method; enforcement of the session-end step stays in each repo's controls. Gate 2: the pack leg passed at v6.2 (repeated use in one project); the shipped tool itself has no run in a project, and method §1a says so. Gate 3: no new description text and no trigger change in any Skill.

## D3 — Files

| # | Repo path | Change |
|---|---|---|
| 1 | `plugins/rootnode-code/skills/file-transport/scripts/pack_session.py` | New (D1–D4). |
| 2 | `plugins/rootnode-code/skills/file-transport/SKILL.md` | Legs table, "A repo adopts the method", reference-table row. Version 6.4.0. |
| 3 | `plugins/rootnode-code/skills/file-transport/references/method.md` | v1.1: title, change line, §1a, §6.7, §8 (two rows), §9. |
| 4 | `plugins/rootnode-code/.claude-plugin/plugin.json` | `version` 6.4.0. |
| 5 | `plugins/rootnode-projects/skills/project-audit/SKILL.md` | Conditional check (D6). Version 6.2.0. |
| 6 | `plugins/rootnode-projects/skills/global-audit/SKILL.md` | Conditional check (D7). Version 6.2.0. |
| 7 | `plugins/rootnode-projects/.claude-plugin/plugin.json` | `version` 6.2.0. |
| 8 | `generate_release_notes.py` | D10. |
| 9 | `README.md` | D14. |
| 10 | `CHANGELOG.md` | One entry appended. |
| 11 | `audit/canonical-kfs/root_SKILL_BUILD_DISCIPLINE.md` | §6.3, one sentence (D10). Arrives as `design/staging-kf/root_SKILL_BUILD_DISCIPLINE.md`; the session copies it by name and clears staging. |
| 12 | `audit/v6_3-release/file-transport-pack-tests.sh` | New (D11). |
| 13 | `audit/v6_3-release/kf-update-blocks.md` | New. |
| 14 | `audit/v6_3-release/release-notes-v6.3-config.py` | New. |
| 15 | `release-notes/rootnode-projects-v6.2.0.md` | New, from file 14. |
| 16 | `release-notes/rootnode-code-v6.4.0.md` | New, from file 14. |
| 17 | `release-notes/catalog-v6.3.md` | New. The umbrella notes. |
| 18 | `design/root_DESIGN_catalog_v6_3.md` | This file. |
| 19 | `audit/v6_3-release/build.manifest` | New. LF digests of files 1 to 10 and 12 to 18 (17 shipped rows) and of file 11 as an expected row. |

## D4 — Acceptance

1. `check_manifest.sh audit/v6_3-release/build.manifest` from the repo root ends with `SUMMARY ok=18 mismatch=0 missing=0` after the knowledge-file sync.
2. `bash audit/v6_3-release/file-transport-pack-tests.sh` ends with `TESTS pass=15 fail=0`. `bash audit/v6_2-release/rootnode-code-6_3_1/file-transport-script-tests.sh` still ends with `TESTS pass=17 fail=0`.
3. `claude plugin validate .` and `--strict` on `plugins/rootnode-code` and `plugins/rootnode-projects` pass.
4. `build_release_artifacts.py` writes six zips, `rootnode-code-v6.4.0.zip` and `rootnode-projects-v6.2.0.zip` among them.
5. `git diff --name-status` against the base lists exactly the 19 paths of D3: 10 `M` rows (files 2 to 11) and 9 `A` rows (files 1, 12 to 19).
6. `design/staging-kf/` holds no file after the sync.

Measured by the design session on Linux, Python 3.13, 2026-12-06: item 2 as stated. Mutation control: with the never-folder, access-name and output-folder refusals removed from `pack_session.py`, the pack tests give `pass=12 fail=3`.

## D5 — Not in this cut

A plugin icon (D13). Evidence from a run of `pack_session.py` in a project. A rerun of the eval suites. `rootnode-governance`, `rootnode-prompts`, `rootnode-tuning` and `rootnode-skill-builder` do not change.

## D6 — Knowledge-file changes

`audit/v6_3-release/kf-update-blocks.md`: one sentence in SBD §6.3, synced through `design/staging-kf/`; no change to `root_AUDIT_FRAMEWORK.md`; the cycle record in `root_build_context.md` (seed only).
