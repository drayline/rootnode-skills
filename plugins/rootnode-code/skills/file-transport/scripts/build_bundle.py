"""Build a file-transport bundle in two steps (method section 6.4).

Step 1, the manifest:
  python3 -I build_bundle.py manifest <staging root> <manifest path> <repo path> [...] [--expect <repo path>=<64 hex> ...]
Writes the manifest of LF digests and prints its digest. The run prompt holds that digest
and the checker's digest (gate G0).
  Form A (the prompt travels in the bundle): write the prompt before step 2 and pass it
  with --unlisted.
  Form B (the operator pastes the prompt): run step 2 first, then write the prompt with
  the manifest digest, the checker's digest and the zip SHA-256.

Step 2, the zip:
  python3 -I build_bundle.py zip <staging root> <out.zip> <manifest path> [--unlisted <repo path> ...]
Refuses when a shipped file changed after step 1. Zips the shipped files, the manifest and
each unlisted file (the run prompt in form A), and prints the zip SHA-256.

--expect rows go after the line "# expected, not shipped": the gate checks them in the repo,
and step 2 does not zip them. Use them for control files the session may change and for
files already in the repo. Paths are repo-relative with forward slashes.
"""
import hashlib, os, re, sys, zipfile

MARK = '# expected, not shipped'


def lf(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r', b'')).hexdigest()


def local(root, rel):
    parts = rel.split('/')
    if rel[:1] == '/' or '\\' in rel or ':' in parts[0] or any(p in ('', '.', '..') for p in parts):
        raise SystemExit('BAD PATH ' + rel)
    return os.path.join(root, *parts)


def split_flag(args, flag):
    values, rest, i = [], [], 0
    while i < len(args):
        if args[i] == flag:
            if i + 1 == len(args):
                raise SystemExit('missing value after ' + flag)
            values.append(args[i + 1])
            i += 2
        else:
            rest.append(args[i])
            i += 1
    return values, rest


def manifest(args):
    expects, args = split_flag(args, '--expect')
    if len(args) < 3:
        raise SystemExit(__doc__)
    root, man, paths = args[0], args[1], args[2:]
    lines = ['%s  %s' % (lf(local(root, p)), p) for p in paths]
    if expects:
        lines.append(MARK)
        for e in expects:
            p, _, h = e.rpartition('=')
            if not re.fullmatch(r'[0-9a-f]{64}', h):
                raise SystemExit('BAD DIGEST ' + e)
            local(root, p)
            lines.append('%s  %s' % (h, p))
    out = local(root, man)
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    with open(out, 'w', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('MANIFEST %s  %s  shipped=%d expected=%d' % (lf(out), man, len(paths), len(expects)))


def bundle(args):
    unlisted, args = split_flag(args, '--unlisted')
    if len(args) != 3:
        raise SystemExit(__doc__)
    root, out, man = args
    shipped = []
    with open(local(root, man), newline='') as f:
        for line in f.read().replace('\r', '').split('\n'):
            if line == MARK:
                break
            if not line or line.startswith('#'):
                continue
            want, _, rel = line.partition('  ')
            if lf(local(root, rel)) != want:
                raise SystemExit('CHANGED after the manifest: ' + rel)
            shipped.append(rel)
    for rel in unlisted:
        if rel in shipped or rel == man:
            raise SystemExit('LISTED, not unlisted: ' + rel)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for rel in shipped + [man] + unlisted:
            z.write(local(root, rel), rel)
    for rel in unlisted:
        print('UNLISTED %s  %s' % (lf(local(root, rel)), rel))
    with open(out, 'rb') as f:
        print('ZIP %s  %s  files=%d' % (hashlib.sha256(f.read()).hexdigest(), out, len(shipped) + 1 + len(unlisted)))


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ('manifest', 'zip'):
        raise SystemExit(__doc__)
    (manifest if sys.argv[1] == 'manifest' else bundle)(sys.argv[2:])
