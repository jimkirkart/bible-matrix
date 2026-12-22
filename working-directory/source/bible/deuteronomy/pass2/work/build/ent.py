import json, re, sys, unicodedata
sys.path.insert(0, '/mnt/project-files/matrix/pass2/prep/tools'); import p2
D = '/mnt/project-files/matrix/pass2/work/Deut/'
OUT = D + 'entries.jsonl'
DATE = '2026-12-15'
P1 = {e['id']: e for e in p2.entries('Deut')}
REV = {}
for l in open(D + 'review.jsonl'):
    r = json.loads(l); REV[r['id']] = r
UNITS = {p['id']: p for p in json.load(open(D + 'units.json'))['passages']}
ORDER = [p['id'] for p in json.load(open(D + 'units.json'))['passages']]

def cons(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace('־', '').replace('׃', '').replace('/', '').replace(' ', '')
    s = re.sub(r'[֑-ׇ]', '', s)
    return s.translate(str.maketrans('ךםןףץ', 'כמנפצ'))

WORDS = {}
for line in open('/mnt/project-files/matrix/pass2/prep/words/Deut.tsv'):
    p = line.rstrip('\n').split('\t')
    if len(p) < 5: continue
    WORDS.setdefault(p[0], []).append((p[1], p[2], p[3], p[4]))

STRONG = {}; SSRC = {}
_cur = None
for line in open('/mnt/project-files/matrix/glossary/src/HebrewStrong.xml'):
    m = re.search(r'<entry id="H(\d+[a-z]?)"', line)
    if m: _cur = m.group(1); continue
    if _cur and _cur not in STRONG:
        m = re.search(r'<w [^>]*>([^<]+)</w>', line)
        if m: STRONG[_cur] = m.group(1); continue
    if _cur and _cur not in SSRC and '<source>' in line:
        SSRC[_cur] = line

def lid(raw):
    x = raw.split('/')[-1].replace(' ', '')
    return x

def root_of(i):
    base = re.sub(r'[a-z]$', '', i)
    src = SSRC.get(base, '')
    if 'primitive root' in src: return cons(STRONG.get(base, ''))
    m = re.search(r'from <w src="H(\d+)"', src)
    if m:
        s2 = SSRC.get(m.group(1), '')
        if 'primitive root' in s2: return cons(STRONG.get(m.group(1), ''))
        return cons(STRONG.get(m.group(1), ''))
    return cons(STRONG.get(base, ''))

def vrange(rng):
    a, b = rng.split('-')
    ca, va = map(int, a.split('.')); cb, vb = map(int, b.split('.'))
    out = []
    for k in sorted(WORDS, key=lambda s: tuple(map(int, s.split('.')))):
        c, v = map(int, k.split('.'))
        if (c, v) >= (ca, va) and (c, v) <= (cb, vb): out.append(k)
    return out

ERR = []
def T(verse, form, gloss, why, sense, basis, cert='high', root=None):
    ws = WORDS.get(verse, [])
    parts = form.split(' ')
    target = [cons(x) for x in parts]
    hit = None
    for i in range(len(ws) - len(parts) + 1):
        if all(cons(ws[i + j][1]) == target[j] for j in range(len(parts))): hit = ws[i:i + len(parts)]; break
    if hit is None:
        for i in range(len(ws) - len(parts) + 1):
            if all(target[j] in cons(ws[i + j][1]) for j in range(len(parts))): hit = ws[i:i + len(parts)]; break
    if hit is None:
        ERR.append(('term not at verse', verse, form)); return None
    ids = [lid(w[2]) for w in hit]
    phrase = len(parts) > 1
    r = root if root is not None else ('+'.join(root_of(i) for i in ids) if phrase else root_of(ids[0]))
    return {"form": ' '.join(w[1] for w in hit), "lemma": '+'.join(ids), "root": r, "grammar": '; '.join(w[3] for w in hit),
            "gloss": gloss, "why": why, "sense": sense, "basis": basis, "certainty": cert, "phrase": phrase,
            "ref": "Deut." + verse}

def kt_check(pid):
    """Locate each Pass 1 keyTerm lemma among the words of the Pass 1 passage; report misses."""
    e = P1[pid]; rng = e['ref'].split('.', 1)[1] + '-' + e['end'].split('.', 1)[1]
    have = {}
    for v in vrange(rng):
        for w in WORDS[v]:
            i = lid(w[2]); have.setdefault(cons(STRONG.get(re.sub(r'[a-z]$', '', i), '')), []).append((v, w[1], i))
    out = []
    for k in e.get('keyTerms') or []:
        c = cons(k['lemma'])
        out.append((k['lemma'], k['gloss'], have.get(c, [])[:2]))
    return out

FIELDS = ['claim', 'speaker', 'addressee', 'subject', 'form', 'formFamily', 'kind', 'setting', 'priority', 'purposes',
          'evaluations', 'topics', 'keyTerms', 'links', 'inbound', 'divergence', 'variant', 'flag', 'ambiguity', 'meta', 'metaCandidate']
FMAP = {'kind': ['kind'], 'content': ['kind'], 'form': ['form', 'kind'], 'formFamily': ['formFamily'], 'flag': ['flag'],
        'uncertainty': ['flag'], 'tension': ['flag'], 'divergence': ['divergence'], 'purposes': ['purposes'], 'purpose': ['purposes'],
        'keyTerms': ['keyTerms'], 'meta': ['meta'], 'speaker': ['speaker'], 'evaluations': ['evaluations'], 'evaluation': ['evaluations'],
        'priority': ['priority'], 'topics': ['topics'], 'addressee': ['addressee'], 'audience': ['addressee'], 'subject': ['subject'],
        'ambiguity': ['ambiguity'], 'structure': ['links']}

def outcome_of(note):
    n = note.lower()
    if re.search(r'false ranking|remove|withdraw', n): return 'withdrawn' if 'priority' in n or 'ranking' in n else 'corrected'
    if '→' in note or 'correct' in n or 'wrong' in n or 'fault' in n: return 'corrected'
    if re.search(r'\badd\b|lacks|missing|supplement|gave no|none given|no content', n): return 'supplemented'
    if 'confirm' in n or 'kept' in n or 'stands' in n: return 'confirmed'
    return 'corrected'

TYPEMAP = [('parallel account', 'parallel account'), ('structural', 'structural'), ('quotation', 'quotation'),
           ('back-reference', 'back-reference'), ('callback', 'callback'), ('repetition', 'repetition'), ('allusion', 'allusion')]
def type_from(text):
    m = re.search(r"[Tt]ype[^→]{0,40}→\s*([a-z\- ()]+)", text) or re.search(r"'[a-z_]+'\s*→\s*([a-z\- ()]+)", text)
    if m:
        t = m.group(1)
        for k, v in TYPEMAP:
            if t.strip().startswith(k): return v
    for k, v in TYPEMAP:
        if text.strip().lower().startswith(k) or text.lower().startswith('missed') and k in text.lower()[:60]: return v
    return None

DONE = set()
if __import__('os').path.exists(OUT):
    for l in open(OUT):
        DONE.add(json.loads(l)['id'])

def E(pid, kind=None, speaker=None, addressee=None, topics=None, keyTerms=None, priority='same', purposes=None,
      evaluations=None, claim=None, subject=None, formFamily=None, ch=(), rec=None, terms=(), intent=None, unc=(),
      flagres=None, obs=(), bg=(), onr=(), nltype=None, extraNew=(), extraWd=(), linkfix=None, ruleSetAside=()):
    u = UNITS[pid]
    frm = u['pass1']
    base = P1[frm[0]]
    rec = dict(rec or {}); nltype = nltype or {}
    changes = []
    def addch(field, value, reason):
        changes.append({"field": field, "value": value, "reason": reason})
    if kind:
        f, c, also, reason = kind
        nk = dict(base['kind']); nk.update({"form": f, "content": c or "", "also": also or ""})
        if nk != base['kind'] or len(frm) > 1: addch('kind', nk, reason)
        else: rec.setdefault('kind', ('confirmed', reason))
        if nk['form'] == base['kind']['form'] and nk['content'] == base['kind']['content'] and len(frm) == 1 and nk != base['kind']: rec.setdefault('kind', ('supplemented', reason))
    if speaker:
        val, reason = speaker; addch('speaker', val, reason)
    if addressee:
        addch('addressee', addressee[0], addressee[1])
    if topics:
        addch('topics', topics[0], topics[1])
    if keyTerms:
        addch('keyTerms', [{"lemma": a, "gloss": b} for a, b in keyTerms[0]], keyTerms[1])
    if priority != 'same':
        addch('priority', priority[0], priority[1])
    if purposes:
        addch('purposes', purposes[0], purposes[1])
    if evaluations:
        addch('evaluations', evaluations[0], evaluations[1])
    if claim:
        addch('claim', claim[0], claim[1])
    if subject:
        addch('subject', subject[0], subject[1])
    if formFamily:
        addch('formFamily', formFamily[0], formFamily[1])
    for c in ch: addch(*c)
    # reconciliation
    recon = {}
    diffs = []
    for i in frm:
        for d in REV[i]['differences']: diffs.append((i, d))
    for f in FIELDS:
        if f == 'variant' and not any(P1[i].get('variant') for i in frm): continue
        notes = [d['note'] for i, d in diffs if f in FMAP.get(d['field'], [])]
        if f in [c['field'] for c in changes]:
            cc = [c for c in changes if c['field'] == f][0]
            oc = 'supplemented' if not any(P1[i].get(f) for i in frm) else 'corrected'
            if f == 'priority' and cc['value'] is None: oc = 'withdrawn'
            recon[f] = {"outcome": oc, "reason": cc['reason']}
        elif notes:
            recon[f] = {"outcome": outcome_of(notes[0]), "reason": ' | '.join(notes)}
        else:
            recon[f] = {"outcome": "confirmed", "reason": "Read against the text in the review; no difference found."}
    # links / inbound from relations
    ver = []; newL = []; wd = []; linkchanges = []
    counts = {'agrees': 0, 'disagrees': 0, 'missed': 0, 'asserted wrongly': 0}
    for i in frm:
        for x in REV[i]['relations']:
            counts[x['matrix']] += 1
            txt = x['judgement'] + ' ' + (x.get('note') or '')
            if x['matrix'] == 'missed':
                st = 'observation' if re.search(r'observation', txt, re.I) and not re.search(r'\(finding', txt, re.I) else 'finding'
                t = nltype.get(x['other']) or type_from(x['judgement']) or ('repetition' if x['other'].startswith('Deut.') else 'allusion')
                newL.append({"to": x['other'], "type": t, "foundBy": nltype.get(x['other'] + ':by', 'reading'),
                             "quotes": x['quotes'], "refs": x.get('refs'), "argument": x['judgement'], "status": st})
                continue
            res = {'agrees': 'pass', 'disagrees': 'corrected', 'asserted wrongly': 'withdrawn'}[x['matrix']]
            if x['matrix'] == 'disagrees' and 'ithdraw' in x['judgement']:
                res = 'withdrawn'; counts['disagrees'] -= 1; counts['asserted wrongly'] += 1
                wd.append({"to": x['other'], "reason": x['judgement']})
            if x['matrix'] == 'agrees' and re.search(r'[Rr]ef fault|[Mm]erge|ref [0-9]|Ref [0-9]|ref widened|Ref widened|→', txt): res = 'corrected'
            ver.append({"item": "link " + x['other'], "date": DATE,
                        "method": "both ends opened in the frozen edition (p2 text; Swete for Greek); quotations checked with the quote tool",
                        "result": res, "note": x['judgement'] + ((' ' + x['note']) if x.get('note') else '')})
            if x['matrix'] == 'asserted wrongly':
                wd.append({"to": x['other'], "reason": x['judgement']})
            elif res == 'corrected' and x['direction'] == 'cites':
                linkchanges.append({"ref": (x.get('refs') or {}).get('there'), "to": x['other'],
                                    "type": type_from(txt) or 'unchanged', "note": x.get('note') or ''})
    for n in extraNew:
        from rv import ck
        for side in ('here','there'):
            if not ck(n['refs'][side], n['quotes'][side]): ERR.append(('newLink quote fails', pid, n['to'], side))
        newL.append(n)
    for w in extraWd: wd.append(w)
    if linkchanges:
        addch('links', linkchanges, "Links whose type, reference or target changed after both ends were read (full reasons under verification).")
        recon['links'] = {"outcome": "corrected", "reason": "%d agree, %d corrected, %d withdrawn, %d added (see verification, newLinks, withdrawnLinks)." % (counts['agrees'], counts['disagrees'], counts['asserted wrongly'], counts['missed'] + len(extraNew))}
    else:
        oc = 'corrected' if counts['asserted wrongly'] or extraWd else ('supplemented' if counts['missed'] or extraNew else 'confirmed')
        recon['links'] = {"outcome": oc, "reason": "%d agree, %d corrected, %d withdrawn, %d added (see verification, newLinks, withdrawnLinks)." % (counts['agrees'], counts['disagrees'], counts['asserted wrongly'] + len(extraWd), counts['missed'] + len(extraNew))}
    recon['inbound'] = {"outcome": recon['links']['outcome'], "reason": "Inbound links judged with the outgoing ones; judgements recorded under verification; corrections addressed to the other book in outbound-notes."}
    for k, v in rec.items(): recon[k] = {"outcome": v[0], "reason": v[1]}
    for t in terms:
        if t: ver.append({"item": "term " + t['lemma'], "date": DATE, "method": "word index at the exact position (p2 words); Strong's dictionary form",
                          "result": "pass", "note": t['form'] + ' at ' + t['ref']})
    # uncertainty
    U = []
    for i in frm:
        fl = P1[i].get('flag'); am = P1[i].get('ambiguity')
        for lab, val in (('Pass 1 flag', fl), ('Pass 1 ambiguity', am)):
            if val:
                txt = val.get('reason') if isinstance(val, dict) else str(val)
                inv, oc = (flagres or {}).get(i, ("Read in context in the review; the text does not settle it.", "open"))
                U.append({"doubt": lab + ' (' + i + '): ' + txt, "investigated": inv, "outcome": oc})
    for d in unc: U.append({"doubt": d[0], "investigated": d[1], "outcome": d[2]})
    ons = []
    for i in frm: ons += REV[i]['openNotes']
    if len(onr) != len(ons): ERR.append(('open notes unresolved', pid, len(ons), len(onr)))
    rec_ = {"id": pid, "range": u['range'], "from": frm, "point": u['point'], "boundaryWording": u['boundaryWording'],
            "change": u['change'], "changeReason": u.get('reason', ''),
            "reconciliation": recon, "changes": changes,
            "openNotesResolved": [{"n": a, "outcome": b, "reason": c} for a, b, c in onr],
            "verification": ver, "newLinks": newL, "withdrawnLinks": wd, "termLog": [t for t in terms if t],
            "intent": {"withinPassage": dict(zip(("statement", "basis", "evidence"), intent[0:3])),
                       "towardFirstAudience": dict(zip(("statement", "basis", "evidence"), intent[3:6])),
                       "withinWhole": dict(zip(("statement", "basis", "evidence"), intent[6:8] + [(intent[8] + ' ' if intent[8] else '') + 'Relations held: ' + (', '.join(sorted(set([v['item'][5:] for v in ver if v['item'].startswith('link ') and v['result'] != 'withdrawn'] + [n['to'] for n in newL]))) or 'none') + '.']))},
            "background": [{"key": a, "note": b, "reason": c} for a, b, c in bg],
            "uncertainty": U, "ruleSetAside": [dict(zip(("rule", "why", "instead"), r)) for r in ruleSetAside],
            "observations": list(obs)}
    # sanity: review said a field differs but no change given
    for f in ('kind', 'speaker', 'priority', 'purposes', 'evaluations', 'keyTerms', 'topics'):
        if recon.get(f, {}).get('outcome') in ('corrected', 'supplemented', 'withdrawn') and f not in [c['field'] for c in changes] and f not in rec:
            ERR.append(('review differs but no change', pid, f))
    return rec_

def write(J):
    if ERR:
        print('ERRORS:'); [print(e) for e in ERR]; return False
    n = 0
    with open(OUT, 'a') as f:
        for r in J:
            if r['id'] in DONE: print('skip existing', r['id']); continue
            f.write(json.dumps(r, ensure_ascii=False) + '\n'); n += 1
    print('wrote', n); return True

def show(ch):
    """Print, for chapter ch, each final passage with its Pass 1 fields and review differences, for writing the entries."""
    for pid in ORDER:
        if pid.split('.')[1] != str(ch): continue
        u = UNITS[pid]
        print('=====', pid, u['range'], u['change'], u['pass1'])
        for i in u['pass1']:
            e = P1[i]
            print(' P1', i, '| spk', json.dumps(e['speaker'], ensure_ascii=False), '| to', e['addressee'])
            print('   kind', json.dumps(e['kind'], ensure_ascii=False)[:160], '| fam', e['formFamily'])
            print('   topics', e['topics'], '| prio', json.dumps(e['priority'], ensure_ascii=False)[:150])
            print('   purp', json.dumps(e['purposes'], ensure_ascii=False)[:200])
            print('   eval', json.dumps(e['evaluations'], ensure_ascii=False)[:200])
            print('   meta', json.dumps(e['meta'], ensure_ascii=False)[:200])
            for k in kt_check(i): print('   KT', k[0], k[1], 'FOUND' if k[2] else 'NOT FOUND', k[2][:1])
            for d in REV[i]['differences']: print('   D', d['field'], ':', d['note'][:260])
            for o in REV[i]['openNotes']: print('   OPEN', o['n'], o['note'][:200])
            print('   rel', ' '.join('%s:%s' % (x['other'], x['matrix'][:3]) for x in REV[i]['relations']))

def brief(ch):
    for pid in ORDER:
        if pid.split('.')[1] != str(ch): continue
        u = UNITS[pid]
        print('==', pid, u['range'], u['change'] if u['change'] != 'unchanged' else '', u['pass1'] if len(u['pass1']) > 1 else '')
        for i in u['pass1']:
            e = P1[i]; k = e['kind']
            print('  ', i[5:], e['speaker']['type'], (e['speaker'].get('name') or '')[:25], '|', k['form'], k['content'], k['also'], '|', ','.join(e['topics']), '| P' if e['priority'] else '', '| pu%d ev%d' % (len(e['purposes']), len(e['evaluations'])))
            nf = [x[0] for x in kt_check(i) if not x[2]]
            if nf: print('   KT?', ' '.join(nf))
            for d in REV[i]['differences']:
                if d['field'] in ('kind', 'form', 'speaker', 'priority', 'purposes', 'purpose', 'evaluations', 'evaluation', 'keyTerms', 'topics', 'content', 'addressee'):
                    print('   D', d['field'], d['note'][:110])
            for o in REV[i]['openNotes']: print('   O', o['n'], o['note'][:90])

def NL(to, typ, by, here_ref, here_q, there_ref, there_q, arg, st='finding'):
    return {"to": to, "type": typ, "foundBy": by, "quotes": {"here": here_q, "there": there_q}, "refs": {"here": here_ref, "there": there_ref}, "argument": arg, "status": st}

def _app(path, obj, keyf):
    seen = set()
    if __import__('os').path.exists(path):
        for l in open(path): seen.add(keyf(json.loads(l)))
    if keyf(obj) in seen: return
    with open(path, 'a') as f: f.write(json.dumps(obj, ensure_ascii=False) + '\n')

def OUTB(to, frm, note):
    _app(D + 'outbound-notes.jsonl', {"to": to, "from": frm, "note": note, "date": DATE}, lambda o: (o['to'], o['from'], o['note'][:60]))

def REJ(frm, to, source, reason):
    _app(D + 'rejected.jsonl', {"from": frm, "to": to, "source": source, "reason": reason}, lambda o: (o['from'], o['to']))

def SRC(source, link, tier, where, why):
    _app(D + 'sources.jsonl', {"source": source, "link": link, "tier": tier, "where": where, "why": why}, lambda o: (o.get('source'), o.get('where')))

def wdover(r, other, reason):
    """Withdraw a link the review had passed, after later evidence (e.g. inbox)."""
    hit = False
    for v in r['verification']:
        if v['item'] == 'link ' + other:
            v['result'] = 'withdrawn'; v['note'] += ' | Later: ' + reason; hit = True
    if not hit: ERR.append(('wdover no link', r['id'], other))
    r['withdrawnLinks'].append({"to": other, "reason": reason})
    rs = r['reconciliation']['links']['reason']
    m = re.match(r'(\d+) agree, (\d+) corrected, (\d+) withdrawn', rs)
    if m:
        a, b, c = map(int, m.groups())
        r['reconciliation']['links']['reason'] = re.sub(r'^\d+ agree, \d+ corrected, \d+ withdrawn', '%d agree, %d corrected, %d withdrawn' % (a - 1, b, c + 1), rs)
    r['reconciliation']['links']['outcome'] = 'corrected'
    ev = r['intent']['withinWhole']['evidence']
    r['intent']['withinWhole']['evidence'] = ev.replace(other + ', ', '').replace(', ' + other + '.', '.')
    return r
