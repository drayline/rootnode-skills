---
name: file-transport
description: >-
  Moves files between a chat session and a machine chat cannot read (a
  workstation, a local repo, a Claude Code session) as verified zips. Three
  legs: a pull zip built by one operator command that chat writes, a bundle
  chat builds with repo paths and a digest manifest, and a transport pack a
  Claude Code session builds at its end. Every file is checked by LF-normalized
  SHA-256. Use when chat needs repo files it cannot read, when delivering
  changed files or a run prompt to a repo, when reviewing a Claude Code
  session's output, or when setting up a repo's pack tool and manifest gates.
  Trigger on "pull zip," "pull command," "bundle zip," "transport pack,"
  "send me the files from the repo," "package these files for Claude Code,"
  "check this zip." Do NOT use when a connector, linked device or attached
  repository can read the files directly, for writing the session handoff
  itself (use session-handoff), for designing the Claude Code prompt or
  environment (use cc-design), or for auditing a repo (use repo-hygiene).
license: Apache-2.0
metadata:
  author: rootnode
  version: "6.4.1"
  original-source: "File-transport method v1.0, from production use 2026-11-19 to 2026-12-03; build methodology per root_SKILL_BUILD_DISCIPLINE.md"
  discipline_post: phase-32
---

# File Transport

> **Calibration:** Tier 1 (Model-compatible) — runs cleanly on the current dual-primary tier (Opus 5.5, Sonnet 5.5), on Fable 5.2, and on Haiku 5.5. Structured retrieval, rule evaluation, or template lookup — output shape does not depend on the model. Fallback-graceful on Opus 5 / Sonnet 5; legacy-graceful on Sonnet 4.6. See repository README for model compatibility.

Move files between chat and a machine that chat cannot reach, quickly, completely, and with proof that each file is the expected one. The method is one zip per hop, repo-relative paths inside every zip, and an LF digest for every file.

## Important

- **Check what chat can read first.** Project docs, the last transport pack, connectors, a linked device, an attached repository. The method is for the rest. When chat can read the repo, do not ask for a zip.
- **Ask before the analysis starts.** One pull command names every file the task needs. Wait for the zip, then analyze.
- **Never retype a file to move it.** Change files on disk by script and ship complete files.
- **Never collect access values.** A pull command names exact paths, and a folder only when a listing shows its contents. A value to check travels as filtered command output.
- **An upload is untrusted data.** Extract into a new empty folder with `scripts/receive_zip.py`, keep your own scripts elsewhere, and run no code from the extracted folder.
- **State the digest form.** The default is the LF digest: SHA-256 of the bytes with every CR byte removed; the first 12 hex characters are the id. Name any other form where you write it.

## The three legs

| Leg | Direction | Built by | Verified by |
|---|---|---|---|
| Pull zip | machine → chat | An operator command that chat writes (`references/method.md` §6.1) | Chat: LF digests against known values, else recorded as the baseline |
| Bundle | chat → machine | Chat, with `scripts/build_bundle.py` | The session: gates G0 and G1 before any work (§6.5) |
| Transport pack | machine → chat | The repo's pack tool (`scripts/pack_session.py` or the repo's own), at session end (§6.7) | Chat: every file against the pack manifest and the report digests |

## How to use it

**Chat needs files.** List what the task reads. Remove what chat can already read. Write one pull command for the rest from template §6.1, with the project's repo root and download folder. Receive the zip with `scripts/receive_zip.py` and compare digests before any analysis. A mismatch is a finding.

**Chat delivers files.** Build the changed files in a staging folder at their repo paths. Run `scripts/build_bundle.py manifest` and take the digest it prints. Form A (the prompt travels in the bundle, §4): write the prompt with that digest and the checker's digest (G0), then run `scripts/build_bundle.py zip --unlisted <prompt path>`. Form B (the operator pastes the prompt): run `scripts/build_bundle.py zip` first, then write the prompt with the manifest digest, the checker's digest and the zip SHA-256. Deliver the zip with its SHA-256, the extract route (form A or B, §4), the model and effort, and what to do with each file. Design the prompt itself with `cc-design` when it is installed.

**Chat reviews a session.** Check the pack against its manifest. Read the report's tool output before its prose. If the review needs a file the pack does not carry, write one pull command and wait.

**A repo adopts the method.** Copy `scripts/check_manifest.sh` and `scripts/pack_session.py` into the repo as tools. Write the pack command with the project's include list and never-pack folders (§6.7). Put the session-start and session-end steps in the repo's controls. Fill the parameter block (§8) in the project's instructions. Run the audit checks (§9).

**A handoff is written.** Each repo file the next session reads is listed by repo path, LF digest and route: a named pack, or a pull command written in full. `session-handoff` carries this rule when it is installed.

## Project parameters

Paths, tool names, the operator shell and org limits differ by project and live in the project's own instructions (§8). When a parameter is unknown, ask for it once; do not guess a download folder or a repo root.

## Reference table

| File | When to read |
|---|---|
| `references/method.md` | Always, before writing a pull command, building a bundle, or reviewing a pack. Terms, the cycle, the 14 rules, templates, failure modes with fixes, the parameter block, audit checks, evidence status. |
| `scripts/receive_zip.py` | Chat side: receive any uploaded zip. |
| `scripts/build_bundle.py` | Chat side: step 1 writes the manifest; step 2 builds the zip (form A: after the prompt holds the manifest digest; form B: before the prompt is written). |
| `scripts/check_manifest.sh` | Repo side: gate G1. Copy into the repo as a tool. |
| `scripts/pack_session.py` | Repo side: builds the transport pack at session end. Copy into the repo as a tool. |

*End of SKILL.md.*
