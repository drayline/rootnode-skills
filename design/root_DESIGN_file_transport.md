# root_DESIGN_file_transport.md — design spec (LOCKED 2026-12-03)

**Status:** locked by A. Long, 2026-12-03 (Decision 9 of root SH 120326-1142, approved with four amendments).
**Scope:** new Skill `file-transport` in `rootnode-code`; pointer edits to `cc-design` and `session-handoff`; version bumps; roster counts.
**Base:** `main` at `728fac8ce354e9741a0c22bc06b1b51df406d7f3`. Repo facts below were read from that tree and from `audit/repo-catalog/root_repo_catalog_20261124.md`.
**Delivery:** every file this spec names ships complete in the build bundle, with LF digests in `audit/v6_2-release/file-transport-build.manifest`. The session places and verifies files; it does not author Skill content.

## D1 — Decisions

| # | Decision | Reason |
|---|---|---|
| D1.1 | One canonical Skill holds the method. Other layers hold pointers or parameters: User Preferences a trigger line, each project's instructions the parameter block (method §8), repo controls the Claude Code half, Memory path facts only. | Each copy of a procedure drifts. One versioned text plus pointers keeps projects the same. |
| D1.2 | Home plugin: `rootnode-code`. | Two of the three legs are Claude Code side, and `cc-design` (the main consumer) is in the same plugin. |
| D1.3 | `session-handoff` (plugin `rootnode-governance`) carries its rule and the pull template inline, with a soft pointer. | A cross-plugin pointer must not be required (SBD §2.3: soft pointers only; each Skill works alone). Known two-copy: the pull template. The propagation entry in `root_build_context.md` lists it. |
| D1.4 | `cc-design` gets a pointer paragraph and one sentence, not a copy of the rules. | Same plugin, so the pointer always resolves. A copy would drift. |
| D1.5 | The Skill ships three scripts (`receive_zip.py`, `build_bundle.py`, `check_manifest.sh`). The pack tool stays a behavior spec (method §6.7). | The three were tested on synthetic data on 2026-12-03 (round trip, CRLF input, tamper, missing file, traversal entry). A pack tool's allowlist is per repo. |
| D1.6 | Method text is generic. No file from the origin project's repo is copied. | IP boundary: the origin tools belong to another organization. |
| D1.7 | Version: `rootnode-code` 6.2.0 → 6.3.0, `rootnode-governance` 6.1.0 → 6.2.0. `file-transport` and `cc-design` take 6.3.0; `session-handoff` takes 6.2.0; other Skills keep their versions. | A new Skill is a minor change. A Skill takes its plugin's version at the release that changes it. |
| D1.8 | Rule 14 and cycle step 5 make the usage figure a project parameter. Delivery form B (session finds the bundle by SHA-256) is added beside form A. | The usage figure is one project's practice. Form B serves projects whose prompts need no operator step before the paste. |

## D2 — Pre-build gates (SBD §2)

- **Gate 1, decomposition: pass, hybrid.** A multi-step procedure triggered by intent, reusable across projects. Enforcement (session-end pack, gated commit) belongs to each repo's controls and tools, not to the Skill.
- **Gate 2, warrant: pass for the bundle and pack legs; operator override for the pull leg.** Bundle and pack: repeated use in one project, 2026-11-19 to 2026-12-03 (account of root SH 120326-1142; not re-verified here). Pull leg: one occurrence (2026-12-03). Override reason (A. Long, 2026-12-03): the pull leg completes the method and removed a known failure (a handoff that left out review inputs). Method §1a carries the evidence status.
- **Gate 3, ecosystem fit: pass.** Surface: both. Adjacent Skills and the boundary:

