"""Apply analysts' source-defect repairs (matrix/defects/out/d*.json) to data/text/<Book>.json.
Only 'resolved' ops are applied, in file order, each only if the slot still holds op.current. New keys are inserted in verse order;
keys left empty in every slot are removed. Log: matrix/defects/applied.json."""
import json,glob,re
D='/home/user/build/data/text/'
def kv(k):
  m=re.match(r'(\d+)\.(\d+)(.*)',k); return (int(m[1]),int(m[2]),m[3]) if m else (0,0,k)
T={};log=[];mis=[];new=set()
ops=[]
for f in sorted(glob.glob('/mnt/project-files/matrix/defects/out/d*.json')):
  for op in json.load(open(f))['ops']: op['_f']=f[-8:-5]; ops.append(op)
for op in ops:
  b=op['book']
  if b not in T: T[b]=json.load(open(D+b+'.json'))
  t=T[b]
  if op.get('correctedKey') and op['status']=='resolved':
    if op['key'] in t:
      t2={};[t2.__setitem__(op['correctedKey'] if k==op['key'] else k,v) for k,v in t.items()];T[b]=t=t2
      log.append({'book':b,'key':op['key'],'rekey':op['correctedKey'],'resolution':op['resolution']})
    op['key']=op['correctedKey']
  if op['status']!='resolved': continue
  k=op['key'];s=op['slot']
  if k not in t: t[k]=['','']; new.add((b,k))
  while len(t[k])<=s: t[k].append('')
  if (t[k][s] or '')!=op['current']:
    mis.append((op['_f'],b,k,s)); continue
  t[k][s]=op['corrected']
  log.append({'book':b,'key':k,'slot':s,'kind':op['kind'],'before':op['current'],'after':op['corrected'],'basis':op['basis'],'resolution':op['resolution']})
rem=[]
for b,t in T.items():
  # place new keys in order
  for k in [k for (bb,k) in new if bb==b]:
    v=t.pop(k);items=list(t.items());pos=len(items)
    for i,(kk,_) in enumerate(items):
      if kv(kk)>kv(k) and kv(kk)[0]>=kv(k)[0]: pos=i;break
    items.insert(pos,(k,v));t=dict(items)
  for k in [k for k,v in t.items() if not any((x or '').strip() for x in v)]: t.pop(k);rem.append((b,k))
  T[b]=t;json.dump(t,open(D+b+'.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump({'applied':log,'mismatch':mis,'new':sorted(new),'removed':rem},open('/mnt/project-files/matrix/defects/applied.json','w'),ensure_ascii=False,indent=0)
print('applied',len([l for l in log if 'slot' in l]),'mismatch',len(mis),mis[:15],'new',sorted(new),'removed',rem)
