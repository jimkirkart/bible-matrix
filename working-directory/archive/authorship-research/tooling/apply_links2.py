"""Apply link-completion outcomes (links2/out/*.json) to the book records. Idempotent: applied ids kept in links2/applied.json."""
import json,glob,os
R='/mnt/project-files/matrix/books-research/'
ap_f=R+'links2/applied.json'
applied=set(json.load(open(ap_f))) if os.path.exists(ap_f) else set()
recs={};n=0
for f in sorted(glob.glob(R+'links2/out/*.json')):
    for o in json.load(open(f)):
        if o['outcome']=='pending' or o['id'] in applied: continue
        b,kind,i=o['id'].split('|');i=int(i)
        d=recs.setdefault(b,json.load(open(R+b+'.json')))
        e=d[kind][i];log=d.setdefault('corrections',[])
        def ch(field,new,reason):
            old=e.get(field)
            if old==new: return
            e[field]=new
            log.append({"date":"2026-12-11","source":"link completion pass","field":f"{kind}[{i}].{field}","change":f"{json.dumps(old,ensure_ascii=False)} -> {json.dumps(new,ensure_ascii=False)}","reason":reason})
        note=o.get('note') or ''
        if o.get('link'): ch('link',o['link'],note)
        if o.get('verified'): ch('verified',o['verified'],note)
        c=o.get('correction')
        if c and c.get('field') and c.get('new'): ch(c['field'],c['new'],c.get('reason') or note)
        applied.add(o['id']);n+=1
for b,d in recs.items(): json.dump(d,open(R+b+'.json','w'),ensure_ascii=False,indent=1)
json.dump(sorted(applied),open(ap_f,'w'))
print('applied',n,'total applied',len(applied),'books',len(recs))
