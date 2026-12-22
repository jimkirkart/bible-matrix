#!/usr/bin/env python3
"""Merge Pass 2 records into a copy of the Pass 1 matrix build (read-only on inputs).

Usage: python3 tools/pass2.py PASS1_BUILD PASS2_WORK OUT_BUILD

Books whose PROGRESS.json step is "done" take their Pass 2 passages; every
other book keeps its Pass 1 passages, marked p1only. Links, inbound links,
the graph, the navigator map and word links are rebuilt or remapped to the
Pass 2 passage ids. Section, chapter and book synopses go to data/p2syn.json.
"""
import json, os, re, shutil, sys, collections
P1, WORK, OUT = sys.argv[1:4]
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(P1, OUT)
D = os.path.join(OUT, 'data')
J = lambda p: json.load(open(p, encoding='utf-8'))
def W(p, o): json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
ix = J(os.path.join(D, 'index.json'))
CORP = {b: c['key'] for c in ix['corpora'] for b in c['books']}
corp = {c['key']: J(os.path.join(D, c['key'] + '.json')) for c in ix['corpora']}
P1E = {e['id']: e for es in corp.values() for e in es}
done = {b for b in os.listdir(WORK) if os.path.isfile(os.path.join(WORK, b, 'PROGRESS.json'))
        and J(os.path.join(WORK, b, 'PROGRESS.json')).get('step') == 'done'}
cv = lambda s: tuple(int(x) for x in re.findall(r'\d+', s)[:2]) if re.match(r'^\d+\.\d+', s) else None

def parse_range(book, r):
    r = re.sub(r'\b' + re.escape(book) + r'\.', '', r.replace('–', '-')).strip()
    a, _, b = r.partition('-')
    s = cv(a.strip())
    if not s: return None
    if not b: return s, s
    b = b.strip()
    t = cv(b) or ((s[0], int(b)) if b.isdigit() else None)
    return (s, t) if t else None

