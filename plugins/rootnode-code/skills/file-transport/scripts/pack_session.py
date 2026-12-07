"""Build a transport pack: one zip of named repo files plus one session report (method section 6.7).

Run from the repo root, as the step before the commit:
  python3 -I pack_session.py --out <folder outside the repo> --include <path or glob> [...]
      [--never <folder> ...] [--report <file> | --report-dir <folder>] [--max-bytes <n>] [--name <prefix>]

--include     A repo-relative file, folder or glob ("**" crosses folders). Repeat it. This is the
              allowlist: nothing else is packed.
--never       A repo-relative folder that must never be packed (data, work files). Repeat it.
              Names are compared without regard to letter case.
--report      The session report: a repo-relative path, or a full path outside the repo
              (stored under _report/).
--report-dir  Take the newest *.md in this folder as the report.
--max-bytes   Size cap for one file, the report included (default 1000000). A larger file is skipped.
--name        Zip name prefix (default: the repo folder name). Letters, digits, ".", "_" and "-" only.

Refusals (exit 2, nothing written). The run stops when: git reports a repo top level that is not
the current folder; the output folder is inside the repo; --name holds a path; a file to pack, the report included, is in a never folder
or in any ".git" folder, has a name that marks access values (.env, .env.*, *.pem, *.key,
credentials.json, settings.local.json), or resolves through a link to a place outside the repo;
the zip name already exists; a file cannot be read; the zip cannot be written.

Writes <out>/<prefix>_pack_<UTC time>Z.zip. PACK_MANIFEST.txt at the zip root holds a header
line (tool version, UTC time, git head, file count) and one "<sha256>  <path>" line per file;
the digest is the LF digest (SHA-256 of the bytes with every CR byte removed).
Prints one SKIP line per skipped item (no match, over the size cap, not a file, a subfolder that
is a link or cannot be read), then one PACK line and one SUMMARY line.
Exit 0: complete. Exit 1: the pack was written, but the report is missing or an item was skipped.
"""
import argparse, fnmatch, glob, hashlib, os, re, subprocess, sys, time, zipfile

VERSION = '1.0'
SECRET = ('.env', '.env.*', '*.pem', '*.key', 'credentials.json', 'settings.local.json')


def refuse(msg):
    print(msg)
    raise SystemExit(2)


def rel_ok(rel):
    parts = rel.split('/')
    return not (rel[:1] == '/' or '\\' in rel or ':' in parts[0] or any(p in ('', '.', '..') for p in parts))


def lf(data):
    return hashlib.sha256(data.replace(b'\r', b'')).hexdigest()


def git(*args):
    try:
        return subprocess.run(('git',) + args, capture_output=True, text=True).stdout.strip()
    except OSError:
        return ''


def inside(path, root):
    return path == root or path.startswith(root + os.sep)


