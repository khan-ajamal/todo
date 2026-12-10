"""Checks the Ticked design canvas files for drift.

Usage: python3 design/tools/lint.py [project_dir]
Exits 1 and lists every problem, or prints "clean".
"""
import json, os, re, subprocess, sys, tempfile

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'project')
problems = []
def bad(f, msg): problems.append(f'{f}: {msg}')

files = sorted(f for f in os.listdir(root) if f.endswith('.dc.html'))
canvas = json.load(open(os.path.join(root, 'canvas.json')))
listed = set(canvas['boards'])

# Every file is on the canvas, every board has a file.
for f in sorted(set(files) - listed): bad(f, 'file not listed in canvas.json')
for f in sorted(listed - set(files)): bad(f, 'listed in canvas.json but no file')
if not os.path.exists(os.path.join(root, 'ticked.css')): bad('ticked.css', 'missing')

COLOUR = re.compile(r'#[0-9A-Fa-f]{3,8}\b|\brgba?\(|\bhsla?\(')
for f in files:
    s = open(os.path.join(root, f)).read()
    if '<script src="./support.js"></script>' not in s: bad(f, 'missing support.js line')
    if '<link rel="stylesheet" href="ticked.css">' not in s: bad(f, 'does not link ticked.css')
    if 'body{margin:0}' not in s.replace(' ', ''): bad(f, 'no body{margin:0}')
    # Colours come only from ticked.css.
    for m in COLOUR.finditer(s):
        line = s.count('\n', 0, m.start()) + 1
        bad(f, f'line {line}: raw colour {m.group(0)}')
    if '\u2014' in s: bad(f, 'long dash')
    # Static links point at files that exist.
    for h in re.findall(r'href="([^"{}#]+\.dc\.html)"', s):
        if h not in files: bad(f, f'link to missing {h}')
    for n in re.findall(r'<dc-import name="([^"{}]+)"', s):
        if n + '.dc.html' not in files: bad(f, f'imports missing {n}')
    # Tags open and close in pairs.
    for t in ['sc-for', 'sc-if', 'dc-import', 'a', 'button', 'span', 'div', 'svg', 'p', 'h1', 'h2', 'nav', 'x-dc', 'helmet', 'label']:
        o, c = len(re.findall(rf'<{t}[\s>]', s)), len(re.findall(rf'</{t}>', s))
        if o != c: bad(f, f'<{t}> opened {o}, closed {c}')
    for m in re.finditer(r'<script type="text/x-dc"[^>]*>(.*?)</script>', s, re.S):
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as t: t.write(m.group(1))
        r = subprocess.run(['node', '--check', t.name], capture_output=True, text=True)
        os.unlink(t.name)
        if r.returncode: bad(f, 'script does not parse: ' + r.stderr.strip().splitlines()[-1])

# Every screen on the light page has a dark twin that is the same screen switched to dark.
pages = {p['name']: p['id'] for p in canvas.get('pages', [])}
if 'Light' not in pages: bad('canvas.json', 'no page named Light')
for f, b in canvas['boards'].items():
    if 'Light' not in pages or b.get('page') != pages['Light']: continue
    twin = f.replace('.dc.html', 'Dark.dc.html')
    if twin not in files: bad(f, f'no dark twin {twin}'); continue
    t = open(os.path.join(root, twin)).read()
    if f'<dc-import name="{f[:-8]}" theme="dark"' not in t: bad(twin, f'is not {f[:-8]} with theme="dark"')

if problems:
    print('\n'.join(problems)); print(f'{len(problems)} problems'); sys.exit(1)
print(f'clean: {len(files)} files')
