# file-transport — placement note (SBD §4.1)

Build: rootnode-code 6.3.0, catalog v6.2, 2026-12-03. Spec: `design/root_DESIGN_file_transport.md`.

## Surface placement

Both. Chat writes pull commands, builds bundles and receives zips; a Claude Code session runs the gates and builds the transport pack. Plugin `rootnode-code`, because two of the three legs run in Claude Code and `cc-design`, the main consumer, is in the same plugin.

## Gate 1 — decomposition

A multi-step procedure, triggered by intent ("send me the files", "package this for Claude Code", "check this zip"), producing a deliverable (a command, a bundle, a verified receive), reusable across projects. Hybrid placement: the enforcement half (session-end pack, gated commit, G0 and G1) lives in each repo's controls and tools, not in the Skill. The Skill ships the manifest checker so a repo can adopt it.

## Composition

| Skill | Relation | Contract |
|---|---|---|
| `cc-design` | Producer of run prompts; this Skill packages and gates what the prompt runs on | Soft pointer from cc-design Step 5 and `chat-to-code-handoff-patterns.md` §3 (same plugin) |
| `session-handoff` | Lists repo files and their route; this Skill moves and verifies them | session-handoff carries the rule and the pull template inline, with a soft pointer (cross-plugin; works alone) |
| `repo-hygiene` | Roadmap: may run method §9 audit checks | Not in this cut |
| `handoff-trigger-check` | Decides readiness | No overlap |

## Duplication audit

| Adjacent Skill | Vocabulary | Verb | Verdict |
|---|---|---|---|
| `session-handoff` | handoff, continuation, KF delta | write | distinct |
| `cc-design` | CLAUDE.md, topology, session prompt | design | distinct; "handoff bundle" phrasing overlaps, so the description names zips, pull commands and packs and routes prompt design to cc-design |
| `repo-hygiene` | sweep, findings | audit | distinct |

## Runtime tooling catalog (AEA §6)

Not applicable: `file-transport` is a procedure Skill, not runtime governance tooling.
