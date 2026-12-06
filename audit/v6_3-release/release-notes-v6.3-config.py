"""Release-notes config for catalog v6.3 (pack tool, transport audit checks).

Consumed by the repo-root generate_release_notes.py:
    py -3 generate_release_notes.py --config audit/v6_3-release/release-notes-v6.3-config.py

Plugin order follows .claude-plugin/marketplace.json. Build spec:
design/root_DESIGN_catalog_v6_3.md (locked 2026-12-06).
rootnode-projects goes to 6.2.0 and rootnode-code to 6.4.0; the other four plugins do not change.
No Skill is new in this release, so no plugin has a new_skills list.
"""

CATALOG_RELEASE = "catalog-v6.3"

PLUGINS = [
    {
        "name": "rootnode-projects",
        "version": "6.2.0",
        "summary": "file-transport checks in project-audit and global-audit",
        "changes": [
            "project-audit: when a Project works with a repo or machine that chat cannot read, the audit "
            "checks that the Custom Instructions hold the file-transport parameter block and that its "
            "method version is current. The check does not run for other Projects.",
            "global-audit: when the file-transport Skill is installed, or a Project holds its parameter "
            "block, the audit checks that User Preferences carry the trigger line and that the line is "
            "scoped to repos and machines Claude cannot read.",
        ],
    },
    {
        "name": "rootnode-code",
        "version": "6.4.0",
        "summary": "file-transport ships a pack tool; method v1.1",
        "changes": [
            "file-transport: new script `pack_session.py` builds the transport pack at the end of a "
            "Claude Code session. It packs only the files on an include list, with one session report "
            "and a `PACK_MANIFEST.txt` of LF digests, and writes the zip outside the repo.",
            "file-transport: the pack tool stops and writes nothing when the output folder is inside the "
            "repo, when an include reaches a never-pack folder, or when a file name marks access values "
            "(`.env`, `*.pem`, `*.key`, `credentials.json`, `settings.local.json`).",
            "file-transport: method v1.1. Section 6.7 documents the shipped tool, the parameter block "
            "names it, and section 9 says which Skill runs each audit check. No rule changed. Update the "
            "method version in each project's parameter block to v1.1.",
            "cc-design and repo-hygiene are unchanged at 6.3.1. Hooks unchanged.",
        ],
    },
]

EXPECTED_COUNT = 2