new, oldmap, syn, bad, dropped = {}, collections.defaultdict(list), {}, [], []
for b in sorted(done):
    sy = J(os.path.join(WORK, b, 'synopses.json')) if os.path.exists(os.path.join(WORK, b, 'synopses.json')) else {}
    un = J(os.path.join(WORK, b, 'units.json')) if os.path.exists(os.path.join(WORK, b, 'units.json')) else {}
    pts = {k: p for p in un.get('passages', []) for k in (p.get('id'), p.get('range')) if k}
    syn[b] = {'book': sy.get('book'), 'bookInWhole': sy.get('bookInWhole'), 'chapters': sy.get('chapters', {}),
              'sections': [{'id': s['id'], 'range': s.get('range'), 'parent': s.get('parent'),
                            'synopsis': sy.get('sections', {}).get(s['id']),
                            'intent': {k: v.get('statement') for k, v in (s.get('intent') or {}).items() if isinstance(v, dict)} if isinstance(s.get('intent'), dict) else {}}
                           for s in un.get('sections', [])],
              'structures': [{'kind': s.get('kind'), 'passages': s.get('passages'), 'note': s.get('note'), 'status': s.get('status')}
                             for s in un.get('structures', [])]}
    used = set()
    for line in open(os.path.join(WORK, b, 'entries.jsonl'), encoding='utf-8'):
        if not line.strip(): continue
        x = json.loads(line)
        src = [f for f in x.get('from', []) if f in P1E] or [x['id']] if x['id'] in P1E else [f for f in x.get('from', []) if f in P1E]
        e = json.loads(json.dumps(P1E[src[0]])) if src else {'book': b, 'speaker': {'type': 'narrator'}, 'subject': [], 'topics': [],
                                                              'purposes': [], 'links': [], 'inbound': [], 'evaluations': []}
        for c in x.get('changes', []):
            f, v = c['field'], c.get('value')
            if f in ('ref/end', 'range') and isinstance(v, dict): e.update({k: v[k] for k in ('ref', 'end') if k in v})
            elif f in ('boundary', 'range', 'id'): pass
            else: e[f] = v
        e['id'] = x['id']
        rg = parse_range(b, x.get('range', ''))
        if rg:
            e['ref'] = '%s.%d.%d' % (b, *rg[0]); e['end'] = '%s.%d.%d' % (b, *rg[1])
        else: bad.append((x['id'], x.get('range')))
        L = lambda v: v if isinstance(v, list) else ([v] if v else [])
        have = {t for l in e.get('links') or [] if isinstance(l, dict) for t in L(l.get('to'))}
        for nl in x.get('newLinks') or []:
            if not isinstance(nl, dict): continue
            tos = [t for t in L(nl.get('to')) if isinstance(t, str) and t not in have]
            if tos:
                q = nl.get('quotes') if isinstance(nl.get('quotes'), dict) else {}
                e.setdefault('links', []).append({'ref': re.sub(r'[a-z]$', '', tos[0]), 'type': nl.get('type', ''), 'to': tos,
                    'note': ' / '.join(str(v) for v in (q.get('here'), q.get('there')) if v) or str(nl.get('foundBy', '')),
                    'argument': str(nl.get('argument', ''))})
        wd = {t for w in x.get('withdrawnLinks') or [] for t in (L(w.get('to')) if isinstance(w, dict) else L(w))}
        e['links'] = [l for l in e.get('links') or [] if isinstance(l, dict) and not set(L(l.get('to'))) & wd]
        for l in e['links']: l['to'] = L(l.get('to'))
        meta = {m.get('key'): m for m in e.get('meta') or [] if isinstance(m, dict)}
        for bg in x.get('background') or []:
            if not isinstance(bg, dict) or not bg.get('note'): continue
            if bg.get('key') in meta: meta[bg['key']]['note'] = bg['note']
            else: meta[bg.get('key')] = {'key': bg.get('key'), 'name': str(bg.get('key') or '').replace('_', ' '), 'note': bg['note'], 'relation': 'background'}
        e['meta'] = list(meta.values())
        u = pts.get(x['id']) or pts.get(x.get('range')) or {}
        it = x.get('intent') or {}
        e['p2'] = {'synopsis': sy.get('passages', {}).get(x['id']), 'point': u.get('point'),
                   'change': u.get('change'), 'changeReason': u.get('reason'),
                   'from': x.get('from', []),
                   'intent': {k: (v.get('statement') if isinstance(v, dict) else v) for k, v in it.items()} if isinstance(it, dict) else {'statement': it},
                   'uncertainty': x.get('uncertainty', []), 'observations': [o.get('observation') if isinstance(o, dict) else o for o in x.get('observations') or []],
                   'terms': [{k: t.get(k) for k in ('form', 'gloss', 'sense', 'ref')} for t in x.get('termLog') or [] if isinstance(t, dict)]}
        new[x['id']] = e; used.update(src)
        for s in src: oldmap[s].append(x['id'])
    dropped += [i for i, e in P1E.items() if e['book'] == b and i not in used]
for i in dropped: oldmap[i]  # no target: links to it are removed

def remap(i):
    if i in new: return [i]
    if i in oldmap: return oldmap[i]
    return [i] if i in P1E and P1E[i]['book'] not in done else []
# assemble corpora in Pass 1 order
order = {i: n for n, i in enumerate(P1E)}
key = lambda e: (order.get((e.get('p2') or {}).get('from', [e['id']])[0] if e.get('p2') else e['id'], 0), cv(e['ref'].split('.', 1)[1]) or (0, 0))
allE = []
for k, es in corp.items():
    out = [e for e in es if e['book'] not in done]
    for e in out: e['p1only'] = True
    out += [e for e in new.values() if CORP.get(e['book']) == k]
    bk = {b: n for n, b in enumerate(next(c['books'] for c in ix['corpora'] if c['key'] == k))}
    out.sort(key=lambda e: (bk.get(e['book'], 99), cv(e['ref'].split('.', 1)[1]) or (0, 0), key(e)))
    corp[k] = out; allE += out
BY = {e['id']: e for e in allE}
for e in allE:
    for l in e.get('links') or []:
        l['to'] = list(dict.fromkeys(t2 for t in (l.get('to') or []) for t2 in remap(t) if t2 != e['id']))
    e['inbound'] = []
