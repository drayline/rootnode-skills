# root_DESIGN_rootnode_code_6_3_1.md — design spec (LOCKED 2026-12-05)

**Status:** locked by A. Long, 2026-12-05 (queue of root SH 120526-0703: KF Deltas 1–5, open items 5–7).
**Scope:** patch `rootnode-code` 6.3.0 → 6.3.1. Three Skills change: `file-transport`, `cc-design`, `repo-hygiene`. One repo file is added: `.gitattributes`.
**Base:** `main` at `68ad0134d95efc2f026a46e541e5be289bff29be`. Repo facts below were read from a clone of that commit on 2026-12-05.
**Delivery:** every file this spec names ships complete in the build bundle, with LF digests in `audit/v6_2-release/rootnode-code-6_3_1/build.manifest`. The session places and verifies files; it does not author Skill content (D-FT3 of `design/root_DESIGN_file_transport.md`).

## D1 — Decisions

| # | Decision | Reason |
|---|---|---|
| D1.1 | Release shape: single-plugin cut (playbook §1.5). One release `rootnode-code/v6.3.1`, `--latest=false`. No umbrella, no catalog regeneration. | Only `rootnode-code` changes. No file another plugin relies on changes: the pull template (method §6.1) is untouched, so the `session-handoff` copy in `rootnode-governance` stays equal. The root README names no plugin version. |
| D1.2 | `file-transport`, `cc-design` and `repo-hygiene` take `metadata.version` 6.3.1. | SBD §6.6: a Skill takes its plugin's version at the release that changes it. `repo-hygiene` moves from 6.2.0. |
| D1.3 | The method stays `v1.0`. | No rule, template input or parameter changes. Section 6.5 gains commands for a step that section 6.4 already requires. A new method version would make every project's parameter block (method §8) stale for no behavior change. |
| D1.4 | The audit checks of method §9 go into `repo-hygiene` Cat 13 as a conditional scan item, checks 1 to 3 only. No new category. | Checks 1 to 3 read the repo. Checks 4 to 6 read chat-side layers that `repo-hygiene` does not scan (it is CC-only). A fifteenth category would change the "14 categories" fact in the Skill description, three profiles, the schema and two knowledge files. |
| D1.5 | Checks 4 to 6 are not built in this cut. | They belong to `project-audit` in `rootnode-projects`. Adding them makes this a two-plugin patch catalog release (playbook §1.6). Method §9 now says that no audit Skill carries them. |
| D1.6 | The generic pack tool (SH 120526-0703 open item 6) is not in this cut. | A new shipped script is a feature, not a patch (6.4.0). Its allowlist behavior needs a design of its own, and no file from the origin project may be copied (D1.6 of the file-transport spec). |
| D1.7 | The reviewer rule (KF Delta 4) goes into `cc-delegation-patterns.md` §3 and §4. | That file has no reviewer command template: no line in the `cc-design` Skill holds a `claude -p` review command (checked by search on the base commit). §4 holds the loop rules and §3 holds the `blocked` contract. |
| D1.8 | A new root `.gitattributes` holds one rule, `audit/**/*.sh text eol=lf`. | No root `.gitattributes` existed. All four tracked `audit/**/*.sh` blobs are LF (`git ls-files --eol`), so the rule changes no committed byte. |
| D1.9 | The test script is a new file in the cut's own folder. The catalog v6.2 script is not edited. | `audit/` is append-only, and the v6.2 record manifest lists the old script's digest. |
| D1.10 | The cut ships before the first live run of the Skill and before the `tar.exe` check on the second workstation. | SH 120526-0703 records the wait as a recommendation; the operator started the cut on 2026-12-05. Method §1a states what is observed and what is not. |

## D2 — Pre-build gates (SBD §2)

Not re-run. No new Skill. Warrant is inherited: the three script and text findings come from the confirming review of PR #37 (review digest `ea4de5862b6b929a63ec5a345a28717b8b09de5f997c05a553e0bc23ca116391`), and the `repo-hygiene` item is the audit list that method v1.0 §9 already assigned to it.

## D3 — Files

