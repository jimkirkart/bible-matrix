import json,glob,sys,collections
D,OUT=sys.argv[1],sys.argv[2]
K={};NEW={}
for f in sorted(glob.glob(OUT+'/k*.json')):
    d=json.load(open(f)); assert d.get('complete'),f
    K.update(d['claims'])
    for n in d.get('new_kinds',[]): NEW.setdefault(n['kind'],n)
ix=json.load(open(D+'/index.json')); c=collections.Counter(); miss=0
for co in ix['corpora']:
    E=json.load(open(f"{D}/{co['key']}.json"))
    for e in E:
        r=K.get(e['id'])
        if not r: miss+=1; continue
        e['kind']={'kind':r['kind'],'also':[a for a in (r.get('also') or []) if a!=r['kind']][:2],'marker':r.get('marker',''),'basis':r.get('basis','')}
        c[r['kind']]+=1
    json.dump(E,open(f"{D}/{co['key']}.json",'w'),ensure_ascii=False,separators=(',',':'))
json.dump(NEW,open('/tmp/kd/newkinds.json','w'),ensure_ascii=False,indent=1)
print('missing',miss); print(c.most_common()); print(list(NEW))
