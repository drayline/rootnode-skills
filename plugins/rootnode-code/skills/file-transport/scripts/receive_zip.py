# python3 -I receive_zip.py <zip> <new empty folder>
# Checks every entry name before it writes any file (method rule 7): no absolute path, no
# drive letter, no "." or ".." part, no duplicate. Then extracts with "\" turned into "/" and
# prints the 12-hex LF digest and the repo path of each file.
import hashlib, os, sys, zipfile
src, dest = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(src) as z:
    entries, seen = [], set()
    for i in z.infolist():
        if i.is_dir():
            continue
        name = i.filename.replace('\\', '/')
        parts = name.split('/')
        if name[:1] == '/' or ':' in parts[0] or any(p in ('', '.', '..') for p in parts):
            raise SystemExit('UNSAFE ' + i.filename)
        if name in seen:
            raise SystemExit('DUPLICATE ' + i.filename)
        seen.add(name)
        entries.append((i, parts))
    os.makedirs(dest, exist_ok=False)
    for i, parts in entries:
        path = os.path.join(dest, *parts)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = z.read(i)
        with open(path, 'wb') as f:
            f.write(data)
        print(hashlib.sha256(data.replace(b'\r', b'')).hexdigest()[:12], '/'.join(parts))
