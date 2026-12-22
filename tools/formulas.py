"""Quotations and fulfilments page: every link the analysts recorded as a quotation, a
formula citation ("it is written", "according to the Scriptures") or a fulfilment, shown in one
layout: the citing passage with its full text, the cited verses with their full text
(English verse numbering), then the relation and the analyst's note. Each reference opens the
graph at that passage. Writes BUILD/formulas.html and /mnt/project-files/lists/citation-formulas.md.
Usage: python3 formulas.py BUILD_DIR"""
import sys, html, json, re, collections
B = sys.argv[1].rstrip('/') + '/'
H = lambda x: html.escape(str(x))
IX = json.load(open(B + 'data/index.json'))
NAMES = dict(re.findall(r"'?([0-9A-Za-z]+)'?:\['([^']+)'", open(B + 'read.html', encoding='utf-8').read()))
ORDER = [b for k in IX['corpora'] for b in k['books']]
TYPES = {'quotation': 'Quotation', 'formula': 'Formula citation', 'fulfillment': 'Fulfilment'}
FORM = re.compile(r"according to the scriptures?|\b(?:as )?it (?:is|was|hath been|has been) written|"
                  r"(?:might|may|should|could|must|hath been|has been|have been|was|is|be) fulfill?ed|"
                  r"\bbeen fulfill?ed|\bto fulfill?\b|\bas (?:the scripture|it) (?:saith|says)|\bthe scripture saith", re.I)
E, TX = {}, {}
for k in IX['corpora']:
    for e in json.load(open(B + f"data/{k['key']}.json")):
        E[e['id']] = e
def text(b):
    if b not in TX:
        try: TX[b] = json.load(open(B + f'data/text/{b}.json'))
        except Exception: TX[b] = {}
    return TX[b]
def span(e):
    b, c1, v1 = e['ref'].split('.')[:3]; _, c2, v2 = (e.get('end') or e['ref']).split('.')[:3]
    n = NAMES.get(b, b)
    return f'{n} {c1}:{v1}' + ('' if (c1, v1) == (c2, v2) else f'–{v2}' if c1 == c2 else f'–{c2}:{v2}')
def lab(ref):
    p = ref.replace('-', '.').split('.')
    return f"{NAMES.get(p[0], p[0])} {p[1]}:{p[2]}" if len(p) >= 3 else ref
def formula(e):
    b = e['book']; T = text(b); out = []
    num = lambda r: tuple(int(re.match(r'\d+', z).group()) for z in r.split('.')[1:3])
    (c1, v1), (c2, v2) = num(e['ref']), num(e.get('end') or e['ref'])
    for k, val in T.items():
        try: c, v = map(int, k.split('.')[:2])
        except ValueError: continue
        if (c1, v1) <= (c, v) <= (c2, v2):
            t = (val[1] if len(val) > 1 and val[1] else val[0]) or ''
            m = FORM.search(t)
            if m:
                s = max(0, m.start() - 40)
                out.append(f"{c}:{v} " + ('…' if s else '') + t[s:m.end() + 40].strip() + '…')
    return out
rows = collections.defaultdict(list); cnt = collections.Counter()
for e in E.values():
    for l in e.get('links', []):
        ty = l.get('type')
        if ty not in TYPES: continue
        rows[e['book']].append((e, l)); cnt[ty] += 1
for b in rows:
    rows[b].sort(key=lambda x: [int(z) if z.isdigit() else 0 for z in re.findall(r'\d+', x[0]['ref'].split('.', 1)[1])])
VM = json.load(open(B + 'data/versemap_ot.json'))
def eng(b, c, v):
    m = VM.get(f'{b}.{c}.{v}')
    return m[0].replace('.', ':') if m else f'{c}:{v}'
def verses(b, c1, v1, c2, v2):
    T = text(b); out = []
    for k, val in T.items():
        try: c, v = map(int, k.split('.')[:2])
        except ValueError: continue
        if (c1, v1) <= (c, v) <= (c2, v2):
            out.append((c, v, (val[1] if len(val) > 1 and val[1] else val[0]) or ''))
    return sorted(out)
