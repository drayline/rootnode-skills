# root.node Projects v6.2.1

Audit and optimize Claude Projects and the claude.ai global layer: Project scorecard, global-layer scorecard, full-stack audit, anti-pattern detection, memory and context-budget optimization, project brief.

Part of [root.node catalog v6.3](https://github.com/drayline/rootnode-skills/releases/tag/catalog-v6.3).

## Install

- **claude.ai:** **Customize > Plugins > Add > Add marketplace** → `drayline/rootnode-skills`, turn on **Sync automatically**, then add `rootnode-projects`.
- **Claude Code:** `claude plugin marketplace add drayline/rootnode-skills`, then `claude plugin install rootnode-projects@rootnode`.
- **Manual:** upload `rootnode-projects-v6.2.1.zip` from the assets below at **Customize > Plugins > Add > Upload plugin**.

Install once: on your account or locally in Claude Code, not both.

## Skills

| Skill | Was | Version |
|---|---|---|
| `rootnode-projects:anti-pattern-detection` | `rootnode-anti-pattern-detection` v5.0.0 | 6.1.0 |
| `rootnode-projects:context-budget` | `rootnode-context-budget` v5.0.1 | 6.1.0 |
| `rootnode-projects:full-stack-audit` | `rootnode-full-stack-audit` v5.0.1 | 6.1.0 |
| `rootnode-projects:global-audit` | `rootnode-global-audit` v5.0.1 | 6.2.1 |
| `rootnode-projects:memory-optimization` | `rootnode-memory-optimization` v5.0.0 | 6.1.0 |
| `rootnode-projects:project-audit` | `rootnode-project-audit` v5.0.1 | 6.2.0 |
| `rootnode-projects:project-brief` | `rootnode-project-brief` v5.0.0 | 6.1.0 |

## Changes in v6.2.1

- project-audit: when a Project works with a repo or machine that chat cannot read, the audit checks that the Custom Instructions hold the file-transport parameter block and that its method version is current. The check does not run for other Projects.
- global-audit: when a Project holds the file-transport parameter block, or the user says they use the method, the audit checks that User Preferences carry the trigger line and that the line is scoped to repos and machines Claude cannot read.
- 6.2.0 was on the marketplace for a short time on 2026-12-06 and has no release. Its global-audit check started whenever the file-transport Skill was installed. 6.2.1 replaces it.

## Upgrading from v5.x

Turn off or delete the standalone `rootnode-*` Skills this plugin replaces, or both copies load.
