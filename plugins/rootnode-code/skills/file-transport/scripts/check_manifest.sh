#!/usr/bin/env bash
# check_manifest.sh <manifest> — run from the repo root.
# Manifest lines: "<sha256>  <repo path>" (two spaces). Blank lines and # lines are skipped.
# Digest form: SHA-256 of the file bytes with every CR byte removed (LF digest).
# Prints one OK, MISMATCH or MISSING line per entry, then a SUMMARY line.
# Exit 0 only when every entry exists and matches; exit 2 on a usage error.
set -u
[ $# -eq 1 ] && [ -f "$1" ] || { echo "usage: check_manifest.sh <manifest>" >&2; exit 2; }
ok=0; mismatch=0; missing=0
while IFS= read -r line || [ -n "$line" ]; do
  line=${line%$'\r'}
  case "$line" in ''|'#'*) continue ;; esac
  want=${line%%  *}; path=${line#*  }
  if [ ! -f "$path" ]; then echo "MISSING  $path"; missing=$((missing+1)); continue; fi
  got=$(tr -d '\r' < "$path" | sha256sum | cut -d' ' -f1)
  if [ "$got" = "$want" ]; then echo "OK       $path"; ok=$((ok+1))
  else echo "MISMATCH $path want=${want:0:12} got=${got:0:12}"; mismatch=$((mismatch+1)); fi
done < "$1"
echo "SUMMARY ok=$ok mismatch=$mismatch missing=$missing"
[ "$mismatch" -eq 0 ] && [ "$missing" -eq 0 ] && [ "$ok" -gt 0 ]
