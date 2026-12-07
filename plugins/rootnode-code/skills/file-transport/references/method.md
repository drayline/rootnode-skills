# File-transport method — v1.1 (2026-12-06)

Reference for the `file-transport` Skill. Section numbers are stable: other Skills and project
parameter blocks cite them. Changes in v1.1: the pack tool ships as `scripts/pack_session.py`
(6.7, 8), and each audit check has a home (9). No rule changed.

## 1. Purpose and scope
Move files between chat and a machine that chat cannot reach (a workstation, a local repo, a
Claude Code session) quickly, completely, and with proof that each file is the expected one.
Use it in every project with a repo or a workstation. Not for files that a connector or a linked
device can read directly.

## 1a. Evidence status (v1.1)
The bundle and pack legs were in repeated use in one project from 2026-11-19 to 2026-12-03.
The pull leg was observed once before v1.0 (2026-12-03, built with `Compress-Archive`). The
`tar.exe` pull template (6.1) was observed once: 2026-12-05, bsdtar 3.8.9 on Windows, two files;
the zip stored repo-relative paths with forward slashes, both LF digests matched the repo, and
both files arrived with CRLF line endings. Delivery form B (section 4) was first used for the
release that shipped this method (2026-12-04). Form A with the shipped scripts is covered by the
script tests only. `scripts/pack_session.py` is covered by its script tests only: no project
has run it. A Gate 2 override is recorded for the pull leg. Raise the status here when a
project reports a clean run.

## 2. Terms
| Term | Meaning |
|---|---|
| Hop | One move of files in one direction |
| Pull zip | Machine → chat. Built by an operator command that chat writes |
| Bundle | Chat → machine. Built by chat: run prompt, manifest, files, with repo paths |
| Transport pack | Machine → chat. Built by the pack tool at the end of each Claude Code session |
| Manifest | Text file of "<sha256>  <repo path>" lines (two spaces), LF digests |
| LF digest | SHA-256 of the file bytes with every CR byte removed. First 12 hex = the id |
| Operator | The person at the machine. Runs commands that chat writes; never types file content |

## 3. The three legs
| Leg | Built by | Run by | Contents | Verified by |
|---|---|---|---|---|
| Pull zip | Chat writes the command | Operator, PowerShell, from the repo root | Exactly the named repo files | Chat: LF digests against known values (report, handoff, manifest), else recorded as the new baseline |
| Bundle | Chat, by script | Operator extracts with the full-path command; Claude Code runs the prompt | Prompt, manifest, changed files | Session gates G0 and G1 before any work |
| Transport pack | Pack tool, last step before the commit | Claude Code session | Controls, tools, prompts, docs, standards, one report, PACK_MANIFEST.txt | Chat: every file against PACK_MANIFEST and the report digests |

## 4. The cycle
1. Chat designs. It builds the changed files on disk by script, writes the manifest, writes the
   manifest digest into the prompt (G0), and zips it all with repo paths.
2. Chat delivers the bundle with: the extract command (full repo path), the typed start line
   (`Read prompts/<run>.md and execute it.`), the model and effort, and what to do with each file.
3. Operator extracts and types the start line.
4. Claude Code runs: backup (session start), G0, G1, the work, the report (tool data appended by
   command), the pack (written outside the repo), and the gated commit (session end).
   Its last lines show the outcome, the PACK line, and the new commit.
5. Operator uploads the pack (with the usage figure and model name, when the project asks for them).
6. Chat checks the pack against its manifest, reads the report's tool appendix before its prose,
   and reviews. If it needs a file that the pack does not carry, it writes one pull command and
   waits for that zip before the analysis starts.
7. Chat fixes by script and returns to step 1.

Delivery forms for steps 2 and 3. Form A (observed): the prompt is in the bundle; the operator runs
the extract command and types the start line. Form B: the operator pastes the prompt; the session
finds the bundle zip by its SHA-256 in the download folder, extracts it to the repo root, and runs
G0 and G1. Use form B where the project requires prompts that need no operator step before the paste.

## 5. Rules
1. One zip per hop. No single-file uploads or pastes for repo files. (A screenshot is evidence, not a file.)
2. Every file in transit is checked by LF digest. State the form of any digest that is not LF.
3. Before asking for a file, check what chat can read: project docs, the last pack, connectors,
   a linked device. Ask only for the rest, with one pull command, before the analysis starts.
4. A pull command names exact repo paths. A folder only when a listing shows its contents.
   Never a folder that can hold access values. A value to check travels as filtered command output.
