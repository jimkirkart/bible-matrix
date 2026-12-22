"""Apply minor-finding correction ops written by the correction analysts.
Usage: python3 -I apply_ops.py <data_dir> <ops.json> [...]
Each ops file: {"unit":..., "ops":[...], "unitemised":[...]}.
Ops: set {id,field,value,reason}; renote {id,ref,note,reason}; retarget {id,ref,new,note,reason};
     rmlink {id,ref,reason}; retype {id,ref,type,reason}; settext {book,key,english,reason}; nochange {id,finding,reason}
"""
import json,re,sys,unicodedata
D=sys.argv[1];C=['torah','fp','lp','wr','nt','dc']
DATA={c:json.load(open(f'{D}/{c}.json')) for c in C}
E={e['id']:e for c in C for e in DATA[c]}
G=json.load(open(f'{D}/graph.json'))
DATE='2026-12-11';AUD='Independent audit, minor finding'
FIELDS={'metaCandidate','meta','claim','gloss','divergence','ambiguity','flag','priority','speaker','addressee','form','setting','subject','purposes','evaluations','topics','keyTerms'}
TXT={}
def txt(b):
    if b not in TXT: TXT[b]=json.load(open(f'{D}/text/{b}.json'))
    return TXT[b]
def norm(s): return re.sub(r'[֑-ֽ֯׀׃׆׳״\s\-־׀,.;:·?!\'"“”‘’()\[\]]','',unicodedata.normalize('NFC',s or ''))
def pv(r):
    b,c,v=r.split('.')[:3];return b,int(c),int(re.match(r'\d+',v).group())
def rangetext(e):
    b,c1,v1=pv(e['ref']);_,c2,v2=pv(e.get('end') or e['ref']);T=txt(b)
    return ' '.join(T[k][0] for k in T if re.match(r'^\d+\.\d+$',k) and c1*1000+v1<=int(k.split('.')[0])*1000+int(k.split('.')[1])<=c2*1000+v2)
def cover(ref):
    b,c,v=pv(ref);x=c*1000+v;out=[]
    for e in E.values():
        if e['book']!=b:continue
        _,c1,v1=pv(e['ref']);_,c2,v2=pv(e.get('end') or e['ref'])
        if c1*1000+v1<=x<=c2*1000+v2: out.append(e['id'])
    return out
def R(r): return r.replace('.',' ',1).replace('.',':')
def log(i,change,reason): E[i].setdefault('corrections',[]).append({'date':DATE,'source':AUD,'change':change,'reason':reason})
def link(i,ref):
    L=[l for l in E[i]['links'] if l['ref']==ref]
    if len(L)!=1: raise ValueError(f'link {ref} not unique/absent on {i}: {[l["ref"] for l in E[i]["links"]]}')
    return L[0]
def unhook(i,l):
    for t in l.get('to',[]):
        if t in E: E[t]['inbound']=[x for x in E[t].get('inbound',[]) if not (x.get('from')==i and x.get('type')==l['type'])]
        G['edges']=[ed for ed in G['edges'] if not (ed[0]==i and ed[1]==t)]
def hook(i,l):
    for t in l['to']:
        E[t].setdefault('inbound',[]).append({'from':i,'type':l['type'],'note':l['note']});G['edges'].append([i,t,l['type']])
def short(v):
    s=json.dumps(v,ensure_ascii=False) if not isinstance(v,str) else v
    return s if len(s)<=600 else s[:600]+'…'
