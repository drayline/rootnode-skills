# Changelog

Append-only changelog for the rootnode-skills catalog. Per-Skill entries record sweep / RELAX / reframe / tier-set / validator status for each pass.

---

## Phase Opus 4.8 Alignment — Pass 1 (`phase-opus48-alignment-pass1`)

Voice-and-framing recalibration to Opus 4.8 per `prompts/root_skill_4_8_alignment_rubric.md`. Methodology preserved (D3).

- rootnode-session-handoff v2.0 — drop-in (no sweep/relax/reframe; already 4.8-calibrated) / tier-set broad-tier / validated
- rootnode-skill-builder v3.0 — swept 0 / relaxed 0 / reframed 0 (gate-dense methodology — no advisory step-sequences) / tier-marker unchanged (already abstracted "Opus-primary"; caveat-drop test-gated per §6) / validated (SKILL.md 433 lines)
- rootnode-identity-blocks v1.1 — swept 0 / relaxed 0 / reframed 0 (catalog content; decision-tree steps are selection gates) / tier-marker unchanged (already abstracted) / validated (SKILL.md 156 lines)
- rootnode-reasoning-blocks v1.1 — swept 0 / relaxed 0 / reframed 0 (catalog content; selection gates) / tier-marker unchanged (already abstracted) / validated (SKILL.md 178 lines)
- rootnode-output-blocks v1.1 — swept 0 / relaxed 0 / reframed 0 (catalog content; selection gates) / tier-marker unchanged (already abstracted) / validated (SKILL.md 130 lines)
- rootnode-block-selection v1.1.1 — swept 0 / relaxed 1 (Reasoning discipline self-critique scaffolding — lightened from imperative to reasoned voice; instruction preserved) / reframed 0 (Step 1-5 are selection gates) / tier-marker unchanged (already abstracted) / version bumped 1.1 → 1.1.1 / validated (SKILL.md 378 lines)
- rootnode-domain-software-engineering v1.1 — swept 0 / relaxed 0 (Behavioral countermeasures are meta-content for USER prompts, not Claude self-critique scaffolding) / reframed 0 (Step 1-5 are prompt-construction gates) / tier-marker unchanged (already abstracted) / validated (SKILL.md 154 lines)
- rootnode-domain-business-strategy v1.1 — swept 0 / relaxed 0 / reframed 0 (already outcome-led; "uses up to four layers" already graceful-degradation framing) / tier-marker unchanged / validated (SKILL.md 205 lines)
- rootnode-domain-content-communications v1.1 — swept 0 / relaxed 0 / reframed 0 / tier-marker unchanged / validated (SKILL.md 223 lines)
- rootnode-domain-research-analysis v1.1 — swept 0 / relaxed 0 / reframed 0 / tier-marker unchanged / validated (SKILL.md 224 lines)
- rootnode-domain-agentic-context v1.1 — swept 0 / relaxed 0 / reframed 0 (escalation ladder is graceful-degradation already; Step 1-3 are decision gates) / tier-marker unchanged / validated (SKILL.md 186 lines)
- rootnode-prompt-compilation v1.2.1 — swept 0 (Sonnet 4.6 / Haiku 4.5 are current floor refs; Opus-recommended caveat test-gated) / relaxed 0 / reframed 1 (4-stage workflow Parse→Select→Construct→Validate: added outcome-anchor before Stage 1 — within-stage gates kept imperative, parallels session-handoff §4 worked example) / tier-marker unchanged (Tier 3, Opus-primary, caveat-drop test-gated) / version bumped 1.2 → 1.2.1 / validated (SKILL.md 276 lines)
- rootnode-prompt-validation v1.1.1 — swept 0 / relaxed 1 (Reasoning discipline — voice lightened; evidence-first scoring gate preserved) / reframed 0 / tier-marker unchanged / version bumped 1.1 → 1.1.1 / validated (SKILL.md 262 lines)
- rootnode-anti-pattern-detection v1.1.1 — swept 0 / relaxed 1 (Reasoning discipline) / reframed 0 (7-pattern detection sequence is gates) / tier-marker unchanged / version bumped 1.1 → 1.1.1 / validated (SKILL.md 183 lines)
- rootnode-memory-optimization v1.2.1 — swept 0 / relaxed 1 (Reasoning discipline; user-confirmation gate preserved imperative) / reframed 1 (4-stage Project Comprehension→Audit→Prescription→Delivery: added outcome-anchor before Stage 1) / tier-marker unchanged / version bumped 1.2 → 1.2.1 / validated (SKILL.md 278 lines)
- rootnode-project-brief v1.0.1 — swept 0 / relaxed 0 (anti-fabrication is output-content discipline, not §3 self-referential RELAX target) / reframed 1 (5-step Generate Brief pipeline: added outcome-anchor) / tier-marker unchanged / version bumped 1.0 → 1.0.1 / validated (SKILL.md 191 lines)
- rootnode-handoff-trigger-check v1.1.2 — swept 0 / relaxed 0 / reframed 0 (mechanics-only workflow; Step 1-5 are evaluation gates) / no existing tier marker (preserved absence — adding one is content authoring beyond voice recalibration) / validated (SKILL.md 318 lines)
- rootnode-profile-builder v1.0.2 — swept 0 / relaxed 0 / reframed 0 (mechanics-only workflow; validate-before-write gate) / no existing tier marker (preserved absence) / validated (SKILL.md 170 lines)
- rootnode-project-audit v1.2.1 — swept 0 / relaxed 0 (evidence-first principle is hard gate, not RELAX target) / reframed 1 (Audit Workflow 5-step pipeline: added outcome-anchor) / tier-marker unchanged (Tier 3, Opus-primary; caveat-drop test-gated) / version bumped 1.2 → 1.2.1 / validated (SKILL.md 239 lines)
- rootnode-full-stack-audit v1.0.1 — swept 0 / relaxed 0 / reframed 1 (4-component pipeline outcome anchor strengthened) / tier-marker unchanged / version bumped 1.0 → 1.0.1 / validated (SKILL.md 188 lines)
- rootnode-global-audit v1.0.1 — swept 0 / relaxed 0 / reframed 1 (4-stage Global Audit Pipeline: added outcome anchor) / tier-marker unchanged / version bumped 1.0 → 1.0.1 / validated (SKILL.md 188 lines)
- rootnode-context-budget v5.0 — swept 0 / 2 ambiguous-reference halts logged (SKILL.md:95, :308 — "1M tokens GA for Opus 4.6, Sonnet 4.6"; historical-GA vs current-support-set ambiguity; left unchanged per §5) / relaxed 0 / reframed 0 (Mode 1 and Mode 2 are already outcome-led at the mode header level) / tier-marker unchanged / validated (SKILL.md 365 lines)
- rootnode-critic-gate v1.0.2 — swept 0 / relaxed 0 / reframed 0 (mechanics-only; Workflow Step 1-6 are evaluation gates) / no existing tier marker (preserved absence) / validated (SKILL.md 207 lines)
- rootnode-mode-router v1.0.2 — swept 0 / relaxed 0 / reframed 0 (mechanics-only; rule-evaluation gates) / no existing tier marker (preserved absence) / validated (SKILL.md 247 lines)
- rootnode-repo-hygiene v1.0 — swept 0 (all §4.X hits are doc-section refs, not model versions — false positives) / relaxed 0 / reframed 0 (Phase 1 / Phase 2 step sequences are enforcement-grade gates; "five principles" are the load-bearing constraints) / no existing tier marker (preserved absence) / validated (SKILL.md 230 lines)
- rootnode-cc-design v2.1 — swept 0 (§4.X are doc-section refs — false positives) / relaxed 0 / reframed 0 (Step 1-6 are workflow gates; source-discipline / 7-layer placement are hard gates; 5 modes already outcome-led) / no existing tier marker (preserved absence) / validated (SKILL.md 241 lines)
- rootnode-behavioral-tuning v2.0.1 — swept 3 (SKILL.md line 28 Skill-level calibration "Opus 4.7 calibration" → 4.8; SKILL.md line 412 Skill runtime context "Opus 4.7 Adaptive" → 4.8; references/countermeasure-templates.md line 5 document-level "Updated for Opus 4.7 calibration" → 4.8 with carry-forward annotation) / relaxed 1 (Reasoning discipline self-critique scaffolding) / reframed 0 (no advisory step-sequence; content-organized catalog of 10 tendencies) / preserved as historical: all "NEW in 4.7" / "Reduced in 4.7" / "Emerged in 4.7" tendency-emergence markers (factual generation-history), all per-template "(4.7-calibrated)" labels (empirical testing markers — bumping unverified), "Anthropic Opus 4.7 migration guide" citation (specific external doc), "pre-4.7" emphatic-language inflection markers (historical inflection point) / tier-marker unchanged / version bumped 2.0 → 2.0.1 / validated (SKILL.md 490 lines)

