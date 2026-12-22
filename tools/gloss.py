#!/usr/bin/env python3
"""Build data/gloss.json from Strong's dictionaries (Open Scriptures JSON, CC BY-SA).
Usage: python3 tools/gloss.py BUILD STRONGS_DIR
Hebrew entries are keyed by Strong's number (as the OSHB lemma), Greek by the
lemma with accents removed. Each entry: [dictionary form, short gloss, words used for matching]."""
import json, os, re, sys, unicodedata
B, S = sys.argv[1:3]
def load(f):
    t = open(os.path.join(S, f), encoding='utf-8').read()
    return json.loads(t[t.index('{', t.index('var ')):t.rindex('}') + 1])
plain = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
def short(d):
    s = re.sub(r'\([^)]*\)|\[[^]]*\]', '', d.get('strongs_def') or d.get('kjv_def') or '')
    s = re.split(r'[;:]', s)[0].strip(' ,.-')
    return s if len(s) <= 40 else s[:38].rsplit(' ', 1)[0] + '…'
def words(d):
    t = (d.get('kjv_def') or '') + ' ' + (d.get('strongs_def') or '')
    return ' '.join(sorted({w for w in re.findall(r'[a-z]+', t.lower()) if len(w) > 1}))
out = {'he': {}, 'gr': {}}
H, G = load('strongs-hebrew-dictionary.js'), load('strongs-greek-dictionary.js')
def parent(d):
    m = re.search(r'\b([HG]\d+)', d.get('derivation') or '')
    return m.group(1) if m else None
def top(k, D, seen=()):
    d = D.get(k)
    p = parent(d) if d else None
    return k if not p or p in seen or p not in D or len(seen) > 8 else top(p, D, seen + (k,))
ALL = {**H, **G}
gkey = {k: plain(d.get('lemma', '')) for k, d in G.items()}
for k, d in H.items():
    out['he'][k[1:]] = [d.get('lemma', ''), short(d), words(d), d.get('xlit', ''), d.get('pron', ''), d.get('strongs_def', ''), d.get('kjv_def', ''), d.get('derivation', ''), top(k, ALL), k]
for k, d in G.items():
    out['gr'].setdefault(gkey[k], [d.get('lemma', ''), short(d), words(d), d.get('translit', ''), d.get('pron', '') or d.get('translit', ''), d.get('strongs_def', ''), d.get('kjv_def', ''), d.get('derivation', ''), top(k, ALL), k])
fam = {}
for l in ('he', 'gr'):
    for key, v in out[l].items(): fam.setdefault(v[8], []).append([l, key])
out['fam'] = {r: m for r, m in fam.items() if len(m) > 1}
json.dump(out, open(os.path.join(B, 'data', 'gloss.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out['he']), len(out['gr']))