LABEL={'metaCandidate':'the candidate external evidence','meta':'the external evidence','claim':'the claim','gloss':'the literal translation','divergence':'the textual divergence note','ambiguity':'the ambiguity note','flag':'the uncertainty flag','priority':'the priority statement','speaker':'the speaker','addressee':'the addressee','form':'the literary form','setting':'the setting','subject':'the subject','purposes':'the purpose clauses','evaluations':'the evaluations','topics':'the topics','keyTerms':'the key terms'}
def do(op):
    k=op['op'];r=op['reason'].strip();assert r,'empty reason'
    if k=='nochange': return 'nochange'
    if k=='settext':
        T=txt(op['book']);assert op['key'] in T;old=T[op['key']][1];T[op['key']][1]=op['english'];return ('text',op['book'],op['key'],old,op['english'],r)
    i=op['id'];assert i in E,f'unknown id {i}';e=E[i]
    if k=='set':
        f=op['field'];assert f in FIELDS,f'field {f}';v=op['value']
        if f in('claim',) : assert isinstance(v,str) and len(v)>20
        if f=='priority' and v:
            assert v.get('kind') and v.get('heb'),'priority needs kind and heb'
            assert norm(v['heb']) in norm(rangetext(e)) or '…' in v['heb'] or '...' in v['heb'], 'priority.heb not verbatim in range'
        if f=='flag' and v: assert isinstance(v,dict) and v.get('reason')
        old=e.get(f);e[f]=v
        if v is None or v==[] : log(i,f'Removed {LABEL[f]} (was: "{short(old)}").',r)
        else: log(i,f'Corrected {LABEL[f]} (was: "{short(old)}"; now: "{short(v)}").',r)
    elif k=='renote':
        l=link(i,op['ref']);old=l['note'];l['note']=op['note']
        for t in l.get('to',[]):
            for x in E[t].get('inbound',[]):
                if x.get('from')==i: x['note']=op['note']
        log(i,f'Corrected the note of the {l["type"]} link to {R(op["ref"])} (was: "{old}"; now: "{op["note"]}").',r)
    elif k=='retarget':
        l=link(i,op['ref']);old=dict(l);to=cover(op['new']);assert to,f'no entry covers {op["new"]}'
        unhook(i,l);l['ref']=op['new'];l['note']=op['note'];l['to']=to;hook(i,l)
        log(i,f'Moved the {l["type"]} link from {R(op["ref"])} to {R(op["new"])} (note was: "{old["note"]}"; now: "{op["note"]}").',r)
    elif k=='rmlink':
        l=link(i,op['ref']);unhook(i,l);e['links'].remove(l)
        log(i,f'Removed the {l["type"]} link to {R(op["ref"])} (note was: "{l["note"]}").',r)
    elif k=='retype':
        l=link(i,op['ref']);old=l['type'];unhook(i,l);l['type']=op['type'];hook(i,l)
        log(i,f'Changed the type of the link to {R(op["ref"])} from {old} to {op["type"]}.',r)
    else: raise ValueError('unknown op '+k)
    return 'ok'
rep={'applied':0,'nochange':[],'rejected':[],'text':[],'unitemised':[]}
for p in sys.argv[2:]:
    F=json.load(open(p))
    rep['unitemised']+=F.get('unitemised',[])
    for op in F['ops']:
        try:
            snap=json.dumps(E.get(op.get('id'),{}),ensure_ascii=False)
            res=do(op)
            if res=='nochange': rep['nochange'].append(op)
            elif isinstance(res,tuple): rep['text'].append(res)
            else: rep['applied']+=1
        except Exception as ex:
            if op.get('id') in E: E[op['id']].clear();E[op['id']].update(json.loads(snap))
            rep['rejected'].append({'file':p,'op':op,'error':str(ex)})
for c in C: json.dump(DATA[c],open(f'{D}/{c}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(G,open(f'{D}/graph.json','w'),ensure_ascii=False,separators=(',',':'))
for b,T in TXT.items():
    if any(t[1]==b for t in rep['text']): json.dump(T,open(f'{D}/text/{b}.json','w'),ensure_ascii=False,separators=(',',':'))
print(json.dumps({'applied':rep['applied'],'nochange':len(rep['nochange']),'rejected':len(rep['rejected']),'text':len(rep['text'])}))
json.dump(rep,open('/tmp/apply_report.json','w'),ensure_ascii=False,indent=1)
