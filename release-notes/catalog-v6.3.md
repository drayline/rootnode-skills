root.node catalog v6.3: `file-transport` ships its pack tool, and the two chat-side audit Skills check a Project's file-transport setup.

## What's in v6.3

- **Pack tool.** `rootnode-code:file-transport` now ships `pack_session.py`. A Claude Code session runs it as its last step before the commit. It packs only the files on an include list, adds one session report and a manifest of digests, and writes the zip outside the repo. It stops and writes nothing when a file to pack, the report included, is in a never-pack folder or a `.git` folder, has a name that marks access values, or resolves through a link to a place outside the repo.
- **Method v1.1.** The method reference documents the shipped tool and says which Skill runs each audit check. No rule changed. A project that holds the parameter block updates its method version to v1.1.
- **Audit checks.** `project-audit` checks that a Project that works with a repo holds the file-transport parameter block. `global-audit` checks that User Preferences carry the trigger line. Both checks run only for a setup that uses file transport.
- **Release notes.** A Skill is marked "new" only in the release that adds it.
- **Unchanged.** Four plugins keep their versions. The `rootnode-code` hooks are unchanged and stay opt-in. The eval suites have not been rerun; treat all plugins as unmeasured.

## Install

- **claude.ai (recommended):** **Customize > Plugins > Add > Add marketplace** → `drayline/rootnode-skills`, turn on **Sync automatically**, then add the plugins you want.
- **Claude Code with an API key:** `claude plugin marketplace add drayline/rootnode-skills`, then `claude plugin install <plugin>@rootnode`. Run `claude plugin update` for new versions.
- If synced plugins do not appear in a Claude Code session that was already open, run `/reload-plugins` or restart Claude Code.
- Install each plugin once: on your account or locally, not both.

## Download

The six plugin zips are attached below. Upload one at **Customize > Plugins > Add > Upload plugin**. A manual upload does not update itself; the marketplace does.

GitHub auto-attaches "Source code (zip / tar.gz)" to every release; those are the raw repository, not the plugins. Ignore them.

## Plugins

### [rootnode-projects v6.2.1](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-projects/v6.2.1)

Audit and optimize Claude Projects and the claude.ai global layer. New since 6.1.0: conditional file-transport checks in `project-audit` and `global-audit`.

Skills: `anti-pattern-detection`, `context-budget`, `full-stack-audit`, `global-audit`, `memory-optimization`, `project-audit`, `project-brief`.

### [rootnode-code v6.4.1](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-code/v6.4.1)

Design and maintain Claude Code environments, and move files between chat and a repo. New in 6.4.1: `file-transport` ships `pack_session.py` and method v1.1. The hooks are unchanged and stay opt-in.

Skills: `cc-design`, `file-transport`, `repo-hygiene`.

### [rootnode-prompts v6.1.0](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-prompts/v6.1.0)

Compile and score prompts. New in 6.1.0: the example identity trait asks for the grounds of each conclusion instead of reasoning in the response; agent harness designs keep token budgets out of the agent's prompt.

Skills: `block-selection`, `domain-agentic-context`, `domain-business-strategy`, `domain-content-communications`, `domain-research-analysis`, `domain-software-engineering`, `identity-blocks`, `output-blocks`, `prompt-compilation`, `prompt-validation`, `reasoning-blocks`.

### [rootnode-tuning v6.1.0](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-tuning/v6.1.0)

Diagnose Claude behavioral tendencies and produce countermeasures. New in 6.1.0: tendencies #16 and #17, the prompt-visible budget defect, and Fable 5.2 facets on #11, #12, #13 and #15.

Skills: `behavioral-tuning`.

### [rootnode-governance v6.2.0](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-governance/v6.2.0)

Govern autonomous work: critic gate, mode router, handoff readiness check, session handoff, and profile builder. New in 6.2.0: `session-handoff` lists repo files with their digest and route.

Skills: `critic-gate`, `handoff-trigger-check`, `mode-router`, `profile-builder`, `session-handoff`.

### [rootnode-skill-builder v6.1.0](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-skill-builder/v6.1.0)

Build, review, and evaluate Skills. New in 6.1.0: Fable 5.2 calibration.

Skills: `skill-builder`.

## Site

[rootnode.design](https://rootnode.design/)
