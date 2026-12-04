"""Release-notes config for catalog v6.2 (file-transport Skill).

Consumed by the repo-root generate_release_notes.py:
    py -3 generate_release_notes.py --config audit/v6_2-release/release-notes-v6.2-config.py

Plugin order follows .claude-plugin/marketplace.json. Build spec:
design/root_DESIGN_file_transport.md (locked 2026-12-03).
rootnode-code goes to 6.3.0 and rootnode-governance to 6.2.0; the other four plugins do not change.
"""

CATALOG_RELEASE = "catalog-v6.2"

PLUGINS = [
    {
        "name": "rootnode-code",
        "version": "6.3.0",
        "summary": "New Skill file-transport; cc-design points to it",
        "changes": [
            "file-transport (new): moves files between a chat session and a machine chat cannot read as "
            "verified zips. Three legs: a pull zip built by one operator command that chat writes, a bundle "
            "chat builds with repo paths and a digest manifest, and a transport pack a Claude Code session "
            "builds at its end. Every file is checked by LF-normalized SHA-256. Ships three scripts: "
            "`receive_zip.py` (safe receive with digests), `build_bundle.py` (manifest and bundle) and "
            "`check_manifest.sh` (the gate a repo runs before any work).",
            "file-transport: the method reference records its evidence. The bundle and pack legs were in "
            "repeated use in one project; the pull leg was observed once, and its `tar.exe` template has not "
            "yet been observed.",
            "cc-design: the handoff reference and Step 5 point to file-transport when chat cannot read the "
            "delivery repo.",
            "Hooks unchanged: both stay opt-in per repository through `.claude/rootnode-gates.json`.",
        ],
    },
    {
        "name": "rootnode-governance",
        "version": "6.2.0",
        "summary": "session-handoff lists repo files with a route",
        "changes": [
            "session-handoff: a file the next session needs from a repo or machine that chat cannot read is "
            "listed by repo path and LF digest, with its route: a named transport pack or a pull command "
            "written in the handoff. The template carries the pull command, and the completeness gate checks "
            "that every such file has a route.",
        ],
    },
]

EXPECTED_COUNT = 2
