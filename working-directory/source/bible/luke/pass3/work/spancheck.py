import json,re,sys,collections
sys.path.insert(0,'.'); import lk, far
L=json.load(open('links.json',encoding='utf-8'))
R=re.compile(r'^(LXX |Swete |Greek OT |MT )?((?:[1-4])?[A-Z][A-Za-z]+)\.(\d+\.\d+)\s+(.+)$')
res=[]
for l in L:
    n=l['note']; out={'id':l['id'],'to':l['to'],'type':l['type']}
    halves=n.split(' / ')
    if len(halves)<2: out['status']='noparse'; res.append(out); continue
    left=R.match(halves[0].strip()); right=R.match(' / '.join(halves[1:]).strip())
    if not left or not right: out['status']='noparse'; res.append(out); continue
    lsp=left.group(4).strip().rstrip('.;'); rsp=right.group(4).strip().rstrip('.;')
    lab,lref=left.group(2),left.group(3); rab,rref=right.group(2),right.group(3)
    out['luke']=(lab,lref,lsp); out['far']=(rab,rref,rsp,right.group(1))
    if lab!='Luke': out['status']='left-not-luke'
    else:
        ok=lk.check(lref,lsp) if hasattr(lk,'check') else None
        out['lcheck']=bool(ok)
    if right.group(1) and 'LXX' in (right.group(1) or '') or (right.group(1) or '').startswith('Swete') or (right.group(1) or '').startswith('Greek'): out['fcheck']='lxx-unchecked'
    elif rab in far.M:
        h=far.has(rab,rref,rsp); out['fcheck']=h
    else: out['fcheck']='nobook'
    res.append(out)
json.dump(res,open('spancheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
c=collections.Counter((r.get('status','ok'),r.get('lcheck'),str(r.get('fcheck'))) for r in res)
for k,v in c.most_common(): print(v,k)
