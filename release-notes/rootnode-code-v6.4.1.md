# root.node Code v6.4.1

Design and maintain Claude Code environments: environment design and remediation, repository hygiene scanning, verified file transport between chat and a repo, plus a migration guard and a bounded test-evidence Stop hook.

Part of [root.node catalog v6.3](https://github.com/drayline/rootnode-skills/releases/tag/catalog-v6.3).

## Install

- **claude.ai:** **Customize > Plugins > Add > Add marketplace** → `drayline/rootnode-skills`, turn on **Sync automatically**, then add `rootnode-code`.
- **Claude Code:** `claude plugin marketplace add drayline/rootnode-skills`, then `claude plugin install rootnode-code@rootnode`.
- **Manual:** upload `rootnode-code-v6.4.1.zip` from the assets below at **Customize > Plugins > Add > Upload plugin**.

Install once: on your account or locally in Claude Code, not both.

## Skills

| Skill | Was | Version |
|---|---|---|
| `rootnode-code:cc-design` | `rootnode-cc-design` v5.0.1 | 6.3.1 |
| `rootnode-code:file-transport` | — | 6.4.1 |
| `rootnode-code:repo-hygiene` | `rootnode-repo-hygiene` v5.0.0 | 6.3.1 |

## Changes in v6.4.1

- file-transport: new script `pack_session.py` builds the transport pack at the end of a Claude Code session. It packs only the files on an include list, with one session report and a `PACK_MANIFEST.txt` of LF digests, and writes the zip outside the repo.
- file-transport: the pack tool stops and writes nothing when it is not started from the repo root, when the output folder is inside the repo, or when a file to pack (the report included) is in a never-pack folder or a `.git` folder, has a name that marks access values (`.env`, `*.pem`, `*.key`, `credentials.json`, `settings.local.json`), or resolves through a link to a place outside the repo.
- file-transport: method v1.1. Section 6.7 documents the shipped tool, the parameter block names it, and section 9 says which Skill runs each audit check. No rule changed. Update the method version in each project's parameter block to v1.1.
- cc-design and repo-hygiene are unchanged at 6.3.1. Hooks unchanged.
- 6.4.0 was on the marketplace for a short time on 2026-12-06 and has no release. Its pack tool did not apply the never-folder and access-name checks to the report, compared folder names by letter case, and followed links out of the repo. 6.4.1 replaces it.

## Upgrading from v5.x

Turn off or delete the standalone `rootnode-*` Skills this plugin replaces, or both copies load.