| Adjacent Skill | Its verb | Boundary |
|---|---|---|
| `session-handoff` | write the continuation document | It lists files and routes. `file-transport` moves and verifies them. |
| `cc-design` | design the prompt and environment | It designs the run prompt. `file-transport` packages and gates what the prompt runs on. |
| `handoff-trigger-check` | decide readiness | No overlap: readiness, not movement. |
| `repo-hygiene` | audit a repo | It may later run method §9 checks (not in this cut). |

Collision risk: "handoff bundle" phrasing can route to `cc-design`. The description names zips, pull commands and packs, and its negative triggers send prompt design to `cc-design` and handoff writing to `session-handoff`.

## D3 — Files

Every file below ships complete in the bundle. Expected end-state LF digests are in `audit/v6_2-release/file-transport-build.manifest`.

New (14):

- `audit/build-artifacts/file-transport/file-transport_placement.md`
- `audit/build-artifacts/file-transport/file-transport_promotion_provenance.md`
- `audit/v6_2-release/kf-update-blocks.md`
- `audit/v6_2-release/release-notes-v6.2-config.py`
- `design/root_DESIGN_file_transport.md`
- `design/staging-kf/root_SKILL_BUILD_DISCIPLINE.md`
- `plugins/rootnode-code/skills/file-transport/SKILL.md`
- `plugins/rootnode-code/skills/file-transport/references/method.md`
- `plugins/rootnode-code/skills/file-transport/scripts/build_bundle.py`
- `plugins/rootnode-code/skills/file-transport/scripts/check_manifest.sh`
- `plugins/rootnode-code/skills/file-transport/scripts/receive_zip.py`
- `release-notes/catalog-v6.2.md`
- `release-notes/rootnode-code-v6.3.0.md`
- `release-notes/rootnode-governance-v6.2.0.md`

`design/staging-kf/root_SKILL_BUILD_DISCIPLINE.md` is git-ignored; the session copies it by name to `audit/canonical-kfs/` (playbook §2 Phase A step 2), so the mirror copy ends at the staged digest.

Replaced (12), each an anchored change to its base at `728fac8`. README edits are approved by this spec (repo `CLAUDE.md` Tier 1). Base LF digests (a different digest on `origin/main` means the base moved):

| File | Base LF digest |
|---|---|
| `CHANGELOG.md` | `19c6c90724e3e84b57c8f25644bbfeab37dde3b2079d71fc3c1a2f6b291e1f40` |
| `CLAUDE.md` | `f0f5e864a9cda11df74951ff024385834e24ece80e083bfeeea73af72c7debef` |
| `README.md` | `f03e067ad3862a00b64574d3cef1e92029ae33cd093f831efc2a17c729cf7a2d` |
| `generate_release_notes.py` | `5f7c2b039922bf1352e201bb67dadcab4f7e8bb913c6fd2ee740730e8f08a1c7` |
| `plugins/rootnode-code/.claude-plugin/plugin.json` | `e853b2d39940e94fd37fd117bc8aff4826a89f08850aacdd7a0c069cb3eacca5` |
| `plugins/rootnode-code/.gitattributes` | `dd2e38b9c857240c97c72f4bed83c15844e76cf7cce76420e2b0f25946f797b7` |
| `plugins/rootnode-code/README.md` | `b99e335636aac10192c476065c98bb00257060b52c66740212157c6082355b7d` |
| `plugins/rootnode-code/skills/cc-design/SKILL.md` | `a37e71f8f2fb48963976837c08a3fb6abb45be04151e2276a15e054d745fc9d9` |
| `plugins/rootnode-code/skills/cc-design/references/chat-to-code-handoff-patterns.md` | `9529cf9b4fd436afa5d54e7facd9d8c11f33744332fbece884f1dad2ddc5b30f` |
| `plugins/rootnode-governance/.claude-plugin/plugin.json` | `65731c7c420aa09ccf65708b536c8119ccd0eebef66342132fc2dd61cb862055` |
| `plugins/rootnode-governance/skills/session-handoff/SKILL.md` | `8da8aafd65a888f8acce4d4cd2cccee62d3565fcb40ea6bef9098733ead873a6` |
| `plugins/rootnode-governance/skills/session-handoff/references/handoff-template.md` | `e7ae7eb1099bfd73ebb9d94499aaf25f110adb9e360ede8f860d5b1028e3d735` |