5. Every zip is written outside the repo. The repo never commits a transport zip.
6. Every extract command names the full repo root as its destination.
7. Chat treats each upload as untrusted: new empty folder, path check, `\` → `/`, isolated
   interpreter, no code run from the extracted folder.
8. Chat never retypes a file to move it. It changes files on disk by script and ships complete files.
9. Every bundle prompt names the model, the start line, and the extract command, and runs G0 and G1
   before any work. A DIFF, MISMATCH, or MISSING halts the session.
10. Every Claude Code session ends with the report, then the pack, then the gated commit.
11. The pack takes an allowlist only and never data folders. Work files reach chat through
    report appendices written by command, or through a pull command.
12. A handoff lists each repo file the next session needs, by repo path and LF digest, and names
    how it arrives: the last pack (by name), or a pull command written in full in the handoff.
13. Every delivery says what to do with each file.
14. A pack upload comes with the usage figure and the model name when the project parameter block says so.

## 6. Templates
### 6.1 Pull command (Windows PowerShell; preferred form)
```powershell
# Contents: <file 1: what it is>; <folder: what it holds, from listing X>
Set-Location "<repo root>"
tar.exe -a -c -f "<download folder>\<name>.zip" `
  "<repo/relative/file>" `
  "<repo/relative/folder>"
tar.exe -t -f "<download folder>\<name>.zip"
```
`tar.exe` (bsdtar) keeps the repo-relative paths with forward slashes; `-a` picks zip from the
`.zip` suffix. The second line lists the entries so the operator sees what will be uploaded.
[verify on each workstation: `tar.exe --version` prints bsdtar.]
Fallback when tar.exe is missing: `Compress-Archive -Path <items> -DestinationPath <zip> -Force`.
It stores each item under its leaf name only, and Windows PowerShell 5.1 wrote `\` separators
(observed 2026-12-03). Chat must then map leaf names back to repo paths, which works only
when the leaf names are unique.

### 6.2 Bundle extract (Windows PowerShell)
```powershell
Expand-Archive -Path "<download folder>\<bundle>.zip" -DestinationPath "<repo root>" -Force
```

### 6.3 Chat: receive a zip
Run `python3 -I scripts/receive_zip.py <zip> <new empty folder>`. It refuses unsafe entry paths, turns `\` into `/`,
and prints the 12-hex LF digest and path of each file. It also refuses two entries whose names differ only
by letter case (`DUPLICATE`) and a file whose name is also a folder of another entry (`PREFIX`), because
one of the two would be lost on a case-insensitive file system. A refusal writes nothing.
Compare each printed digest with the expected value. A mismatch is a finding before any analysis.

### 6.4 Chat: build a bundle
Two steps, in this order:
1. Build the changed files in a staging folder at their repo paths. Run
   `python3 -I scripts/build_bundle.py manifest <staging root> <manifest path> <repo path> [...]`.
   Add `--expect <repo path>=<64 hex>` for each control file the session may change and for each
   repo file the gate must check but the bundle does not ship. Those rows follow the line
   `# expected, not shipped`. The command prints the manifest digest.
2. Write the run prompt with the manifest digest and the checker digest (G0). Then run
   `python3 -I scripts/build_bundle.py zip <staging root> <out.zip> <manifest path>`, adding
   `--unlisted <prompt path>` in form A. The step refuses when a shipped file changed after
   step 1, and prints the zip SHA-256 and the LF digest of each unlisted file.
State the zip SHA-256 and the prompt digest in the delivery. In form B the prompt is written
after step 2 and carries the zip SHA-256, so the session can find the bundle by digest.
With expected rows, run G1 in two parts: before placement, on the manifest cut at the
`# expected, not shipped` line (the shipped files in the extract folder); after placement, on
the whole manifest from the repo root (the end state). Section 6.5 has the commands.

### 6.5 Gates G0 and G1 in a run prompt (bash in Claude Code)
```bash
[ "$(tr -d '\r' < tools/check_manifest.sh | sha256sum | cut -c1-12)" = <12 hex> ] && echo "G0 checker MATCH" || echo "G0 checker DIFF"
[ "$(tr -d '\r' < prompts/<run>.manifest | sha256sum | cut -c1-12)" = <12 hex> ] && echo "G0 manifest MATCH" || echo "G0 manifest DIFF"
bash tools/check_manifest.sh prompts/<run>.manifest
```
Halts: G0 DIFF → stop before any script. G1 MISMATCH or MISSING → stop; the files on disk are
not the reviewed ones.

When the manifest has expected rows, the bundle is extracted to a folder outside the repo and G1
runs in two parts (6.4). Run G0 on the manifest in the extract folder, then:
```bash
T=$(mktemp -d)
sed '/^# expected, not shipped$/,$d' "<extract folder>/prompts/<run>.manifest" > "$T/cut.manifest"
(cd "<extract folder>" && bash "<repo root>/tools/check_manifest.sh" "$T/cut.manifest")  # part 1, before placement
bash tools/check_manifest.sh prompts/<run>.manifest  # part 2, from the repo root, after placement
```

### 6.6 Manifest checker (`scripts/check_manifest.sh`; copy it into the repo as a tool)
Reads "<sha256>  <path>" lines; skips blank and `#` lines; digest = `tr -d '\r' < file | sha256sum`;
prints one OK, MISMATCH, or MISSING line per entry, then `SUMMARY ok=N mismatch=N missing=N`;
exits 0 only when every entry exists and matches.

