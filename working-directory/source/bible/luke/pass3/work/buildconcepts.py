import json,sys,collections
sys.path.insert(0,'/home/user/analysts/luke-scratch')
from concepts_def import D
P='/home/user/analysts/luke/working-directory/source/bible/luke/pass3/'
occ=collections.OrderedDict()
def key(r):
    c,v=r.split('.'); return (int(c),int(v))
rows=[json.loads(l) for l in open(P+'work/concept-occ.jsonl',encoding='utf-8')]
out=open(P+'concepts.jsonl','w',encoding='utf-8')
for i,(cid,d) in enumerate(sorted(D.items()),1):
    rs=sorted([r for r in rows if r['c']==cid],key=lambda r:key(r['ref']))
    seen=set();oc=[]
    for r in rs:
        k=(r['ref'],r['greek'])
        if k in seen: continue
        seen.add(k); oc.append({"passage":r['passage'],"ref":r['ref'],"greek":r['greek'],"basis":r['basis'],"how":r['how']})
    rec={"id":"Luke.P3.CO.%04d"%i,"concept":cid,"name":d['name'],"words_and_senses":d['words'],"includes":d['inc'],"excludes":d['exc'],
         "passages":sorted(set(o['passage'] for o in oc),key=lambda p:key('.'.join(p.split('.')[1:3]).rstrip('abcdefgh'))),
         "occurrences":oc,"related":d['rel'],"analyst":"Claude Opus 5.5","date":"2026-12-25"}
    out.write(json.dumps(rec,ensure_ascii=False)+'\n')
    print(cid,len(oc),len(rec['passages']))
