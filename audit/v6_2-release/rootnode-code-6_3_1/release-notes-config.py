"""Release-notes config for the rootnode-code 6.3.1 single-plugin cut.

Consumed by the repo-root generate_release_notes.py:
    py -3 generate_release_notes.py --config audit/v6_2-release/rootnode-code-6_3_1/release-notes-config.py

Build spec: design/root_DESIGN_rootnode_code_6_3_1.md (locked 2026-12-05).
Only rootnode-code changes. The umbrella stays catalog-v6.2.
"""

CATALOG_RELEASE = "catalog-v6.2"

PLUGINS = [
    {
        "name": "rootnode-code",
        "version": "6.3.1",
        "summary": "file-transport fixes, a headless-reviewer rule, transport checks in repo-hygiene",
        "changes": [
            "file-transport: the bundle steps are stated in the right order for both delivery forms. When "
            "the prompt travels in the bundle, write the prompt and then build the zip. When the operator "
            "pastes the prompt, build the zip first, because the prompt carries the zip SHA-256.",
            "file-transport: `receive_zip.py` refuses two entries whose names differ only by letter case, "
            "and a file whose name is also a folder of another entry. Both are refused before any file is "
            "written.",
            "file-transport: the method reference gives the commands for the two-part manifest gate, and "
            "its evidence status records the first observed run of the `tar.exe` pull template.",
            "cc-design: a reviewer run with `claude -p` names each command it must execute in "
            "`--allowedTools`, and a blocked digest check says whether the digest could not be computed "
            "or did not match.",
            "repo-hygiene: Cat 13 checks a repo that uses the file-transport method for its pack tool, "
            "manifest checker and gated end step, for transport zips inside the repo, and for a clean "
            "pack manifest.",
            "Hooks unchanged.",
        ],
    },
]

EXPECTED_COUNT = 1
