# root.node Code v6.3.1

Design and maintain Claude Code environments: environment design and remediation, repository hygiene scanning, verified file transport between chat and a repo, plus a migration guard and a bounded test-evidence Stop hook.

Part of [root.node catalog v6.2](https://github.com/drayline/rootnode-skills/releases/tag/catalog-v6.2).

## Install

- **claude.ai:** **Customize > Plugins > Add > Add marketplace** → `drayline/rootnode-skills`, turn on **Sync automatically**, then add `rootnode-code`.
- **Claude Code:** `claude plugin marketplace add drayline/rootnode-skills`, then `claude plugin install rootnode-code@rootnode`.
- **Manual:** upload `rootnode-code-v6.3.1.zip` from the assets below at **Customize > Plugins > Add > Upload plugin**.

Install once: on your account or locally in Claude Code, not both.

## Skills

| Skill | Was | Version |
|---|---|---|
| `rootnode-code:cc-design` | `rootnode-cc-design` v5.0.1 | 6.3.1 |
| `rootnode-code:file-transport` | new | 6.3.1 |
| `rootnode-code:repo-hygiene` | `rootnode-repo-hygiene` v5.0.0 | 6.3.1 |

## Changes in v6.3.1

- file-transport: the bundle steps are stated in the right order for both delivery forms. When the prompt travels in the bundle, write the prompt and then build the zip. When the operator pastes the prompt, build the zip first, because the prompt carries the zip SHA-256.
- file-transport: `receive_zip.py` refuses two entries whose names differ only by letter case, and a file whose name is also a folder of another entry. Both are refused before any file is written.
- file-transport: the method reference gives the commands for the two-part manifest gate, and its evidence status records the first observed run of the `tar.exe` pull template.
- cc-design: a reviewer run with `claude -p` names each command it must execute in `--allowedTools`, and a blocked digest check says whether the digest could not be computed or did not match.
- repo-hygiene: Cat 13 checks a repo that uses the file-transport method for its pack tool, manifest checker and gated end step, for transport zips inside the repo, and for a clean pack manifest.
- Hooks unchanged.

## Upgrading from v5.x

Turn off or delete the standalone `rootnode-*` Skills this plugin replaces, or both copies load.
