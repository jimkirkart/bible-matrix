#!/usr/bin/env python3
"""Vendor the Google Fonts used by the pages into site/assets/ (run once, needs network).
Usage: python3 tools/fonts.py SOURCE_DIR"""
import os, re, ssl, sys, urllib.request
src = sys.argv[1]; assets = os.path.join(os.path.dirname(__file__), '..', 'site', 'assets')
out = os.path.join(assets, 'fonts')
os.makedirs(out, exist_ok=True)
ctx = ssl.create_default_context(cafile=os.environ.get('SSL_CERT_FILE') or None)
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), context=ctx).read()
urls = set()
for f in os.listdir(src):
    if f.endswith('.html'):
        urls |= set(re.findall(r'https://fonts\.googleapis\.com/css2\?[^"]+', open(os.path.join(src, f), encoding='utf-8').read()))
css, seen = [], {}
for u in sorted(urls):
    for block in re.findall(r'/\*[^*]*\*/\s*@font-face\s*{[^}]*}', get(u.replace('&amp;', '&')).decode()):
        m = re.search(r'url\((https://fonts\.gstatic\.com/[^)]+)\)', block)
        key = re.sub(r'url\([^)]+\)', '', block)
        if key in seen: continue
        name = re.sub(r'[^A-Za-z0-9.]+', '_', m.group(1).split('/s/')[-1])
        open(os.path.join(out, name), 'wb').write(get(m.group(1)))
        seen[key] = 1; css.append(block.replace(m.group(1), '../fonts/' + name))
open(os.path.join(assets, 'css', 'fonts.css'), 'w').write('\n'.join(css) + '\n')
print(len(css), 'faces')
