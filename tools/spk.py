"""Speaker shares of the text, per book and chapter, for the speaker overviews.

Usage: python3 tools/spk.py BUILD [SITE]

Counts the letters and digits of the English text
that each kind of speaker speaks, from the same speech spans
(data/speech/<Book>.json) that colour the text on the pages. Text outside every
span is the narrator's, which the pages leave uncoloured. The overviews
therefore show exactly the colours of the text, in their true proportions.
Writes BUILD/data/spk.json, and SITE/data/spk.js when SITE is given. BUILD may
also be the website folder, site/, itself, whose data files are the packed data/*.js.
"""
import json, os, sys

src = sys.argv[1]


def load(rel):
    p = os.path.join(src, 'data', rel)
    if os.path.exists(p + '.json'):
        return json.load(open(p + '.json', encoding='utf-8'))
    if os.path.exists(p + '.js'):  # window.__D["data/X.json"]="<JSON text>";
        s = open(p + '.js', encoding='utf-8').read()
        return json.loads(json.loads(s[s.index(']=') + 2:].rstrip().rstrip(';')))
    return {}


def letters(s):
    return sum(c.isalnum() for c in s)


out = {}
for corpus in load('index')['corpora']:
    for b in corpus['books']:
        text, speech, book = load('text/' + b), load('speech/' + b), {}
        for k, v in text.items():
            # 1 Enoch, Jubilees and 2 Esdras hold their English text in the first field
            t = (v[1] if len(v) > 1 else '') or v[0] or ''
            d = book.setdefault(k.split('.')[0], {})
            rest = letters(t)
            for a, z, kind, *_ in speech.get(k, []):
                n = letters(t[a:z])
                if n:
                    d[kind] = d.get(kind, 0) + n
                    rest -= n
            if rest > 0:
                d['narrator'] = d.get('narrator', 0) + rest
        out[b] = book
s = json.dumps(out, separators=(',', ':'))
if os.path.exists(os.path.join(src, 'data', 'index.json')):
    open(os.path.join(src, 'data', 'spk.json'), 'w', encoding='utf-8').write(s)
    site = sys.argv[2] if len(sys.argv) > 2 else None
else:
    site = src
if site:
    open(os.path.join(site, 'data', 'spk.js'), 'w', encoding='utf-8').write('window.__D["data/spk.json"]=' + json.dumps(s) + ';\n')
print(len(out), 'books', len(s), 'bytes')
