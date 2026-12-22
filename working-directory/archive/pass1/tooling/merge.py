import json,re,collections,unicodedata as U
E=json.load(open('merged_raw.json'))
R={r['key']:r for r in json.load(open('register.json'))}
A={**json.load(open('assess_A_out.json')),**json.load(open('assess_B_out.json'))}
BOOKS=['Gen','Exod','Lev','Num','Deut']
def k(r):
    b,c,v=r.split('.')[:3]; return (b,int(c),int(re.match(r'\d+',v).group()))
# index of ref -> entries covering
cover=collections.defaultdict(list)
for e in E:
    b1,c1,v1=k(e['ref']);b2,c2,v2=k(e['end'])
    e['_s']=(c1,v1);e['_e']=(c2,v2);e['_b']=b1
bybook=collections.defaultdict(list)
for e in E: bybook[e['_b']].append(e)
def find(ref):
    try: b,c,v=k(ref)
    except Exception: return []
    return [x['id'] for x in bybook.get(b,[]) if x['_s']<=(c,v)<=x['_e']]
inbound=collections.defaultdict(list); ext=0; internal=0; bad=0
for e in E:
    for L in e['links']:
        r=str(L.get('ref','')).split('-')[0].strip()
        t=find(r)
        L['to']=t
        if t:
            internal+=1
            for x in t: inbound[x].append({'from':e['id'],'type':L.get('type'),'note':L.get('note')})
        elif r.split('.')[0] in BOOKS: bad+=1
        else: ext+=1
for e in E:
    e['inbound']=inbound.get(e['id'],[])
    e['meta']=[{**a,'name':R[a['key']]['name'],'tier':R[a['key']]['tier']} for a in A.get(e['id'],[])]
    e['heb']=U.normalize('NFC',e['heb'] or '')
    for x in ('_s','_e','_b'): e.pop(x)
json.dump(E,open('matrix_torah.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(list(R.values()),open('register_out.json','w'),ensure_ascii=False,separators=(',',':'))
print('entries',len(E),'links',sum(len(e['links']) for e in E),'resolved within Torah',internal,'outside Torah',ext,'unresolved Torah',bad)
print('purpose filled',sum(1 for e in E if e['purpose']),collections.Counter(e['purpose']['marker'] for e in E if e['purpose']))
print('purpose class',collections.Counter(e['purpose'].get('class') for e in E if e['purpose']))
print('priority',sum(1 for e in E if e['priority']),'speakerEval',sum(1 for e in E if e['speakerEval']),'flags',sum(1 for e in E if e['flag']),'divergence',sum(1 for e in E if e['divergence']))
print('speaker',collections.Counter(e['speaker']['type'] for e in E))
print('subject',collections.Counter(s for e in E for s in e['subject']))
print('link types',collections.Counter(L.get('type') for e in E for L in e['links']))
print('outside books',collections.Counter(str(L.get('ref')).split('.')[0] for e in E for L in e['links'] if not L['to']).most_common(25))
