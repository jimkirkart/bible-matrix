#!/usr/bin/env python3
"""Build the word data for read.html into a matrix build.

Usage: python3 tools/reader_data.py BUILD WORDS_DIR PASS2_WORK

WORDS_DIR holds one TSV per book (verse, word number, surface form, lemma,
morphology) from the Pass 2 frozen editions (OSHB, MorphGNT, Swete).
Writes data/w/<Book>.json (words per verse), data/lex_<he|nt|dc>.json (every
occurrence of each lemma) and data/terms.json (Pass 2 term-log senses and roots).
"""
import json, os, re, sys, unicodedata, collections
B, WD, WORK = sys.argv[1:4]
D = os.path.join(B, 'data')
ix = json.load(open(os.path.join(D, 'index.json')))
CORP = {b: c['key'] for c in ix['corpora'] for b in c['books']}
ORDER = [b for c in ix['corpora'] for b in c['books']]
lang = lambda b: 'nt' if CORP[b] == 'nt' else 'dc' if CORP[b] == 'dc' else 'he'
def strip(s): return ''.join(ch for ch in unicodedata.normalize('NFD', s) if not unicodedata.combining(ch)).lower()
def key(b, form, lem):
    if lang(b) == 'he': return lem.split('/')[-1].strip() if lem and lem != '?' else '~' + form
    if lem and lem != '?': return lem
    return '~' + strip(re.sub(r'[^\w]', '', form))
def W(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
lex = {'he': collections.defaultdict(list), 'nt': collections.defaultdict(list), 'dc': collections.defaultdict(list)}
for b in ORDER:
    f = os.path.join(WD, b + '.tsv')
    if not os.path.exists(f): continue
    out = collections.OrderedDict(); bi = ORDER.index(b)
    for line in open(f, encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 4: continue
        k = key(b, p[2], p[3]); m = p[4] if len(p) > 4 and p[4] != 'auto' else ''
        out.setdefault(p[0], []).append([p[2], k, m])
        lex[lang(b)][k] += [bi, p[0], len(out[p[0]]) - 1]
    W(os.path.join(D, 'w', b + '.json'), out)
for l, d in lex.items(): W(os.path.join(D, 'lex_%s.json' % l), {'books': ORDER, 'lex': d})
terms, roots = collections.defaultdict(list), collections.defaultdict(set)
for b in sorted(os.listdir(WORK)):
    f = os.path.join(WORK, b, 'entries.jsonl')
    if b not in CORP or not os.path.exists(f): continue
    if json.load(open(os.path.join(WORK, b, 'PROGRESS.json'))).get('step') != 'done': continue
    for line in open(f, encoding='utf-8'):
        if not line.strip(): continue
        x = json.loads(line)
        for t in x.get('termLog') or []:
            if not isinstance(t, dict) or not t.get('lemma'): continue
            ks = [s.strip() for s in str(t['lemma']).split('+')] if lang(b) == 'he' else [str(t['lemma']).strip()]
            for k in ks:
                k = k.split('/')[-1].strip()
                terms[k].append({'p': x['id'], 'ref': t.get('ref'), 'form': t.get('form'), 'gloss': t.get('gloss'), 'sense': t.get('sense'), 'basis': t.get('basis'), 'certainty': t.get('certainty')})
                if t.get('root'): roots[t['root'].strip()].add(k)
W(os.path.join(D, 'terms.json'), {'senses': terms, 'roots': {r: sorted(v) for r, v in roots.items()},
                                  'rootOf': {k: r for r, v in roots.items() for k in v}})
print('words built; lemmas', {l: len(d) for l, d in lex.items()}, 'term keys', len(terms), 'roots', len(roots))
