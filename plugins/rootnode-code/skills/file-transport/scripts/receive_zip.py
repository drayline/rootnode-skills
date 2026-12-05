# python3 -I receive_zip.py <zip> <new empty folder>
# Checks every entry name before it writes any file (method rule 7): no absolute path, no
# drive letter, no "." or ".." part, no duplicate (names are compared case-folded), and no
# file whose name is also a folder of another entry. Then extracts with "\" turned into "/"
# and prints the 12-hex LF digest and the repo path of each file.
import hashlib, os, sys, zipfile
src, dest = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(src) as z:
    entries, seen, folders = [], set(), set()
    for i in z.infolist():
        if i.is_dir():
            continue
        name = i.filename.replace('\\', '/')
        parts = name.split('/')
        if name[:1] == '/' or ':' in parts[0] or any(p in ('', '.', '..') for p in parts):
            raise SystemExit('UNSAFE ' + i.filename)
        key = name.casefold()
        if key in seen:
            raise SystemExit('DUPLICATE ' + i.filename)
        seen.add(key)
        for n in range(1, len(parts)):
            folders.add('/'.join(parts[:n]).casefold())
        entries.append((i, parts))
    for i, parts in entries:
        if '/'.join(parts).casefold() in folders:
            raise SystemExit('PREFIX ' + i.filename)
    os.makedirs(dest, exist_ok=False)
    for i, parts in entries:
        path = os.path.join(dest, *parts)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = z.read(i)
        with open(path, 'wb') as f:
            f.write(data)
        print(hashlib.sha256(data.replace(b'\r', b'')).hexdigest()[:12], '/'.join(parts))
