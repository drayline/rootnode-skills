# python3 -I build_bundle.py <staging root> <out.zip> <manifest repo path> <repo path> [<repo path> ...]
import hashlib, os, sys, zipfile
root, out, manifest, paths = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
lines = []
for rel in paths:
    with open(os.path.join(root, *rel.split('/')), 'rb') as f:
        lines.append('%s  %s' % (hashlib.sha256(f.read().replace(b'\r', b'')).hexdigest(), rel))
os.makedirs(os.path.dirname(os.path.join(root, *manifest.split('/'))), exist_ok=True)
with open(os.path.join(root, *manifest.split('/')), 'w', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for rel in paths + [manifest]:
        z.write(os.path.join(root, *rel.split('/')), rel)