for e in allE:
    for l in e.get('links') or []:
        for t in l['to']:
            if t in BY: BY[t]['inbound'].append({'from': e['id'], 'type': l.get('type'), 'note': l.get('note', ''), 'argument': l.get('argument', ''), 'parallel': l.get('parallel', False)})
# A link recorded on an Old Testament or Apocrypha passage that points to a New
# Testament passage is the later text's use of the earlier one: show it on the
# New Testament side, pointing back, so that the graph's direction is right.
moved = 0
for e in allE:
    if CORP[e['book']] == 'nt': continue
    keep = []
    for l in e.get('links') or []:
        nt = [t for t in l['to'] if t in BY and CORP[BY[t]['book']] == 'nt']
        for t in nt:
            tgt = BY[t]
            if not any(e['id'] in (x.get('to') or []) for x in tgt.get('links') or []):
                tgt.setdefault('links', []).append({'ref': e['ref'], 'type': l.get('type'), 'to': [e['id']], 'note': l.get('note', ''), 'argument': l.get('argument', ''), 'movedFrom': e['id']})
            moved += 1
        l['to'] = [t for t in l['to'] if t not in nt]
        if l['to'] or not nt: keep.append(l)
    e['links'] = keep
for e in allE: e['inbound'] = []
for e in allE:
    for l in e.get('links') or []:
        for t in l['to']:
            if t in BY: BY[t]['inbound'].append({'from': e['id'], 'type': l.get('type'), 'note': l.get('note', ''), 'argument': l.get('argument', ''), 'parallel': l.get('parallel', False)})
print('earlier-to-later links shown from the later side:', moved)
for k, es in corp.items(): W(os.path.join(D, k + '.json'), es)
# graph
W(os.path.join(D, 'graph.json'), {'nodes': [[e['id'], e['book'], cv(e['ref'].split('.', 1)[1])[0] if cv(e['ref'].split('.', 1)[1]) else 0, CORP[e['book']],
        e['ref'].split('.', 1)[1].replace('.', ':'), e.get('claim', '')] for e in allE],
    'edges': [[e['id'], t, l.get('type')] for e in allE for l in e.get('links') or [] for t in l['to'] if t in BY]})
# navigator map for revised books
nav = J(os.path.join(D, 'navmap.json'))
for b in done:
    es = [(cv(e['ref'].split('.', 1)[1]), cv(e['end'].split('.', 1)[1]) if e.get('end') else None, e['id']) for e in allE if e['book'] == b]
    for c, vs in nav.get(b, {}).items():
        for row in vs:
            p = (int(c), row[0]); hit = [i for s, t, i in es if s and s <= p <= (t or s)]
            row[1] = hit[-1] if hit else row[1] if row[1] in BY else None
        nav[b][c] = [r for r in vs if r[1]]
W(os.path.join(D, 'navmap.json'), nav)
# remap ids in word files
def walk(o):
    if isinstance(o, dict): return {(remap(k)[0] if k in P1E and remap(k) else k): walk(v) for k, v in o.items()}
    if isinstance(o, list):
        r = []
        for v in o:
            r += (remap(v) or []) if isinstance(v, str) and v in P1E else [walk(v)]
        return list(dict.fromkeys(r)) if all(isinstance(v, str) for v in r) else r
    return o
for f in ('wordlinks.json', 'wordlinks2.json', 'words.json', 'words2.json'):
    W(os.path.join(D, f), walk(J(os.path.join(D, f))))
ix['counts'].update(entries=len(allE), links=sum(len(e.get('links') or []) for e in allE))
tc = collections.Counter(t for e in allE for t in e.get('topics') or [])
ix['topics'] = tc.most_common(); ix['counts']['topics'] = len(tc)
ix['pass2'] = {'books': sorted(done)}
W(os.path.join(D, 'index.json'), ix)
W(os.path.join(D, 'p2syn.json'), syn)
print('revised books', len(done), 'pass2 passages', len(new), 'total', len(allE), 'unparsed ranges', bad[:10], len(bad), 'dropped', len(dropped), dropped[:10])
