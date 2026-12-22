import sys,json,re
sys.path.insert(0,'/mnt/project-files/matrix/pass2/prep/tools'); import p2
HEB=re.compile(r'[֐-׿][֐-׿\s־־]*[֐-׿]')
def vtext(book,ref):
    try: return dict(p2.edition(book))[ref]
    except Exception: return None
def ptext(pid):
    e=p2.entry(pid)
    if not e: return None,[]
    b=pid.split('.')[0]
    rs=p2.rng(b,e['ref'].split('.',1)[1],(e.get('end') or e['ref']).split('.',1)[1])
    return e,rs
def chk(phr,rows):
    n=p2.norm(phr)
    return [r for r,t in rows if n in p2.norm(t)]
def short(s,n): s=s or ''; return s if len(s)<=n else s[:n]+'…'
def show(pid,full=False):
    e=p2.entry(pid); b='Deut'
    rows=p2.rng(b,e['ref'].split('.',1)[1],(e.get('end') or e['ref']).split('.',1)[1])
    print(f"=== {pid} {e['ref']}-{e['end']}")
    print(" claim:",e['claim'])
    sp=e['speaker']; print(" spk:",sp.get('type'),sp.get('name'),sp.get('mediator'),'| to:',e['addressee'],'| subj:',e['subject'],'| set:',short(e['setting'],60))
    print(" form:",e['form'].get('label'),'| kind:',{k:v for k,v in e['kind'].items() if v and k!='basis'},'| basis:',short(e['kind'].get('basis'),100),'| famly:',e.get('formFamily'))
    print(" prio:",e['priority'],'| purp:',json.dumps(e['purposes'],ensure_ascii=False)[:400],'| eval:',json.dumps(e['evaluations'],ensure_ascii=False)[:300])
    print(" topics:",e['topics'],'| keyT:',[(k['lemma'],k['gloss']) for k in e['keyTerms']],'| amb:',short(e['ambiguity'] and json.dumps(e['ambiguity'],ensure_ascii=False),200))
    print(" flag:",short(json.dumps(e['flag'],ensure_ascii=False),220),'| div:',short(e['divergence'],160), '| var:',short(json.dumps(e.get('variant'),ensure_ascii=False),120) if e.get('variant') else '')
    print(" meta:",[(m['key'],m['relation'],short(m['note'],100)) for m in e['meta']])
    # term check in passage
    for k in e['keyTerms']:
        if not chk(k['lemma'],rows): print("   ! keyTerm lemma form not literally in text:",k['lemma'])
    for l in e['links'] or []:
        fb=l['ref'].split('.')[0]; fv=l['ref'].split('.',1)[1]
        t=vtext(fb,fv)
        hp=HEB.findall(l.get('note','') or '')
        miss=[h for h in hp if len(h)>3 and fb!='Deut' and t and not chk(h,[(fv,t)]) ]
        print(f"  -> {l['ref']} [{l['type']}] to={l.get('to')} {'DOUBT' if l.get('doubt') else ''} note:{short(l.get('note'),110)}")
        if fb!='Deut' or full: print("     far:",short(t,260))
        if miss: print("     ! note-heb not at far verse:",miss)
    for l in e.get('inbound') or []:
        fb=l['from'].split('.')[0]
        print(f"  <- {l['from']} [{l['type']}] {'DOUBT' if l.get('doubt') else ''} note:{short(l.get('note'),110)}")
        if fb!='Deut':
            fe,frs=ptext(l['from'])
            txt=' '.join(f"{r}:{t}" for r,t in frs)
            print("     far:",short(txt,300))
for a in sys.argv[1:]:
    if a.startswith('ch'):
        c=a[2:]
        for x in p2.entries('Deut'):
            if x['ref'].split('.')[1]==c: show(x['id'])
    else: show(a)