def num(r): return tuple(int(re.match(r'\d+', z).group()) for z in r.split('.')[1:3])
def vhtml(b, vs, multi):
    return ' '.join(f'<sup>{H(eng(b, c, v) if multi else eng(b, c, v).split(":")[1])}</sup>{H(t)}' for c, v, t in vs) or '<i>Text not held in this edition.</i>'
def cited(l):
    r = l.get('ref') or ''; to = l.get('to') or []
    if r:
        b, rest = r.split('.', 1); a, _, z = rest.partition('-')
        c1, v1 = map(int, re.findall(r'\d+', a)[:2])
        zz = [int(x) for x in re.findall(r'\d+', z)]
        c2, v2 = (zz[0], zz[1]) if len(zz) == 2 else (c1, zz[0]) if zz else (c1, v1)
    elif to:
        e2 = E.get(to[0]); b = to[0].split('.')[0]
        if not e2: return to[0], '', []
        (c1, v1), (c2, v2) = num(e2['ref']), num(e2.get('end') or e2['ref'])
    else:
        return '', '', []
    vs = verses(b, c1, v1, c2, v2)
    a, z = eng(b, c1, v1), eng(b, c2, v2)
    labl = f"{NAMES.get(b, b)} {a}" + ('' if a == z else f"–{z.split(':')[1]}" if a.split(':')[0] == z.split(':')[0] else f'–{z}')
    return (to[0] if to else ''), labl, vs
def elabel(e):
    b = e['book']; (c1, v1), (c2, v2) = num(e['ref']), num(e.get('end') or e['ref'])
    a, z = eng(b, c1, v1), eng(b, c2, v2)
    return f"{NAMES.get(b, b)} {a}" + ('' if a == z else f"–{z.split(':')[1]}" if a.split(':')[0] == z.split(':')[0] else f'–{z}'), verses(b, c1, v1, c2, v2)
total = sum(cnt.values())
NT = set(next(k['books'] for k in IX['corpora'] if k['key'] == 'nt'))
BI = {b: i for i, b in enumerate(ORDER)}
seen = {}
for b in rows:
    if b not in NT: continue
    for e, l in rows[b]: seen[e['id']] = e
recs = sorted(seen.values(), key=lambda e: (BI.get(e['book'], 999), num(e['ref']), e['id']))
h = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Quotations and fulfilments</title>',
     '<style>body{margin:0;font:17px/1.6 "Source Serif 4",Georgia,serif;color:#1d2230;background:#fff}main{max-width:900px;margin:0 auto;padding:16px 20px 60px}h1{font-size:28px;margin:12px 0}p.note{color:#555}'
     'a.rec{display:block;color:inherit;text-decoration:none;border-bottom:1px solid #dcdde0;padding:10px 6px;border-radius:4px}a.rec:hover{background:#f3f4f7}'
     '.rf{font:600 14px "Source Sans 3",system-ui,sans-serif;color:#2b3a67;margin-bottom:2px}.vl{margin:1px 0}.vn{font:600 12px "Source Sans 3",sans-serif;color:#5d626b;display:inline-block;min-width:34px}</style></head><body><main>',
     '<h1>Quotations and fulfilments in the New Testament</h1>',
     f'<p class="note">The {len(recs)} New Testament passages that the analysts recorded as declaring Scripture fulfilled, citing it as written, or quoting it directly, in canonical order. Select a passage to open it in the network graph, where its links and the side-by-side view are shown.</p>']
md = ['# Quotations and fulfilments in the New Testament', '']
for e in recs:
    lab1, vs = elabel(e)
    h.append(f'<a class="rec" href="graph.html#e-{H(e["id"].replace(".", "-"))}"><div class="rf">{H(lab1)}</div>' + ''.join(f'<div class="vl"><span class="vn">{c}:{v}</span>{H(t)}</div>' for c, v, t in vs) + '</a>')
    md += [f'**{lab1}**', ''] + [f'{c}:{v} {t}  ' for c, v, t in vs] + ['']
h.append('</main></body></html>')
open(B + 'formulas.html', 'w').write('\n'.join(h))
open('/mnt/project-files/lists/citation-formulas.md', 'w').write('\n'.join(md))
print(len(recs))
