"""Build item files for the progress board from the current matrix data and audit files.
Usage: python3 build_items.py <outdir>   (writes items/<id>.json and progress/<id>.json)
Item schema: {"id","book","ref","target","text","status","resolution","link"}"""
import json,glob,os,sys,re,collections
PF='/mnt/project-files'; D=PF+'/matrix/v2/data'; OUT=sys.argv[1]
MX='https://claude.ai/artifact/5sGz7d3ECLxMHxnxtHDL5d'
NOW='2026-12-11T21:25:00Z'
idx=json.load(open(D+'/index.json'))
ORDER=[b for c in idx['corpora'] for b in c['books']]; CORP={b:c['name'] for c in idx['corpora'] for b in c['books']}
E={}
for c in ['torah','fp','lp','wr','nt','dc']:
    for e in json.load(open(f'{D}/{c}.json')): E[e['id']]=e
def bk(ref): return ref.split('.')[0]
def eurl(eid): return MX+'#e-'+eid.replace('.','-')
def write(wid,items,statuses,unit,note=''):
    os.makedirs(OUT+'/items',exist_ok=True); os.makedirs(OUT+'/progress',exist_ok=True)
    items.sort(key=lambda x:(ORDER.index(x['book']) if x.get('book') in ORDER else 999,x.get('ref','')))
    json.dump({"workstream":wid,"updated":NOW,"unit":unit,"statuses":statuses,"note":note,"items":items},open(f'{OUT}/items/{wid}.json','w'),ensure_ascii=False,separators=(',',':'))
    cnt=collections.Counter(i['status'] for i in items)
    return cnt
res={}
# doubtful links
items=[]
for s in json.load(open(PF+'/audit/mech3.json'))['link_words_in_neither']:
    m=re.match(r'(\S+) -> (\S+): (.*)',s); src,tgt,w=m.groups()
    e=E.get(src); L=[l for l in (e or {}).get('links',[]) if l.get('ref')==tgt]
    if not e: st,r,txt='removed','Source entry no longer present.',''
    elif not L: st,r,txt='removed or moved','The link is no longer on this entry in the published build.',''
    else:
        l=L[0]; txt=f"[{l.get('type','')}] {l.get('note','')}"
        cor=[x for x in e.get('corrections') or [] if tgt.replace('.',' ') in x.get('change','') or tgt in x.get('change','')]
        st,r=('corrected',cor[0]['change']) if cor else ('pending','')
    items.append(dict(id=f'{src}>{tgt}',book=bk(src),ref=src,target=tgt,text=f'Quoted wording: {w}'+(f' — current note: {txt}' if txt else ''),status=st,resolution=r,link=eurl(src)))
res['doubtful-links']=write('doubtful-links',items,['pending','corrected','moved','removed','removed or moved','kept with argument'],'links','Derived from the audit file mech3.json (link_words_in_neither) and the published matrix build.')
# audit verdicts
minor,major,units=[],[],[]
for f in sorted(glob.glob(PF+'/audit/findings/*.json')):
    u=json.load(open(f)); name=os.path.basename(f)[:-5]
    if 'verdicts' not in u: continue
    ex={}
    for t in u.get('minor_examples') or []:
        k=t.split(':')[0].strip(); ex.setdefault(k,t[len(k)+1:].strip())
    iss={}
    for x in u.get('issues') or []:
        for k in re.findall(r'[0-9A-Za-z]+\.\d+\.\d+[a-z]',x.get('id','')): iss.setdefault(k,x.get('what',''))
    cnt=collections.Counter(u['verdicts'].values())
    units.append(dict(id=name,book=name.rsplit('-',1)[0],ref=name,target='',text=f"{u.get('entries_examined',len(u['verdicts']))} entries, {u.get('verses_examined','?')} verses: "+', '.join(f'{v} {k}' for k,v in cnt.items()),status='complete',resolution=(u.get('unit_observations') or '')[:600],link=''))
    for eid,v in u['verdicts'].items():
        e=E.get(eid); cor=(e or {}).get('corrections') or []
        if v=='minor':
            minor.append(dict(id=eid,book=bk(eid),ref=eid,target='',text=ex.get(eid,'Itemised in the audit unit '+name+' (no example text recorded for this entry).'),status='corrected' if any('minor' in (c.get('source') or '').lower() for c in cor) else 'pending',resolution='; '.join(c['change'] for c in cor if 'minor' in (c.get('source') or '').lower()),link=eurl(eid)))
        elif v in('major','critical'):
            major.append(dict(id=eid,book=bk(eid),ref=eid,target='',text=(v.upper()+': ')+(iss.get(eid,'See '+name+' in the audit majors files.'))[:700],status='corrected' if cor else 'pending',resolution='; '.join(c['change'] for c in cor)[:900],link=eurl(eid)))
