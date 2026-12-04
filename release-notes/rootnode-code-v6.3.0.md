# root.node Code v6.3.0

Design and maintain Claude Code environments: environment design and remediation, repository hygiene scanning, verified file transport between chat and a repo, plus a migration guard and a bounded test-evidence Stop hook.

Part of [root.node catalog v6.2](https://github.com/drayline/rootnode-skills/releases/tag/catalog-v6.2).

## Install

- **claude.ai:** **Customize > Plugins > Add > Add marketplace** → `drayline/rootnode-skills`, turn on **Sync automatically**, then add `rootnode-code`.
- **Claude Code:** `claude plugin marketplace add drayline/rootnode-skills`, then `claude plugin install rootnode-code@rootnode`.
- **Manual:** upload `rootnode-code-v6.3.0.zip` from the assets below at **Customize > Plugins > Add > Upload plugin**.

Install once: on your account or locally in Claude Code, not both.

## Skills

| Skill | Was | Version |
|---|---|---|
| `rootnode-code:cc-design` | `rootnode-cc-design` v5.0.1 | 6.3.0 |
| `rootnode-code:file-transport` | new | 6.3.0 |
| `rootnode-code:repo-hygiene` | `rootnode-repo-hygiene` v5.0.0 | 6.2.0 |

## Changes in v6.3.0

- file-transport (new): moves files between a chat session and a machine chat cannot read as verified zips. Three legs: a pull zip built by one operator command that chat writes, a bundle chat builds with repo paths and a digest manifest, and a transport pack a Claude Code session builds at its end. Every file is checked by LF-normalized SHA-256. Ships three scripts: `receive_zip.py` (safe receive with digests), `build_bundle.py` (manifest and bundle) and `check_manifest.sh` (the gate a repo runs before any work).
- file-transport: the method reference records its evidence. The bundle and pack legs were in repeated use in one project; the pull leg was observed once, and its `tar.exe` template has not yet been observed.
- cc-design: the handoff reference and Step 5 point to file-transport when chat cannot read the delivery repo.
- Hooks unchanged: both stay opt-in per repository through `.claude/rootnode-gates.json`.

## Upgrading from v5.x

Turn off or delete the standalone `rootnode-*` Skills this plugin replaces, or both copies load.
