# Applies evidence2/out/e*.json to data/torah.json meta pairs; logs each change on the entry.
import json,glob,sys,collections
D=sys.argv[1]; OUT=sys.argv[2]; DATE='2026-12-11'
E=json.load(open(D+'/torah.json')); BY={e['id']:e for e in E}
rows=[]
for f in sorted(glob.glob(OUT+'/e*.json')): rows+=json.load(open(f))['pairs']
st=collections.Counter(); rem=collections.defaultdict(list); bad=[]
for r in rows:
    e=BY.get(r['id'])
    if not e or r['idx']>=len(e.get('meta',[])) or e['meta'][r['idx']]['key']!=r['key']: bad.append((r['id'],r['idx'])); continue
    m=e['meta'][r['idx']]; old=m.get('relation'); new=r['relation']; st[(old,new)]+=1
    if new=='remove': rem[r['id']].append(r['idx'])
    else:
        m['relation']=new; m['note']=r.get('note') or m.get('note')
        m['basis']=r.get('basis',m.get('basis')); m['uncertain']=bool(r.get('uncertain',m.get('uncertain')))
        m['claimKind']=r.get('claim_kind','')
        for k in ('similar','differs','polemic'):
            if r.get(k): m[k]=r[k]
            else: m.pop(k,None)
    if r.get('changed') or new!=old:
        e.setdefault('corrections',[]).append({'date':DATE,'source':'Evidence re-review (owner\'s rule on external evidence)',
          'change':f"{m.get('name',r['key'])}: {old} → {'removed' if new=='remove' else new}" + ('' if new!=old else '; note revised'),
          'reason':r.get('reason','')})
for i,idxs in rem.items():
    for x in sorted(idxs,reverse=True): BY[i]['meta'].pop(x)
json.dump(E,open(D+'/torah.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(rows),'rows; bad',bad); print(sorted(st.items(),key=lambda x:-x[1]))
c=collections.Counter(m['relation'] for e in E for m in e.get('meta',[])); print(c)