---

## Catalog v5.0 — 5.5-generation alignment (`release/v5.0`)

This PR will move all 27 Skills to 5.0.0 and recalibrate the catalog for the 5.5 generation (Fable 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5) per `design/root_DESIGN_catalog_v5_model_alignment.md`, `design/root_DESIGN_cc-design_v5.md`, `design/root_DESIGN_behavioral-tuning_v5.md`, and the dated landscape block `design/root_MODEL_LANDSCAPE_2026-10.md`. Tier structure unchanged (T1 13 / T2 7 / T3 7). Methodology preserved except where a spec row changes it.

- Calibration-only (L, 9) — this PR will replace the calibration line whole with the tier template and bump to 5.0.0: rootnode-block-selection (T2), rootnode-domain-business-strategy, rootnode-identity-blocks, rootnode-memory-optimization (T2), rootnode-mode-router, rootnode-output-blocks, rootnode-profile-builder, rootnode-project-brief, rootnode-session-handoff
- Calibration plus body edits (L+, 16) — this PR will apply each Skill's §4 row: rootnode-anti-pattern-detection, rootnode-context-budget (1M universal; tokenizer and cache-pricing notes), rootnode-critic-gate (`status: blocked`; advisor pairing), rootnode-domain-agentic-context (per-model fallback; harness rules), rootnode-domain-content-communications (Fable 5.1 formatting note), rootnode-domain-research-analysis (marked quotations; search nudge), rootnode-domain-software-engineering (5.5 cyber posture; external-verification block), rootnode-full-stack-audit, rootnode-global-audit, rootnode-project-audit (effort wording; 15-tendency Dimension 6), rootnode-handoff-trigger-check (condition 7 for the 5.5 generation), rootnode-prompt-compilation (reasoning-extraction check), rootnode-prompt-validation (two symptom-fix entries), rootnode-reasoning-blocks (reasoning-extraction sweep), rootnode-repo-hygiene (hook exit-code and shape check), rootnode-skill-builder (D9a graders; 15-tendency fix)
- Structural (S, 2) — this PR will ship rootnode-cc-design 5.0.0 (predecessor v4.2: hook reference fix, session-report standard with new `references/cc-session-reports.md` and `report_dir`, delegation hardening, early-stop countermeasure) and rootnode-behavioral-tuning 5.0.0 (tendency #15 early turn termination; routing surface repaired for 11–15; deployment-conditioning tables rebuilt; Anthropic countermeasure blocks carried verbatim)
- Catalog surfaces — this PR will update README Model Compatibility and the line-31 calibration note, add `release-notes/*-v5.0.md` and `release-notes/catalog-v5.0.md`, and add `audit/v5_0-alignment/` (sweep manifest, release-notes config, KF update blocks, session report). KF changes are surfaced in `audit/v5_0-alignment/kf-update-blocks.md`, not applied to `audit/canonical-kfs/`.

## Catalog v5.0.1 — patch after the v5.0 D9a (`release/v5.0.1`)

This PR will move 12 Skills to 5.0.1 per `design/root_DESIGN_catalog_v5.0.1_patch.md` (§3, §8 rev 2, §9 rev 3); the other 15 stay at 5.0.0. Calibration and tiers are unchanged (T1 13 / T2 7 / T3 7). Release shape: patch catalog release (playbook §1.6) — per-Skill releases for the 12, `--latest=false`, and a `catalog-v5.0.1` umbrella marked Latest with the full 29-zip bundle.

- rootnode-cc-design 5.0.1 — chain-scoped Stop-hook bounds (no-progress and chain-total caps, paired with Claude Code's continuation cap); migration-guard example hardened (`find -delete`, globs, `../migrations`, PowerShell) with a statement of what it cannot see; resume line in autonomous templates; shell lessons; cross-reference and count fixes (D9a A1/A2; F13–F15, F21, F22, F27–F29, F31; R1, R2, R4, R5; S1–S3)
- rootnode-critic-gate 5.0.1 — additive `status` / `blocked_reason` output fields; readiness-gate references renamed (F19, R3)
- rootnode-mode-router 5.0.1 — readiness-gate references renamed (R3)
- rootnode-handoff-trigger-check 5.0.1 — condition 7 heading; retired `handoff-gate` name removed from its own files (F17, R3)
- rootnode-context-budget 5.0.1 — one effort rule; price-band note limited to the landscape fact (F18, F20)
- rootnode-full-stack-audit, rootnode-global-audit, rootnode-project-audit, rootnode-prompt-compilation 5.0.1 — one effort rule (F18)
- rootnode-prompt-validation, rootnode-domain-agentic-context 5.0.1 — current-tier wording (F16)
- rootnode-domain-research-analysis 5.0.1 — examples pointer (F24)
- Catalog surfaces — canonical-KF mirrors CC_EG, AAP, SBD and AEA synced from staging; README badges, bundle name and sync caveat; release playbook §1.2 and §1.6; packager `CATALOG_VERSION`; `release-notes/*-v5.0.1.md` and `release-notes/catalog-v5.0.1.md`; `audit/v5_0_1-patch/` (build reports, review files, release-notes config)

## Catalog v6.0 — plugin marketplace (`release/v6.0`)

This PR completes the plugin layout from PR #30 per `design/root_DESIGN_plugin_packaging.md` (D1–D6): all 27 Skills move to 6.0.0 inside six plugins listed by `.claude-plugin/marketplace.json`, and merging it publishes them. Release shape: six per-plugin releases `<plugin>/v6.0.0` (`--latest=false`, one zip each) and a `catalog-v6.0` umbrella marked Latest with the six plugin zips; the `-cp`/`-cc` zips and the catalog bundle retire.

- rootnode-projects 6.0.0 — project-audit, global-audit, full-stack-audit, anti-pattern-detection, memory-optimization, context-budget, project-brief; first eval suite (5 cases for `claude plugin eval`, kept out of the zip; first run showed no lift)
- rootnode-code 6.0.0 — cc-design, repo-hygiene; ships the migration guard and the bounded test-evidence Stop hook; README hook claims match the shipped scripts; cc-design hook reference embeds both scripts under `shipped:` markers, F-15 `denyWrite` settings scope, F-16 CR-count positive control, execution-plan schema accepts `cc-design v…`
- rootnode-prompts 6.0.0 — prompt-compilation, prompt-validation, block-selection, identity-blocks, reasoning-blocks, output-blocks, five domain packs
- rootnode-tuning 6.0.0 — behavioral-tuning
- rootnode-governance 6.0.0 — critic-gate, mode-router, handoff-trigger-check, session-handoff, profile-builder; profile-builder example finds the schema in a plugin install
- rootnode-skill-builder 6.0.0 — skill-builder; path references and `package_zip.py` docstring use the plugin layout
- Catalog surfaces — canonical-KF mirrors SBD and CC_EG synced from staging; `docs/root_SKILLS_RELEASE_PLAYBOOK.md` replaced; CLAUDE.md mission, packaging and releases sections; README Quick Start, plugin table, badge, unprefixed Skill names, roadmap; packager clears stale zips and checks embedded copies; `generate_release_notes.py` writes per-plugin notes; `build_releases.py` removed; `release-notes/*-v6.0.0.md`, `release-notes/catalog-v6.0.md`, `audit/v6_0-release/` (release-notes config)

## rootnode-code 6.1.0 — opt-in, change-aware hooks (`fix/rootnode-code-6.1.0`)

Single-plugin cut (playbook §1.5) per `design/root_DESIGN_verify_gate_fix.md` (D1–D6, §3a, §7). Release shape: one per-plugin release `rootnode-code/v6.1.0` (`--latest=false`); no umbrella, no catalog regeneration.

- rootnode-code 6.1.0 — both hooks act only in a repository with `.claude/rootnode-gates.json`; the Stop gate blocks only when the tree changed since the session baseline (new `SessionStart` hook) and no passing evidence matches the current fingerprint; `record-test-evidence.sh` writes that evidence; `watch` mode by default, `enforce` capped per chain and per session; `surfaces` default `["local"]`; state, evidence and `gate.log` in `CLAUDE_PLUGIN_DATA`, none in the repository; `gate-status.sh`; shared `gate-lib.sh`; README hook section rewritten
- cc-design 6.1.0 — hook reference embeds `gate-lib.sh`, `guard-migrations.sh` and `verify-tests.sh` under `shipped:` markers, documents the config and the chain/session caps; "rootnode-cc-design Skill" prose fixed in `cc-anti-patterns.md` and `cc-design-brief.schema.json`; Windows `jq -r` CRLF shell lesson
- repo-hygiene stays 6.0.0
- Catalog surfaces — root README hook statement; `release-notes/rootnode-code-v6.1.0.md`; `design/root_DESIGN_verify_gate_fix.md`; `audit/v6_1-release/` (hook-test harness and fixtures, KF update blocks)

## Catalog v6.1 — Fable 5.2 alignment and scale-fit rigor (`release/v6.1`)

Full catalog cut per `design/root_DESIGN_fable_5_2_alignment.md` v1.0 (D1–D10, §7). Release shape: six per-plugin releases (five at `<plugin>/v6.1.0`, `rootnode-code/v6.2.0`) and the umbrella `catalog-v6.1`. Knowledge files edited by the spec's §7 KF route (repo copies first; the operator uploads the eight results to the root.node Project after the merge).

- All 27 Skills — calibration lines for Fable 5.2 (D2, D3): Tier 1 names Fable 5.2; Tier 2 adds its `high` default and the step down to `medium`; Tier 3 names it as a target for the hardest and longest runs instead of a reserve; tier membership unchanged (13 / 7 / 7); `metadata.version` 6.1.0 (6.2.0 in rootnode-code)
- rootnode-code 6.2.0 — cc-design: `rigor` field (sprint / standard / strict) in the brief schema and a sixth interview question; `Rigor:` first line on DESIGN and TEMPLATE output; stop rule and positive scope in the session-prompt, autonomous-prompt and delegation templates and in the CLAUDE.md R4 row; Step 4 token-budget bullet replaced by budgets-as-mechanisms and a `limits` brief field (D5, D6, D7); Fable 5.2 facts in the delegation reference
- rootnode-tuning 6.1.0 — behavioral-tuning: taxonomy 15 → 17 (#16 caution accumulation, #17 silent long runs), fifth conditional defect (prompt-visible token budget), Fable 5.2 facets on #11, #12, #13, #15 (D4); description stays at 1,004 characters, so the two symptom triggers were not added to it (routing table only)
- rootnode-projects 6.1.0 — memory-optimization Stage 2d stale-caution check (D8); context-budget Fable 5.2 facts; project-audit count
- rootnode-prompts 6.1.0 — identity trait reworded in identity-blocks and block-selection (§1); domain-agentic-context harness rule 5, token budgets out of the agent prompt (D6); Fable 5.2 facts
- rootnode-governance 6.1.0, rootnode-skill-builder 6.1.0 — calibration lines; handoff-trigger-check facts; skill-builder D9c count
- Catalog surfaces — seven canonical-KF mirrors and the release playbook (landscape block refreshed for Fable 5.2 from pages fetched 2026-11-24; taxonomy entries #16 and #17; stop rule in AEA §4.7 and CC_EG §4 and §5.9; rigor levels and positive scope in CC_EG §4; budgets and the hook opt-in rule in CC_EG §6; SBD hooks paragraph; playbook line 29); `design/root_DESIGN_verify_gate_fix.md` §8 amendments (F1, F3, routine choices 6 and 8, harness rule); hook harness builds a folder of links instead of dropping a PATH folder; README model compatibility and a `/reload-plugins` line; `release-notes/*-v6.1.0.md`, `rootnode-code-v6.2.0.md`, `catalog-v6.1.md`

## Catalog v6.2 — file-transport Skill (`release/v6.2`)

Catalog cut per `design/root_DESIGN_file_transport.md` (locked 2026-12-03). Release shape: two per-plugin releases (`rootnode-code/v6.3.0`, `rootnode-governance/v6.2.0`) and the umbrella `catalog-v6.2`; the other four plugins stay at 6.1.0. One knowledge file synced through `design/staging-kf/` (SBD §4.7 roster sentence, §6.3 new-Skill predecessor rule).

- rootnode-code 6.3.0 — new Skill `file-transport` (SKILL.md, `references/method.md` v1.0, three scripts); cc-design: Step 5 sentence and a `chat-to-code-handoff-patterns.md` §3 paragraph point to it; `.gitattributes` keeps Skill shell scripts LF
- rootnode-governance 6.2.0 — session-handoff: repo and workstation files listed by path, LF digest and route; pull template in the handoff template; completeness-gate clause
- `generate_release_notes.py` — a Skill with no `metadata.predecessor` is listed as new
- Catalog surfaces — README (Skill table row, Tier 1 count 13 → 14, Skill counts 27 → 28), repo `CLAUDE.md` mission count, audit artifacts under `audit/build-artifacts/file-transport/`

## rootnode-code 6.3.1 — file-transport fixes (`fix/rootnode-code-6.3.1`)

Single-plugin cut (playbook §1.5) per `design/root_DESIGN_rootnode_code_6_3_1.md` (locked 2026-12-05). Release shape: one per-plugin release `rootnode-code/v6.3.1` (`--latest=false`); no umbrella, no catalog regeneration. No knowledge file changes.

- file-transport 6.3.1 — SKILL.md and the `build_bundle.py` docstring state the bundle steps in order for form A and form B; `receive_zip.py` compares names case-folded and refuses a file that is also a folder of another entry (`PREFIX`); `references/method.md` §6.5 gains the two-part G1 commands, §1a records the first `tar.exe` pull, §9 names which Skill runs which check; the method stays v1.0
- cc-design 6.3.1 — `cc-delegation-patterns.md`: headless reviewer rule (`--allowedTools`, single commands) in §4; a `blocked` digest return says which case it is in §3
- repo-hygiene 6.3.1 (from 6.2.0) — Cat 13 conditional "File transport" scan item (method §9 checks 1 to 3), three gap types
- Catalog surfaces — root `.gitattributes` (`audit/**/*.sh` stay LF); `audit/v6_2-release/rootnode-code-6_3_1/` (17-case script tests, record manifest, KF update blocks, release-notes config); `release-notes/rootnode-code-v6.3.1.md`

## Catalog v6.3 — pack tool and transport audit checks (`release/v6.3`)

Catalog cut per `design/root_DESIGN_catalog_v6_3.md` (locked 2026-12-06). Release shape: two per-plugin releases (`rootnode-projects/v6.2.0`, `rootnode-code/v6.4.0`) and the umbrella `catalog-v6.3`; the other four plugins keep their versions. One knowledge file synced through `design/staging-kf/` (SBD §6.3).

- rootnode-code 6.4.0 — file-transport: new script `pack_session.py` (include list, never folders, one report, `PACK_MANIFEST.txt`, refusals with nothing written); `references/method.md` v1.1 (§6.7 documents the tool, §8 names it, §9 gives each audit check a home); cc-design and repo-hygiene stay 6.3.1
- rootnode-projects 6.2.0 — project-audit: conditional file-transport parameter-block check (method §9 check 4); global-audit: conditional User Preferences trigger-line check (check 5); the other five Skills keep 6.1.0
- `generate_release_notes.py` — a Skill with no `metadata.predecessor` gets "new" only when the config names it in `new_skills`; otherwise a dash
- Catalog surfaces — README version badge; `audit/v6_3-release/` (15-case pack tests, record manifest, KF update blocks, release-notes config); `release-notes/` (two plugin notes, `catalog-v6.3.md`)

## Catalog v6.3 — fix after the merge (`fix/catalog-v6.3-rework`)

Fix per `design/root_DESIGN_catalog_v6_3.md` section D7. PR #40 was merged before its refute findings were fixed, so `rootnode-code` 6.4.0 and `rootnode-projects` 6.2.0 were on `main` without a release. This PR replaces them with 6.4.1 and 6.2.1. Release shape for catalog v6.3: `rootnode-projects/v6.2.1`, `rootnode-code/v6.4.1` and the umbrella `catalog-v6.3`; no tag for 6.4.0 or 6.2.0.

- rootnode-code 6.4.1 — file-transport: `pack_session.py` applies one guard to every file, the report included (never folders without regard to letter case, any `.git` folder, access-value names, links to outside the repo); stops when not started from the repo root or when `--name` holds a path; the size cap covers the report; the zip is written under a temporary name and a failed write leaves nothing; `references/method.md` §6.7 lists the refusals and the `SKIP` lines
- rootnode-projects 6.2.1 — global-audit: the trigger-line check starts only when a Project holds the parameter block or the user says they use the method; project-audit stays 6.2.0
- Catalog surfaces — pack tests 15 → 26 cases; `release-notes/rootnode-code-v6.4.1.md` and `rootnode-projects-v6.2.1.md` replace the 6.4.0 and 6.2.0 notes; `release-notes/catalog-v6.3.md` links the new versions
