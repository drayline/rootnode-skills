# file-transport — promotion provenance (SBD §4.2)

Build: rootnode-code 6.3.0, catalog v6.2, 2026-12-03. First build; no predecessor.

## Gate 2 evidence

| Leg | Occurrences | Window | Structural consistency | Verdict |
|---|---|---|---|---|
| Bundle (chat → machine) | Repeated, one production project | 2026-11-19 to 2026-12-03 | Same shape each run: repo-path zip, LF-digest manifest, prompt-held digests, extract command | Pass (account of the origin handoff; not re-verified in the build) |
| Transport pack (machine → chat) | Repeated, same project | 2026-11-22 to 2026-12-03 | Same tool, allowlist, manifest and report each session | Pass (same basis) |
| Pull zip (machine → chat) | One, 2026-12-03 (17 files, built with `Compress-Archive`) | one day | n/a | Thin: operator override |

## Override (pull leg)

A. Long, 2026-12-03: the pull leg completes the method, and its first use removed a known failure (a handoff that left out review inputs, so the review could not start). The method reference §1a states the evidence status; the `tar.exe` template is marked "not observed" until a project reports a run.

## Evolution items

None: first build. Changes from the origin text (delivery form B, usage figure as a project parameter, scripts split out of the reference) are mechanical consequences of locked decisions D1.5 and D1.8.
