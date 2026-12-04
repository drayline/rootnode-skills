root.node catalog v6.2: a new Skill, `file-transport`, moves files between a chat session and a machine chat cannot read as verified zips.

## What's in v6.2

- **New Skill: `rootnode-code:file-transport`.** Three legs: a pull zip built by one command that chat writes, a bundle chat builds with repo paths and a digest manifest, and a transport pack a Claude Code session builds at its end. Every file is checked by SHA-256 of its bytes with carriage returns removed, so Windows line endings do not break the check. Three scripts ship with it: a safe receive for uploaded zips, a bundle builder, and the manifest checker a repo runs before any work.
- **Evidence status.** The bundle and pack legs were in repeated use in one project. The pull leg was observed once, and its `tar.exe` template has not yet been observed. The method reference records this.
- **Pointers.** `cc-design` points to `file-transport` when chat cannot read the delivery repo. `session-handoff` lists each repo file the next session needs with its digest and its route: a named pack or a pull command written in the handoff.
- **Unchanged.** Four plugins stay at 6.1.0. The `rootnode-code` hooks are unchanged and stay opt-in. The eval suites have not been rerun; treat all plugins as unmeasured.

## Install

- **claude.ai (recommended):** **Customize > Plugins > Add > Add marketplace** → `drayline/rootnode-skills`, turn on **Sync automatically**, then add the plugins you want.
- **Claude Code with an API key:** `claude plugin marketplace add drayline/rootnode-skills`, then `claude plugin install <plugin>@rootnode`. Run `claude plugin update` for new versions.
- If synced plugins do not appear in a Claude Code session that was already open, run `/reload-plugins` or restart Claude Code.
- Install each plugin once: on your account or locally, not both.

## Download

The six plugin zips are attached below. Upload one at **Customize > Plugins > Add > Upload plugin**. A manual upload does not update itself; the marketplace does.

GitHub auto-attaches "Source code (zip / tar.gz)" to every release; those are the raw repository, not the plugins. Ignore them.

## Plugins

### [rootnode-projects v6.1.0](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-projects/v6.1.0)

Audit and optimize Claude Projects and the claude.ai global layer. New in 6.1.0: a stale-caution check in `memory-optimization`.

Skills: `anti-pattern-detection`, `context-budget`, `full-stack-audit`, `global-audit`, `memory-optimization`, `project-audit`, `project-brief`.

### [rootnode-code v6.3.0](https://github.com/drayline/rootnode-skills/releases/tag/rootnode-code/v6.3.0)

Design and maintain Claude Code environments, and move files between chat and a repo. New in 6.3.0: the `file-transport` Skill; `cc-design` points to it. The hooks are unchanged and stay opt-in.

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
