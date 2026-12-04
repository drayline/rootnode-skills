# python3 -I receive_zip.py <zip> <new empty folder>
import hashlib, os, sys, zipfile
src, dest = sys.argv[1], sys.argv[2]
os.makedirs(dest, exist_ok=False)
with zipfile.ZipFile(src) as z:
    for i in z.infolist():
        if i.is_dir():
            continue
        parts = i.filename.replace('\\', '/').split('/')
        if i.filename[:1] in ('/', '\\') or ':' in parts[0] or any(p in ('', '.', '..') for p in parts):
            raise SystemExit('UNSAFE ' + i.filename)
        path = os.path.join(dest, *parts)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = z.read(i)
        with open(path, 'wb') as f:
            f.write(data)
        print(hashlib.sha256(data.replace(b'\r', b'')).hexdigest()[:12], '/'.join(parts))
