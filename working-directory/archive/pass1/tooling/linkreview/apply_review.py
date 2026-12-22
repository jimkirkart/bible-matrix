"""Apply analysts' review of the 2,337 reoriented links (link-direction/review.ops.json) to the matrix corpus files.
Logs each change in the passage's corrections; rebuilds inbound and graph.json edges (4th element 1 = parallel, no direction)."""
import json,re,collections
D='/home/user/build/data/'; R='/mnt/project-files/matrix/link-direction/'
CORP=['torah','fp','lp','wr','nt','dc']; DATE='2026-12-12'
SRC='Analyst review of reoriented cross-references'
U={u['unit']:u for u in json.load(open(R+'units.json'))}
ops=json.load(open(R+'review.ops.json'))
data={};E={}
for c in CORP:
  d=json.load(open(D+c+'.json')); data[c]=d
  for e in (d['entries'] if isinstance(d,dict) else d): E[e['id']]=e
ref=lambda i: re.sub(r'[a-z]+$','',i)
def log(i,change,reason): E[i].setdefault('corrections',[]).append({'date':DATE,'source':SRC,'change':change,'reason':reason})
def find(src,tgt,typ):
  for l in E[src]['links']:
    if l['type']==typ and tgt in (l.get('to') or []): return l
def detach(src,tgt,typ):
  """remove target from its link; returns a single-target copy of the link"""
  l=find(src,tgt,typ)
  if l is None: return None
  if len(l['to'])==1: E[src]['links'].remove(l); return l
  l['to'].remove(tgt); l['ref']=ref(l['to'][0])
  n=dict(l); n['to']=[tgt]; n['ref']=ref(tgt); return n
stat=collections.Counter(); miss=[]
for o in ops:
  u=U[o['unit']]; oc=o['outcome']; a,b,t=u['now_from'],u['now_to'],u['type']
  if find(a,b,t) is None: miss.append(o['unit']); continue
  if oc=='confirmed':
    log(a,f"Cross-reference to {b} ({t}) now stored on this passage (moved from {b})",o['reason'])
  elif oc=='merge confirmed':
    l=find(a,b,t)
    if o.get('keep_note'):
      if o['keep_note'] not in (l.get('note') or ''): l['note']=((l.get('note') or '')+'; '+o['keep_note']).strip('; ')
      log(a,f"Cross-reference from {b} ({t}) merged into the existing link to {b}; note extended: {o['keep_note']}",o['reason'])
    else: log(a,f"Cross-reference from {b} ({t}) merged into the existing link to {b}",o['reason'])
  elif oc=='parallel, no direction':
    l=detach(a,b,t); l['parallel']=True; E[a]['links'].append(l)
    if o.get('keep_note') and o['keep_note'] not in (l.get('note') or ''): l['note']=((l.get('note') or '')+'; '+o['keep_note']).strip('; ')
    log(a,f"Cross-reference with {b} ({t}) marked as a parallel without direction",o['reason'])
  elif oc=='direction restored':
    l=detach(a,b,t); nf,nt=o['from'],o['to']
    n={'ref':ref(nt),'type':t,'note':u.get('note') or l.get('note',''),'to':[nt]}
    ex=find(nf,nt,t)
    if ex is None: E[nf]['links'].append(n)
    log(a,f"Cross-reference to {b} ({t}) removed from this passage: direction restored",o['reason'])
    log(nf,f"Cross-reference to {nt} ({t}) restored to this passage"+(" (merged links reversed)" if u['merged'] else ""),o['reason'])
  elif oc=='removed':
    detach(a,b,t); log(a,f"Cross-reference to {b} ({t}) removed",o['reason'])
  stat[oc]+=1
for e in E.values(): e['inbound']=[]
for e in E.values():
  for l in e['links']:
    for x in l.get('to') or []:
      if x in E:
        ib={'from':e['id'],'type':l['type'],'note':l.get('note','')}
        if l.get('parallel'): ib['parallel']=True
        E[x]['inbound'].append(ib)
for c in CORP: json.dump(data[c],open(D+c+'.json','w'),ensure_ascii=False,separators=(',',':'))
g=json.load(open(D+'graph.json'))
g['edges']=[[e['id'],x,l['type']]+([1] if l.get('parallel') else []) for e in E.values() for l in e['links'] for x in (l.get('to') or []) if x in E]
json.dump(g,open(D+'graph.json','w'),ensure_ascii=False,separators=(',',':'))
tot=sum(len(l.get('to') or []) for e in E.values() for l in e['links'])
par=sum(1 for e in E.values() for l in e['links'] if l.get('parallel'))
print(dict(stat),'missing',len(miss),miss[:10],'links',tot,'parallel',par,'edges',len(g['edges']))