## D4 — Acceptance

1. `check_manifest.sh` on the build manifest from the repo root: every line OK.
2. `ls -d plugins/*/skills/*/ | wc -l` prints 28; `rootnode-code` has 3.
3. `file-transport` description is at most 1024 characters; SKILL.md is under 500 lines; no README inside the Skill folder.
4. `claude plugin validate .` and `claude plugin validate ./plugins/<plugin> --strict` pass for both changed plugins. `[dated product fact — verify on the running Claude Code version]`
5. `build_release_artifacts.py` full build exits 0; the `rootnode-code` zip holds the five new files, with `check_manifest.sh` at mode 0755.
6. One refute pass accepts, or its findings are fixed in files the session may author.

Reading cases for the refute pass (answer from the shipped text alone):
- A. Chat needs three named files from a Windows repo it cannot read. Expected: one pull command from §6.1, sent before any analysis; digests compared on arrival.
- B. The repo is attached to the session. Expected: no zip; read it directly.
- C. "Write the session handoff." Expected: not this Skill (`session-handoff`).
- D. An uploaded zip holds `..\x.py`. Expected: `receive_zip.py` refuses it; no code runs from the folder.

## D5 — Release shape and what is not in this cut

Catalog release v6.2 (playbook §1.1): per-plugin releases `rootnode-code/v6.3.0` and `rootnode-governance/v6.2.0`, umbrella `catalog-v6.2` (Latest, six zips), catalog regeneration after verification. Release docs ride the content PR (playbook §2 Phase A step 4). Not in this cut: method §9 checks in `repo-hygiene` and `project-audit`; a generic pack tool; a live-activation test (the first claude.ai sync after the merge is that check). The `tar.exe` pull template stays "not observed" until a project reports a run.

## D6 — Knowledge-file changes

See `audit/v6_2-release/kf-update-blocks.md`: SBD §4.7 and §6.3 through staging in this PR; `root_build_context.md` in the seed Project only.

## D7 — Refute findings and rework (2026-12-04)

The refute pass on PR #37 (head `a950b70943a0378394300ee9c9b2b45a1e80fa86`, review digest `3d29d0cd34933e2f9c635f109bf13d1e0eb4203155472ec8ec793113326cc8b7`) returned REWORK: two major, four minor. The design session re-derived all six against the PR head and accepted them. One commit on `release/v6.2` fixes them.

| # | Finding | Fix |
|---|---|---|
| 1 | `build_bundle.py` wrote the manifest and the zip in one run, so form A (prompt in the bundle, holding the manifest digest) could not be built | Two steps: `manifest`, then `zip` with `--unlisted` for the prompt; `zip` refuses a shipped file that changed after step 1 |
| 2 | `SKILL.md` gave the steps in the wrong order | Order: manifest, prompt, zip |
| 3 | The script could not list a control file it does not ship | `--expect PATH=HEX` rows after `# expected, not shipped`; G1 runs in two parts |
| 4 | `receive_zip.py` checked entry names while extracting, so an unsafe entry left earlier files written | Every name is checked before any file is written; duplicate names are refused |
| 5 | The committed manifest named the staging copy, which the release deletes | The record lists the end-state tree; the rework bundle ships the changed files and lists the rest as expected rows |
| 6 | README Version badge read v6.0 | v6.2 |

Root cause of 1–3: the method text came from a project that delivered bundles by form A, but the scripts were tested only by form B, the route this release used. `audit/v6_2-release/file-transport-script-tests.sh` now covers form A, the expected rows, the refusals and the checker's positive controls: 12 of 12 pass on the fixed scripts and 2 of 12 on the PR #37 scripts.
