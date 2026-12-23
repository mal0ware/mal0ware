# Checks the built folder without opening anything:
#   every file the README names exists, nothing in assets/ is unused, every image has both copies,
#   every SVG parses, stays under 1 MB, carries a title and a description, and holds no script,
#   no foreignObject and no outside reference; every #id an SVG points at exists in that SVG.
#   python tools/check.py [folder]     prints OK or the list of problems, then the links to try by hand
import sys, os, re, glob
from xml.etree import ElementTree as ET
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(OUT, 'assets')
bad = []
md = open(os.path.join(OUT, 'README.md'), encoding='utf-8').read()
refs = set(re.findall(r'(?:src|srcset)="([^"]+)"', md))
for r in sorted(refs):
    if re.match(r'[a-z]+:', r): bad.append(f'README loads an outside file: {r}')
    elif not os.path.isfile(os.path.join(OUT, r)): bad.append(f'missing: {r}')
used = {os.path.basename(r) for r in refs}
files = sorted(os.listdir(A))
for f in files:
    if f not in used: bad.append(f'unused: assets/{f}')
for f in files:
    if f.endswith('-light.svg') and f.replace('-light', '-dark') not in files: bad.append(f'no dark copy: {f}')
    if f.endswith('-dark.svg') and f.replace('-dark', '-light') not in files: bad.append(f'no light copy: {f}')
dark = re.findall(r'srcset="\./assets/([^"]+)-dark\.svg" /><img src="\./assets/([^"]+)-light\.svg"', md)
for d, l in dark:
    if d != l: bad.append(f'picture pairs {d} with {l}')
if md.count('<picture>') != len(dark): bad.append('a picture tag does not have the dark source then the light image')
n = 0
for f in files:
    p = os.path.join(A, f); size = os.path.getsize(p)
    if size >= 1_000_000: bad.append(f'over 1 MB: {f}')
    if not f.endswith('.svg'): continue
    n += 1
    s = open(p, encoding='utf-8').read()
    try: root = ET.fromstring(s)
    except Exception as e: bad.append(f'does not parse: {f}: {e}'); continue
    tags = {el.tag.split('}')[-1] for el in root.iter()}
    for t in ('script', 'foreignObject', 'image', 'a'):
        if t in tags: bad.append(f'{f} has a <{t}> element')
    if 'title' not in tags or 'desc' not in tags: bad.append(f'{f} has no title or description')
    if re.search(r'(?:href|src)\s*=\s*"(?!#)', s) or re.search(r'url\(\s*["\']?(?!#)', s) or '@import' in s:
        bad.append(f'{f} points outside itself')
    ids = set(re.findall(r'\bid="([^"]+)"', s))
    for i in set(re.findall(r'href="#([^"]+)"', s)) | set(re.findall(r'url\(#([^)]+)\)', s)):
        if i not in ids: bad.append(f'{f} points at #{i}, which is not there')
    for i in root.attrib.get('aria-labelledby', '').split():
        if i not in ids: bad.append(f'{f} aria-labelledby names #{i}, which is not there')
    css = ''.join(re.findall(r'<style>(.*?)</style>', s, flags=re.S))
    if css.count('{') != css.count('}'): bad.append(f'{f} has unbalanced braces in its CSS')
    for k in set(re.findall(r'animation:([A-Za-z0-9_]+)', css)) - {'none'}:
        if f'@keyframes {k}{{' not in css: bad.append(f'{f} animates {k} with no keyframes')
    for c in set(re.findall(r'class="([^"]+)"', s)):
        for one in c.split():
            if one != 'mv' and f'.{one}{{' not in css: bad.append(f'{f} uses class {one} with no rule')
    if css and 'prefers-reduced-motion' not in css: bad.append(f'{f} moves but ignores reduced motion')
    shapes = re.sub(r'<(title|desc|style)[^>]*>.*?</\1>', '', s, flags=re.S)
    if re.search(r'\b(nan|inf)\b', shapes, flags=re.I): bad.append(f'{f} has a broken number')
pv = open(os.path.join(OUT, 'preview.html'), encoding='utf-8').read()
for r in set(re.findall(r'src="([^"]+)"', pv)):
    if not os.path.isfile(os.path.join(OUT, r)): bad.append(f'preview.html names a missing file: {r}')
if '<script' in pv: bad.append('preview.html has a script')
if '\u2014' in md or '\u2013' in md: bad.append('README has a dash used as a pause')
print(f'{n} SVG files, {len(files)} files in assets, {sum(os.path.getsize(os.path.join(A, f)) for f in files)} bytes in all')
print('OK' if not bad else 'PROBLEMS:\n  ' + '\n  '.join(bad))
print('links:')
for u in sorted(set(re.findall(r'href="([^"]+)"', md))): print(' ', u)
sys.exit(1 if bad else 0)
