#!/usr/bin/env bash
# pack_session.py tests (catalog v6.3). Run from the repo root:
#   bash audit/v6_3-release/file-transport-pack-tests.sh
# Python: PY when it is set; else "py -3" when the py launcher exists (Windows); else python3.
# Works in a new temp folder; writes nothing in the repo. Prints PASS or FAIL per case and a
# TESTS line; exits 0 only when every case passes.
set -u
if [ -z "${PY:-}" ]; then if command -v py > /dev/null 2>&1; then PY="py -3"; else PY=python3; fi; fi
S="$(pwd)/plugins/rootnode-code/skills/file-transport/scripts"
T=$(mktemp -d); pass=0; fail=0
ok() { if [ "$1" = 0 ]; then echo "PASS $2"; pass=$((pass+1)); else echo "FAIL $2"; fail=$((fail+1)); fi; }
lf() { tr -d '\r' < "$1" | sha256sum | cut -d' ' -f1; }
zips() { ls "$1"/*.zip 2> /dev/null | wc -l | tr -d ' '; }
pack() { o=$1; shift; ( cd "$T/repo" && $PY -I "$S/pack_session.py" --out "$o" "$@" ) > "$T/last.out" 2>&1; }

# A "repo" (a git repo with no commit): controls, a tools folder, a docs tree, a data folder, an
# access file, a nested .git folder, two reports.
mkdir -p "$T/repo/tools" "$T/repo/docs/sub" "$T/repo/data" "$T/repo/reports" "$T/repo/vendor/.git" "$T/ext"
cd "$T/repo" || exit 1
git init -q . ; printf 'v\n' > vendor/.git/config; printf 'n\n' > data/notes.md; printf 's\n' > "$T/ext/s.txt"
printf 'c\r\nd\r\n' > CLAUDE.md; printf 't\n' > tools/t.sh; printf 'a\n' > docs/a.md; printf 'b\n' > docs/sub/b.md
printf 'row\n' > data/rows.csv; printf 'KEY=1\n' > tools/.env; printf 'old\n' > reports/r1.md; printf 'new\n' > reports/r2.md
head -c 3000 /dev/zero > docs/big.bin; printf 'x\n' > "$T/ext/outside_report.md"
$PY -I -c "import os,sys; os.utime(sys.argv[1], (1000000000, 1000000000))" reports/r1.md
cd - > /dev/null || exit 1

# 1. A complete pack: file, folder and glob includes; the newest report; exit 0.
pack "$T/o1" --include CLAUDE.md --include tools/t.sh --include 'docs/**/*.md' --report-dir reports --max-bytes 1000; rc=$?
[ $rc -eq 0 ] && grep -q '^SUMMARY pack files=5 bytes=[0-9]* skipped=0 report=yes$' "$T/last.out" && grep -q "^PACK file=repo_pack_.*Z.zip folder=" "$T/last.out"; ok $? "complete pack exits 0 with PACK and SUMMARY lines"
$PY -I "$S/receive_zip.py" "$T"/o1/*.zip "$T/x1" > /dev/null; ok $? "the pack passes receive_zip.py"
( cd "$T/x1" && bash "$S/check_manifest.sh" PACK_MANIFEST.txt | grep -q '^SUMMARY ok=5 mismatch=0 missing=0$' ); ok $? "PACK_MANIFEST.txt checks clean with check_manifest.sh"
head -1 "$T/x1/PACK_MANIFEST.txt" | grep -Eq '^# pack_session [0-9.]+ utc=[0-9]{8}-[0-9]{6}Z head=[0-9a-z]+ files=5$'; ok $? "manifest header has version, UTC time, head and file count"
grep -q "^$(lf "$T/repo/CLAUDE.md")  CLAUDE.md$" "$T/x1/PACK_MANIFEST.txt"; ok $? "a CRLF file is listed by its LF digest"
[ -f "$T/x1/reports/r2.md" ] && [ ! -e "$T/x1/reports/r1.md" ]; ok $? "the newest report is taken, the older one is not"
[ ! -e "$T/x1/data" ] && [ ! -e "$T/x1/tools/.env" ]; ok $? "files outside the include list are not packed"

# 2. Refusals: nothing is written (exit 2, no zip, no output folder).
pack "$T/repo/out" --include CLAUDE.md --report-dir reports; [ $? -eq 2 ] && grep -q '^OUT INSIDE REPO' "$T/last.out" && [ ! -e "$T/repo/out" ]; ok $? "an output folder inside the repo is refused"
pack "$T/o2" --include CLAUDE.md --include data --never data --report-dir reports; [ $? -eq 2 ] && grep -q '^NEVER data/' "$T/last.out" && [ ! -e "$T/o2" ]; ok $? "an include that reaches a never folder is refused"
pack "$T/o3" --include tools --report-dir reports; [ $? -eq 2 ] && grep -q '^NEVER tools/.env' "$T/last.out" && [ ! -e "$T/o3" ]; ok $? "a file named for access values is refused"
pack "$T/o4" --include ../x --report-dir reports; [ $? -eq 2 ] && grep -q '^BAD PATH' "$T/last.out" && [ ! -e "$T/o4" ]; ok $? "an include outside the repo is refused"

pack "$T/o9" --include CLAUDE.md --report data/rows.csv --never data; [ $? -eq 2 ] && grep -q '^NEVER data/rows.csv' "$T/last.out" && [ ! -e "$T/o9" ]; ok $? "a report in a never folder is refused"
pack "$T/o10" --include CLAUDE.md --report tools/.env; [ $? -eq 2 ] && grep -q '^NEVER tools/.env' "$T/last.out" && [ ! -e "$T/o10" ]; ok $? "a report named for access values is refused"
pack "$T/o11" --include CLAUDE.md --report-dir data --never data; [ $? -eq 2 ] && grep -q '^NEVER data/notes.md' "$T/last.out" && [ ! -e "$T/o11" ]; ok $? "a report folder inside a never folder is refused"
pack "$T/o12" --include CLAUDE.md --include data --never DATA --report-dir reports; [ $? -eq 2 ] && grep -q '^NEVER data/' "$T/last.out" && [ ! -e "$T/o12" ]; ok $? "a never folder is matched without regard to letter case"
pack "$T/o13" --include vendor --report-dir reports; [ $? -eq 2 ] && grep -q '^NEVER vendor/.git/config' "$T/last.out" && [ ! -e "$T/o13" ]; ok $? "a nested .git folder is refused"
( cd "$T/repo/docs" && $PY -I "$S/pack_session.py" --out ../packs --include a.md ) > "$T/last.out" 2>&1; [ $? -eq 2 ] && grep -q '^NOT REPO ROOT' "$T/last.out" && [ ! -e "$T/repo/packs" ]; ok $? "a run from a subfolder is refused"
pack "$T/o16" --include CLAUDE.md --report-dir reports --name ../repo/x; [ $? -eq 2 ] && grep -q '^BAD NAME' "$T/last.out" && [ ! -e "$T/o16" ] && [ "$(zips "$T/repo")" = 0 ]; ok $? "a --name that holds a path is refused"
printf 'f\n' > "$T/afile"; pack "$T/afile" --include CLAUDE.md --report-dir reports; [ $? -eq 2 ] && grep -q '^WRITE FAILED' "$T/last.out" && [ "$(ls "$T" | grep -c '\.part$')" = 0 ]; ok $? "an output folder that cannot be made is refused, with no part file left"
ln -s "$T/ext" "$T/repo/linked" 2> /dev/null; ln -s "$T/ext/outside_report.md" "$T/repo/reports/zlink.md" 2> /dev/null
if [ -L "$T/repo/linked" ] && [ -L "$T/repo/reports/zlink.md" ]; then
  pack "$T/o17" --include CLAUDE.md --report reports/zlink.md; [ $? -eq 2 ] && grep -q '^OUTSIDE reports/zlink.md' "$T/last.out" && [ ! -e "$T/o17" ]; ok $? "a report that is a link to outside the repo is refused"
  pack "$T/o14" --include CLAUDE.md --include 'linked/**/*.txt' --report-dir reports; [ $? -eq 2 ] && grep -q '^OUTSIDE linked/s.txt' "$T/last.out" && [ ! -e "$T/o14" ]; ok $? "a glob through a link to outside the repo is refused"
else ok 0 "link case not run: this system copies instead of linking"; ok 0 "link case not run: this system copies instead of linking"; fi
rm -rf "$T/repo/linked" "$T/repo/reports/zlink.md"

# 3. Incomplete packs: the zip is written and the exit code is 1.
pack "$T/o5" --include CLAUDE.md --include nothere.md --report-dir reports; [ $? -eq 1 ] && grep -q '^SKIP nomatch nothere.md' "$T/last.out" && grep -q 'skipped=1 report=yes' "$T/last.out" && [ "$(zips "$T/o5")" = 1 ]; ok $? "an include with no match is reported and exits 1"
pack "$T/o6" --include CLAUDE.md --include docs/big.bin --report-dir reports --max-bytes 1000; [ $? -eq 1 ] && grep -q '^SKIP size docs/big.bin' "$T/last.out" && [ "$(zips "$T/o6")" = 1 ]; ok $? "a file over the size cap is skipped and exits 1"
pack "$T/o7" --include CLAUDE.md; [ $? -eq 1 ] && grep -q 'skipped=0 report=no' "$T/last.out" && [ "$(zips "$T/o7")" = 1 ]; ok $? "a missing report exits 1"

pack "$T/o15" --include CLAUDE.md --report docs/big.bin --max-bytes 1000; [ $? -eq 1 ] && grep -q '^SKIP size docs/big.bin' "$T/last.out" && grep -q 'skipped=1 report=no' "$T/last.out" && [ "$(zips "$T/o15")" = 1 ]; ok $? "a report over the size cap is skipped and exits 1"

# 4. A named report outside the repo is stored under _report/.
pack "$T/o8" --include CLAUDE.md --report "$T/ext/outside_report.md" --name demo; rc=$?
$PY -I "$S/receive_zip.py" "$T"/o8/demo_pack_*.zip "$T/x8" > /dev/null; [ $rc -eq 0 ] && [ -f "$T/x8/_report/outside_report.md" ]; ok $? "an outside report is stored under _report/ and --name sets the prefix"

rm -rf "$T"
echo "TESTS pass=$pass fail=$fail"
[ "$fail" -eq 0 ]