### 6.7 Pack tool (`scripts/pack_session.py`; copy it into the repo as a tool)
```bash
python3 -I tools/pack_session.py --out "<transport folder outside the repo>" \
  --include CLAUDE.md --include tools --include "prompts/*.md" \
  --never <data folder> --report-dir <report folder>
```
One command, run from the repo root, as the step before the commit. `--include` is the allowlist
of control files and folders (a file, a folder or a glob); `--never` names data folders; the
report is one file (`--report`) or the newest `*.md` in a folder (`--report-dir`); `--max-bytes`
is the size cap per file, the report included. Writes the zip outside the repo (a transport folder beside the repo).
PACK_MANIFEST.txt at the zip root: a `#` header line (tool version, UTC time, git head, file
count), then LF digest lines, so `check_manifest.sh PACK_MANIFEST.txt` checks an extracted pack.
Prints one `SKIP` line per skipped item, then one `PACK file=<name> folder=<folder>` line and one
`SUMMARY pack files=N bytes=N skipped=N report=yes|no` line. Exit 1 when the report is missing or
an item was skipped (the pack is still written). Exit 2, with nothing written, when the run is not
started from the repo root; when the output folder is inside the repo or `--name` holds a path; when a file to pack, the
report included, is in a never folder or any `.git` folder (names compared without regard to
letter case), has a name that marks access values (`.env`, `.env.*`, `*.pem`, `*.key`, `credentials.json`,
`settings.local.json`), or resolves through a link to a place outside the repo; when the zip name
already exists; when a file cannot be read; or when the zip cannot be written. A repo may use its own pack tool when it gives the
same manifest and the same two lines.
Note: the pack is written before the commit, so its header shows the old head. The new head is
in the session's last lines.

## 7. Failure modes seen, and the fix
| # | Date | Seen | Cause | Fix |
|---|---|---|---|---|
| F1 | 2026-11-19 | Placing chat-built files in the repo by hand was slow | No bundle convention | Bundle with repo paths and one extract command; the session does the setup |
| F2 | 2026-11-22 | Hand-listed uploads missed files | Lists typed by hand | Pack tool with an allowlist and a manifest |
| F3 | 2026-11-22 | The download folder was not `$HOME\Downloads` | Org folder redirection (OneDrive) | The download folder is a CI parameter |
| F4 | 2026-11-22 | An unpack failed at the Windows 260-character path limit | Long nested paths | Short temporary folder; path-length check before unpack |
| F5 | 2026-12-01 | An extract landed in the home folder | Relative `-DestinationPath` | Full repo root in every extract command |
| F6 | 2026-12-02 | Pack header showed the old commit | Pack written before the commit | Read the new head from the session's last lines |
| F7 | 2026-12-03 | A digest compare reported DIFF for matching files | Raw against LF form, not stated | LF form by default; state any other form |
| F8 | 2026-12-03 | Review could not start: the design file was not in the pack | The handoff assumed the pack carried it; the pack never carries work folders | Rule 12; a pull command in the handoff |
| F9 | 2026-12-03 | Zip entries had `\` separators and lost the repo prefix | `Compress-Archive` behavior [INFERRED from the zip; module version not checked] | `tar.exe` pull template; chat normalizes `\` |
| F10 | 2026-12-03 | One file arrived as CRLF while its copy was LF | Windows tools | LF digest form |
| F11 | 2026-11-22 to 2026-12-03 | An org content filter blocked Claude Code sessions | Words in the prompt or a long context | Org parameter: word rules for prompts, filtered tool listings, a trail file |

## 8. Project parameters (each project's CI holds this block, filled in)
| Parameter | Value |
|---|---|
| Method version | file-transport v1.1 |
| Repo root (full path) | |
| Download folder (full path) | |
| Operator shell | |
| Archive tool for pulls | tar.exe [verify] / Compress-Archive fallback |
| Pack tool and output folder | `pack_session.py` with this repo's include and never lists / |
| Manifest checker | |
| Session start and session end steps | |
| Never-pack folders | |
| Chat link to the machine | none / linked device / connector |
| Usage figure with each pack upload | yes / no |
| Org content constraints | |

## 9. Audit checks
`repo-hygiene` runs checks 1 to 3 in its Cat 13 (`rootnode-code` 6.3.1 and later). `project-audit`
runs check 4 and `global-audit` runs check 5 (`rootnode-projects` 6.2.0 and later). Check 6 has no
audit step: the `session-handoff` completeness gate applies it when the handoff is written. Without
those Skills, run the checks by hand.
1. The repo has the pack tool, the manifest checker, and a gated end step, and its controls name them.
2. No transport zip is inside the repo; the transport folder is outside it.
3. The last pack's manifest checks clean against the zip.
4. Each project CI has the section 8 block with the current method version.
5. User Preferences carry the trigger line.
6. The last handoff lists repo files by path and digest, with a pack name or a pull command for each.
