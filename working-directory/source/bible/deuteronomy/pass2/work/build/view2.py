import sys,json,re,functools,os
sys.path.insert(0,'/mnt/project-files/matrix/pass2/prep/tools'); import p2
W='/mnt/project-files/matrix/pass2/prep/words/'
@functools.lru_cache(None)
def words(book):
    d={}
    if not os.path.exists(W+book+'.tsv'): return d
    for l in open(W+book+'.tsv'):
        p=l.rstrip('\n').split('\t')
        if len(p)<5: continue
        lid=p[3].split('/')[-1].strip()
        d.setdefault(p[0],set()).add(lid)
    return d
def short(s,n): s=s or ''; return s if len(s)<=n else s[:n]+'…'
GR=re.compile(r'[Ͱ-Ͽἀ-῿]+')
STOP={'3068','430','853','834 a','834','3605','5921a','413','3588a','3808','1961','559','3478','5971a','4480a','8033','2088','589','859a','1931','3117','3027'}
def bestverse(fb,rows,here_ids,note):
    if not rows: return None,None
    if len(rows)==1: return rows[0]
    wd=words(fb)
    sc=[]
    gw=[g for g in GR.findall(note or '') if len(g)>3]
    for r,t in rows:
        s=len((wd.get(r,set())&here_ids)-STOP)
        s+=sum(2 for g in gw if p2.norm(g) in p2.norm(t))
        sc.append((s,r,t))
    sc.sort(key=lambda x:-x[0]); return sc[0][1],sc[0][2]
def show(pid):
    e=p2.entry(pid)
    a=e['ref'].split('.',1)[1]; b=(e.get('end') or e['ref']).split('.',1)[1]
    rows=p2.rng('Deut',a,b); wd=words('Deut'); here=set().union(*[wd.get(r,set()) for r,_ in rows])
    print(f"=== {pid} {a}-{b}")
    print(" C:",short(e['claim'],260))
    sp=e['speaker']; print(" S:",sp.get('type'),sp.get('name'),sp.get('mediator'),'| to:',e['addressee'],'| subj:',e['subject'])
    print(" F:",e['form'].get('label'),'|',{k:v for k,v in e['kind'].items() if v and k not in('basis',)},'| fam:',e.get('formFamily'))
    if e['priority']: print(" PRIO:",json.dumps(e['priority'],ensure_ascii=False))
    for p in e['purposes']: print(" PURP:",p.get('heb'),'|',p.get('class'),'|',p.get('who'))
    for v in e['evaluations']: print(" EVAL:",short(v.get('note'),140))
    print(" T:",e['topics'],'| K:',[(k['lemma'],k['gloss']) for k in e['keyTerms']])
    if e['ambiguity']: print(" AMB:",short(json.dumps(e['ambiguity'],ensure_ascii=False),200))
    if e['flag']: print(" FLAG:",short(e['flag'].get('reason'),220))
    if e['divergence']: print(" DIV:",short(e['divergence'],200))
    if e.get('variant'): print(" VAR:",short(json.dumps(e['variant'],ensure_ascii=False),160))
    if e['meta']: print(" META:",[(m['key'],m['relation']) for m in e['meta']])
    for l in e['links'] or []:
        fb=l['ref'].split('.')[0]; fv=l['ref'].split('.',1)[1]
        t=dict(p2.edition(fb)).get(fv)
        print(f"  -> {l['ref']} [{l['type']}]{' DOUBT' if l.get('doubt') else ''} {short(l.get('note'),120)}")
        if fb!='Deut': print("     @",short(t,230))
    for l in e.get('inbound') or []:
        fb=l['from'].split('.')[0]
        print(f"  <- {l['from']} [{l['type']}]{' DOUBT' if l.get('doubt') else ''} {short(l.get('note'),120)}")
        if fb!='Deut':
            fe=p2.entry(l['from'])
            if not fe: print("     (far entry missing)"); continue
            frs=p2.rng(fb,fe['ref'].split('.',1)[1],(fe.get('end') or fe['ref']).split('.',1)[1])
            r,t=bestverse(fb,frs,here,(l.get('note') or '')+' '+(l.get('argument') or ''))
            print(f"     @{fb}.{r}",short(t,230))
for a in sys.argv[1:]:
    if a.startswith('ch'):
        for x in p2.entries('Deut'):
            if x['ref'].split('.')[1]==a[2:]: show(x['id'])
    else: show(a)