res['fix-minors']=write('fix-minors',minor,['pending','corrected','no change needed'],'entries','Minor findings by entry, from audit/findings/*.json; the text is the auditor\'s example where one was recorded.')
res['fix-majors']=write('fix-majors',major,['pending','corrected','no change needed'],'entries','Major and critical findings by entry; status from the correction log on each entry.')
res['audit-entries']=write('audit-entries',units,['pending','complete'],'audit units','One item per audit unit, with the auditors\' verdict counts and observations.')
# variants (divergence notes)
items=[dict(id=k,book=e['book'] if 'book' in e else bk(k),ref=k,target='',text=e['divergence'],status='pending',resolution='',link=eurl(k)) for k,e in E.items() if e.get('divergence')]
for i in items: i['book']=bk(i['ref'])
res['variants']=write('variants',items,['pending','verified with sources','unresolved, stated openly'],'flags','Every entry carrying a textual-divergence note in the published build.')
# ambiguity flags -> listed in defects? no: separate list for uncertainty
# link argumentation
items=[]
for k,e in E.items():
    for l in e.get('links') or []:
        items.append(dict(id=f"{k}>{l.get('ref')}",book=bk(k),ref=k,target=l.get('ref',''),text=f"[{l.get('type','')}] {l.get('note','')}",status='argued' if l.get('argument') else 'pending',resolution=l.get('argument',''),link=eurl(k)))
res['link-argument']=write('link-argument',items,['pending','argued','argued with doubt stated','removed'],'links','Every cross-reference in the published build.')
# per-book workstreams
def perbook(wid,fn,statuses,unit,note):
    its=[]
    for b in ORDER:
        st,txt,r,link=fn(b); its.append(dict(id=b,book=b,ref=b,target='',text=txt,status=st,resolution=r,link=link))
    res[wid]=write(wid,its,statuses,unit,note)
byb=collections.defaultdict(list)
for k,e in E.items(): byb[bk(k)].append(e)
perbook('matrix-pass1',lambda b:('complete',f'{len(byb[b])} entries; {sum(len(e["links"]) for e in byb[b])} links; {CORP[b]}','',''),['pending','complete'],'books','Entries per book in the published build.')
perbook('evidence',lambda b:('complete' if CORP[b]=='Torah' else 'pending',f'{sum(1 for e in byb[b] if e.get("meta"))} of {len(byb[b])} entries carry external-evidence records; {CORP[b]}','',''),['pending','in progress','complete'],'books','External evidence records per book.')
perbook('provenance',lambda b:('pending',f'{len(byb[b])} entries without a per-field provenance record','',''),['pending','in progress','complete'],'books','Provenance per field, tracked by book.')
def auth(b):
    p=f'{PF}/matrix/books-research/{b}.json'
    if os.path.exists(p):
        try:
            r=json.load(open(p)); a=r.get('author'); a=a if isinstance(a,str) else json.dumps(a,ensure_ascii=False)
            return ('drafted, awaiting skeptical check',f"Author: {a[:300]}",'Record at /mnt/project-files/matrix/books-research/'+b+'.json','')
        except Exception as ex: return ('in progress','Record file present but not yet complete.','','')
    return ('pending','No record yet.','','')
perbook('authorship',auth,['pending','in progress','drafted, awaiting skeptical check','checked','complete'],'books','Status read from the record files in matrix/books-research/.')
json.dump(res,open(OUT+'/counts.json','w'),indent=1)
print({k:dict(v) for k,v in res.items()})
