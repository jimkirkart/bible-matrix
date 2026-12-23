#!/usr/bin/env python3
"""Pack a matrix data build into the website's data folder, site/data.

Usage: python3 tools/build.py BUILD_DIR

BUILD_DIR holds data/**/*.json (the output of the data tools). Each file
data/X.json becomes data/X.js, which stores the JSON text in window.__D;
offline.js answers the pages' requests for data/X.json from it, so the site
reads only its own files and needs no server. The pages themselves are edited
in this repository and are not touched.

site/data is rewritten from the build. The one exception is site/data/v, the
English versions made by versions.py: when the build holds no data/v, the
files already there are kept.
"""
import json, os, shutil, sys

src = os.path.realpath(sys.argv[1])
out = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', 'site'))
ddir = os.path.join(out, 'data')
keep = set() if os.path.isdir(os.path.join(src, 'data', 'v')) else {'v'}
if os.path.isdir(ddir):
    for name in os.listdir(ddir):
        path = os.path.join(ddir, name)
        if name not in keep:
            shutil.rmtree(path) if os.path.isdir(path) else os.remove(path)
n = 0
for root, _, files in os.walk(os.path.join(src, 'data')):
    for f in files:
        if not f.endswith('.json'):
            continue
        rel = os.path.relpath(os.path.join(root, f), src).replace(os.sep, '/')
        text = open(os.path.join(root, f), encoding='utf-8').read()
        json.loads(text)  # validate
        dst = os.path.join(out, rel[:-5] + '.js')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'w', encoding='utf-8') as o:
            o.write('window.__D[%s]=%s;\n' % (json.dumps(rel), json.dumps(text, ensure_ascii=False)))
        n += 1
print('packed', n, 'data files into', ddir)
