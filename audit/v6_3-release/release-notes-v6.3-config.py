"""Release-notes config for catalog v6.3 (pack tool, transport audit checks).

Consumed by the repo-root generate_release_notes.py:
    py -3 generate_release_notes.py --config audit/v6_3-release/release-notes-v6.3-config.py

Plugin order follows .claude-plugin/marketplace.json. Build spec:
design/root_DESIGN_catalog_v6_3.md (locked 2026-12-06).
rootnode-projects goes to 6.2.1 and rootnode-code to 6.4.1; the other four plugins do not change.
6.2.0 and 6.4.0 were on main from the merge of PR #40 until this fix and have no release (spec D7).
No Skill is new in this release, so no plugin has a new_skills list.
"""

CATALOG_RELEASE = "catalog-v6.3"

PLUGINS = [
    {
        "name": "rootnode-projects",
        "version": "6.2.1",
        "summary": "file-transport checks in project-audit and global-audit",
        "changes": [
            "project-audit: when a Project works with a repo or machine that chat cannot read, the audit "
            "checks that the Custom Instructions hold the file-transport parameter block and that its "
            "method version is current. The check does not run for other Projects.",
            "global-audit: when a Project holds the file-transport parameter block, or the user says they "
            "use the method, the audit checks that User Preferences carry the trigger line and that the "
            "line is scoped to repos and machines Claude cannot read.",
            "6.2.0 was on the marketplace for a short time on 2026-12-06 and has no release. Its "
            "global-audit check started whenever the file-transport Skill was installed. 6.2.1 replaces it.",
        ],
    },
    {
        "name": "rootnode-code",
        "version": "6.4.1",
        "summary": "file-transport ships a pack tool; method v1.1",
        "changes": [
            "file-transport: new script `pack_session.py` builds the transport pack at the end of a "
            "Claude Code session. It packs only the files on an include list, with one session report "
            "and a `PACK_MANIFEST.txt` of LF digests, and writes the zip outside the repo.",
            "file-transport: the pack tool stops and writes nothing when it is not started from the repo "
            "root, when the output folder is inside the repo, or when a file to pack (the report "
            "included) is in a never-pack folder or a `.git` folder, has a name that marks access values "
            "(`.env`, `*.pem`, `*.key`, `credentials.json`, `settings.local.json`), or resolves through a "
            "link to a place outside the repo.",
            "file-transport: method v1.1. Section 6.7 documents the shipped tool, the parameter block "
            "names it, and section 9 says which Skill runs each audit check. No rule changed. Update the "
            "method version in each project's parameter block to v1.1.",
            "cc-design and repo-hygiene are unchanged at 6.3.1. Hooks unchanged.",
            "6.4.0 was on the marketplace for a short time on 2026-12-06 and has no release. Its pack "
            "tool did not apply the never-folder and access-name checks to the report, compared folder "
            "names by letter case, and followed links out of the repo. 6.4.1 replaces it.",
        ],
    },
]

EXPECTED_COUNT = 2
