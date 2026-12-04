#!/usr/bin/env bash
# file-transport script tests (catalog v6.2). Run from the repo root:
#   bash audit/v6_2-release/file-transport-script-tests.sh            (Linux, macOS)
#   PY="py -3" bash audit/v6_2-release/file-transport-script-tests.sh (Git Bash on Windows)
# Works in a new temp folder; writes nothing in the repo. Prints PASS or FAIL per case and a
# TESTS line; exits 0 only when every case passes.
set -u
PY=${PY:-python3}
S="$(pwd)/plugins/rootnode-code/skills/file-transport/scripts"
T=$(mktemp -d); pass=0; fail=0
ok() { if [ "$1" = 0 ]; then echo "PASS $2"; pass=$((pass+1)); else echo "FAIL $2"; fail=$((fail+1)); fi; }
lf() { tr -d '\r' < "$1" | sha256sum | cut -d' ' -f1; }

# Staging tree: one CRLF file, one LF file; a "repo" that already holds a control file.
mkdir -p "$T/st/a/b" "$T/repo/ctl"
printf 'x\r\ny\r\n' > "$T/st/a/b/f.txt"; printf 'z\n' > "$T/st/g.txt"; printf 'c\n' > "$T/repo/ctl/c.md"
C=$(lf "$T/repo/ctl/c.md")

# 1. Form A: manifest, prompt holding its digest, zip with the prompt unlisted, receive, G1 in two parts.
out=$($PY -I "$S/build_bundle.py" manifest "$T/st" m/run.manifest a/b/f.txt g.txt --expect "ctl/c.md=$C")
md=$(echo "$out" | awk '/^MANIFEST/{print $2}'); [ "$md" = "$(lf "$T/st/m/run.manifest")" ]; ok $? "manifest digest printed and correct"
mkdir -p "$T/st/p"; echo "G0 manifest $md" > "$T/st/p/run.md"
$PY -I "$S/build_bundle.py" zip "$T/st" "$T/a.zip" m/run.manifest --unlisted p/run.md > "$T/zip.out"; ok $? "form A zip builds"
$PY -I "$S/receive_zip.py" "$T/a.zip" "$T/rx" > /dev/null; ok $? "receive form A zip"
grep -q "$md" "$T/rx/p/run.md"; ok $? "prompt in the bundle holds the manifest digest"
( cd "$T/rx" && sed '/^# expected, not shipped$/,$d' m/run.manifest > "$T/cut.manifest" && bash "$S/check_manifest.sh" "$T/cut.manifest" > /dev/null ); ok $? "G1 part 1 on shipped rows"
cp -r "$T/rx/." "$T/repo/"; ( cd "$T/repo" && bash "$S/check_manifest.sh" m/run.manifest | grep -q 'SUMMARY ok=3 mismatch=0 missing=0' ); ok $? "G1 part 2 end state incl. expected row"

# 2. A shipped file changed after the manifest: zip refuses.
printf 'changed\n' >> "$T/st/g.txt"
$PY -I "$S/build_bundle.py" zip "$T/st" "$T/b.zip" m/run.manifest > "$T/b.out" 2>&1; [ $? -ne 0 ] && grep -q 'CHANGED' "$T/b.out"; ok $? "zip refuses a file changed after the manifest"
printf 'z\n' > "$T/st/g.txt"

# 3. An unlisted path that the manifest lists: refused. 4. A bad --expect digest: refused.
$PY -I "$S/build_bundle.py" zip "$T/st" "$T/c.zip" m/run.manifest --unlisted g.txt > /dev/null 2>&1; [ $? -ne 0 ]; ok $? "unlisted path that is listed is refused"
$PY -I "$S/build_bundle.py" manifest "$T/st" m/x.manifest g.txt --expect "ctl/c.md=abc" > /dev/null 2>&1; [ $? -ne 0 ]; ok $? "bad expected digest is refused"

# 5. Unsafe entry after a safe one: nothing is written. 6. Duplicate entry: refused.
$PY -I -c "import zipfile,sys; z=zipfile.ZipFile(sys.argv[1],'w'); z.writestr('ok.txt','a'); z.writestr('../evil.py','b'); z.close()" "$T/u.zip"
$PY -I "$S/receive_zip.py" "$T/u.zip" "$T/ru" > "$T/u.out" 2>&1; [ $? -ne 0 ] && grep -q UNSAFE "$T/u.out" && [ ! -e "$T/ru" ] && [ ! -e "$T/evil.py" ]; ok $? "unsafe entry refused before any file is written"
$PY -I -c "import zipfile,sys,warnings; warnings.simplefilter('ignore'); z=zipfile.ZipFile(sys.argv[1],'w'); z.writestr('d.txt','a'); z.writestr('d.txt','b'); z.close()" "$T/d.zip"
$PY -I "$S/receive_zip.py" "$T/d.zip" "$T/rd" > "$T/d.out" 2>&1; [ $? -ne 0 ] && grep -q DUPLICATE "$T/d.out" && [ ! -e "$T/rd" ]; ok $? "duplicate entry refused"

# 7. Checker: a tampered file and a missing file fail the gate (positive controls).
( cd "$T/repo" && printf 'q\n' >> g.txt && rm a/b/f.txt && bash "$S/check_manifest.sh" m/run.manifest > "$T/k.out"; [ $? -ne 0 ] ) && grep -q '^MISMATCH g.txt' "$T/k.out" && grep -q '^MISSING  a/b/f.txt' "$T/k.out"; ok $? "checker reports MISMATCH and MISSING"

rm -rf "$T"
echo "TESTS pass=$pass fail=$fail"
[ "$fail" -eq 0 ]