def guard(rel, root, never):
    """Refuse a repo-relative file that must not travel. Checks the name as given and the place it resolves to."""
    real = os.path.realpath(os.path.join(root, rel))
    if not inside(real, root):
        refuse('OUTSIDE ' + rel)
    for name in {rel, os.path.relpath(real, root).replace(os.sep, '/')}:
        low = name.casefold()
        parts = low.split('/')
        if '.git' in parts or any(low == n or low.startswith(n + '/') for n in never):
            refuse('NEVER ' + rel)
        if any(fnmatch.fnmatch(parts[-1], s) for s in SECRET):
            refuse('NEVER ' + rel)


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument('--out', required=True)
    ap.add_argument('--include', action='append', default=[])
    ap.add_argument('--never', action='append', default=[])
    ap.add_argument('--report')
    ap.add_argument('--report-dir')
    ap.add_argument('--max-bytes', type=int, default=1000000)
    ap.add_argument('--name')
    try:
        a = ap.parse_args()
    except SystemExit:
        refuse(__doc__)
    root = os.path.realpath(os.getcwd())
    top = git('rev-parse', '--show-toplevel')
    if top and os.path.isdir(top) and not os.path.samefile(top, root):
        refuse('NOT REPO ROOT ' + root)
    out = os.path.realpath(a.out)
    if inside(out, root):
        refuse('OUT INSIDE REPO ' + a.out)
    if not a.include:
        refuse('NO INCLUDE')
    if a.name and not re.fullmatch(r'[A-Za-z0-9._-]+', a.name):
        refuse('BAD NAME ' + a.name)
    for rel in a.include + [n.strip('/') for n in a.never]:
        if not rel_ok(rel):
            refuse('BAD PATH ' + rel)
    never = [n.strip('/').casefold() for n in a.never]

    files, skipped = set(), []
    for inc in a.include:
        hits = glob.glob(inc, recursive=True) if any(c in inc for c in '*?[') else ([inc] if os.path.lexists(inc) else [])
        found = set()
        for h in hits:
            if os.path.isdir(h):
                for d, dirs, names in os.walk(h, onerror=lambda e: skipped.append('unreadable ' + str(e.filename).replace(os.sep, '/'))):
                    found.update(os.path.join(d, n) for n in names)
                    skipped.extend('linkdir ' + os.path.join(d, n).replace(os.sep, '/') for n in dirs if os.path.islink(os.path.join(d, n)))
            else:
                found.add(h)
        if not found:
            skipped.append('nomatch ' + inc)
        files.update(f.replace(os.sep, '/') for f in found)

    packed, total = [], 0
    for rel in sorted(files):
        guard(rel, root, never)
        if not os.path.isfile(rel):
            skipped.append('notfile ' + rel)
        elif os.path.getsize(rel) > a.max_bytes:
            skipped.append('size ' + rel)
        else:
            packed.append((rel, rel))
            total += os.path.getsize(rel)

    report = a.report
    if a.report_dir and not report:
        cands = sorted(glob.glob(os.path.join(a.report_dir, '*.md')), key=os.path.getmtime)
        report = cands[-1] if cands else None
    has_report = False
    if report and os.path.isfile(report):
        given = os.path.abspath(report)
        full = os.path.realpath(report)
        if inside(given, root):
            arc = os.path.relpath(given, root).replace(os.sep, '/')
            guard(arc, root, never)
        else:
            arc = '_report/' + os.path.basename(given)
            if any(fnmatch.fnmatch(os.path.basename(p).casefold(), s) for p in (given, full) for s in SECRET) or inside(full, root):
                refuse('NEVER ' + report)
        if os.path.getsize(full) > a.max_bytes:
            skipped.append('size ' + arc)
        else:
            has_report = True
            if arc not in [p for p, _ in packed]:
                packed.append((arc, full))
                total += os.path.getsize(full)

    head = git('rev-parse', '--verify', '-q', 'HEAD') or 'none'
    stamp = time.strftime('%Y%m%d-%H%M%S', time.gmtime())
    name = '%s_pack_%sZ.zip' % (a.name or os.path.basename(root), stamp)
    final = os.path.join(out, name)
    if os.path.exists(final):
        refuse('EXISTS ' + final)
    blobs = []
    for arc, src in packed:
        try:
            with open(src, 'rb') as f:
                blobs.append((arc, f.read()))
        except OSError:
            refuse('UNREADABLE ' + arc)
    lines = ['# pack_session %s utc=%sZ head=%s files=%d' % (VERSION, stamp, head, len(blobs))]
    lines += ['%s  %s' % (lf(data), arc) for arc, data in blobs]
    part = final + '.part'
    try:
        os.makedirs(out, exist_ok=True)
        with zipfile.ZipFile(part, 'w', zipfile.ZIP_DEFLATED) as z:
            for arc, data in blobs:
                z.writestr(arc, data)
            z.writestr('PACK_MANIFEST.txt', '\n'.join(lines) + '\n')
        os.replace(part, final)
    except OSError:
        if os.path.isfile(part):
            os.remove(part)
        refuse('WRITE FAILED ' + final)
    for s in skipped:
        print('SKIP ' + s)
    print('PACK file=%s folder=%s' % (name, out))
    print('SUMMARY pack files=%d bytes=%d skipped=%d report=%s' % (len(blobs), total, len(skipped), 'yes' if has_report else 'no'))
    raise SystemExit(0 if has_report and not skipped else 1)


if __name__ == '__main__':
    main()
