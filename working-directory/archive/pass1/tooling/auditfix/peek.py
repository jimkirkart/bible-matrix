import json,sys
D='/home/user/build/data';E={}
for c in ['torah','fp','lp','wr','nt','dc']:
    for e in json.load(open(f'{D}/{c}.json')):E[e['id']]=e
for i in sys.argv[1:]:
    e=E[i];print('=====',i,e['ref'],e.get('end'))
    for f in ['claim','gloss','speaker','priority','divergence','flag','ambiguity','evaluations']:
        if e.get(f):print(' ',f,':',json.dumps(e[f],ensure_ascii=False)[:600])
    for l in e['links']:print('  link',l['ref'],l['type'],l['note'][:200])