| # | Repo path | Change | Source |
|---|---|---|---|
| 1 | `plugins/rootnode-code/skills/file-transport/SKILL.md` | "Chat delivers files": form A and form B stated in order. Reference-table row for `build_bundle.py`. Version. | KF Delta 1 |
| 2 | `plugins/rootnode-code/skills/file-transport/scripts/build_bundle.py` | Docstring only: the same order. No code change. | KF Delta 1 |
| 3 | `plugins/rootnode-code/skills/file-transport/references/method.md` | §1a evidence status. §6.3 names the two new refusals. §6.4 points to §6.5. §6.5 gains the two-part G1 commands. §9 says which Skill runs which check. | KF Deltas 2, 5; follows 3 and D1.4 |
| 4 | `plugins/rootnode-code/skills/file-transport/scripts/receive_zip.py` | Duplicate check on the case-folded name. Refuses a file whose case-folded name is a folder of another entry (`PREFIX <name>`). Both before any write. | KF Delta 3 |
| 5 | `plugins/rootnode-code/skills/cc-design/references/cc-delegation-patterns.md` | §3: a `blocked` return about a digest says "could not compute" or "does not match". §4: new "Headless reviewer" item. | KF Delta 4 |
| 6 | `plugins/rootnode-code/skills/cc-design/SKILL.md` | Version only. | D1.2 |
| 7 | `plugins/rootnode-code/skills/repo-hygiene/references/sweep-categories.md` | Cat 13: "File transport" scan item, three gap types, one confidence line. | Open item 5, D1.4 |
| 8 | `plugins/rootnode-code/skills/repo-hygiene/SKILL.md` | Version only. | D1.2 |
| 9 | `plugins/rootnode-code/.claude-plugin/plugin.json` | `version` 6.3.1. | D1.1 |
| 10 | `.gitattributes` | New. | Open item 7, D1.8 |
| 11 | `audit/v6_2-release/rootnode-code-6_3_1/file-transport-script-tests.sh` | New. 17 cases: the 12 of catalog v6.2 and 5 for `receive_zip.py`. Picks `py -3` when the `py` launcher exists. | D1.9 |
| 12 | `audit/v6_2-release/rootnode-code-6_3_1/kf-update-blocks.md` | New. | D6 |
| 13 | `audit/v6_2-release/rootnode-code-6_3_1/release-notes-config.py` | New. | Playbook |
| 14 | `release-notes/rootnode-code-v6.3.1.md` | New. Written by `generate_release_notes.py` from file 13 on the staged tree. | Playbook |
| 15 | `CHANGELOG.md` | One entry appended. | Playbook |
| 16 | `design/root_DESIGN_rootnode_code_6_3_1.md` | This file. | CLAUDE.md halt 3 |
| 17 | `audit/v6_2-release/rootnode-code-6_3_1/build.manifest` | New. The record manifest: LF digests of files 1 to 16. | Method §6.4 |

Refinement of KF Delta 2 made while building (within the locked intent): the commands in §6.5 read the manifest from the extract folder and define `$T`, because before placement the manifest is not yet in the repo.

## D4 — Acceptance

1. `bash plugins/rootnode-code/skills/file-transport/scripts/check_manifest.sh audit/v6_2-release/rootnode-code-6_3_1/build.manifest` from the repo root ends with `SUMMARY ok=16 mismatch=0 missing=0`.
2. `bash audit/v6_2-release/rootnode-code-6_3_1/file-transport-script-tests.sh` ends with `TESTS pass=17 fail=0`. The catalog v6.2 script still ends with `TESTS pass=12 fail=0`.
3. `claude plugin validate .` and `claude plugin validate ./plugins/rootnode-code --strict` pass.
4. `build_release_artifacts.py` writes six zips, `dist/rootnode-code-v6.3.1.zip` among them.
5. `git diff --name-status` against the base lists exactly the 17 paths of D3: 9 modified (files 1 to 9), 7 added (files 10 to 14, 16, 17), and `CHANGELOG.md` modified — 10 `M` rows and 7 `A` rows.
6. The new test script is stored LF and carries `text eol=lf` (`git ls-files --eol`).

Measured by the design session on Linux, Python 3.13, 2026-12-05: item 2 as stated; the new test script against the 6.3.0 `receive_zip.py` gives `pass=13 fail=4` (the four refusal cases fail; the extract case passes), which is the positive control.

## D5 — Not in this cut

Checks 4 to 6 of method §9 (D1.5). The generic pack tool (D1.6). Evidence from a live run and from the second workstation (D1.10). `rootnode-governance` does not change.

## D6 — Knowledge-file changes

No mirrored knowledge file changes, so `design/staging-kf/` and `audit/canonical-kfs/` are untouched. `audit/v6_2-release/rootnode-code-6_3_1/kf-update-blocks.md` records one candidate that is not applied and the seed-only record.
