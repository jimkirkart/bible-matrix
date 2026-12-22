"""Orient every cross-reference so that the passage that refers is the later text and the passage referred to is the earlier.
Order: Hebrew Bible < Second Temple writings (deuterocanon, 1 Enoch, Jubilees) < New Testament < 2 Esdras; within a layer canonical order; within a book verse order."""
import json,re,collections,sys
D='/home/user/build/data/'
idx=json.load(open(D+'index.json'))
CORP=['torah','fp','lp','wr','nt','dc']
order=[b for c in idx['corpora'] for b in c['books']]; corp={b:c['key'] for c in idx['corpora'] for b in c['books']}
layer=lambda b: 3 if b=='2Esd' else {'torah':0,'fp':0,'lp':0,'wr':0,'dc':1,'nt':2}[corp[b]]
def rank(i):
  p=i.split('.'); b=p[0]
  ch=int(re.match(r'\d+',p[1]).group()) if len(p)>1 and re.match(r'\d+',p[1]) else 0
  m=re.match(r'(\d+)(\w*)',p[2]) if len(p)>2 else None
  return (layer(b),order.index(b),ch,int(m.group(1)) if m else 0,m.group(2) if m else '')
data={};E={}
for c in CORP:
  d=json.load(open(D+c+'.json')); data[c]=d
  for e in (d['entries'] if isinstance(d,dict) else d): E[e['id']]=e
before=sum(len(l.get('to',[])) for e in E.values() for l in e['links'])
moved=[];add=collections.defaultdict(list)
for e in E.values():
  keep=[]
  for l in e['links']:
    to=l.get('to',[]) or []
    stay=[t for t in to if t not in E or rank(t)<rank(e['id'])]
    go=[t for t in to if t in E and rank(t)>=rank(e['id']) and t!=e['id']]
    for t in go:
      add[t].append({'ref':re.sub(r'[a-z]+$','',e['id']),'type':l['type'],'note':l.get('note',''),'to':[e['id']]})
      moved.append((e['id'],t,l['type'],l.get('note','')))
    if go:
      if stay: l['to']=stay; l['ref']=re.sub(r'[a-z]+$','',stay[0]); keep.append(l)
      elif not to: keep.append(l)
    else: keep.append(l)
  e['links']=keep
for t,ls in add.items():
  ex={(x2,l['type']) for l in E[t]['links'] for x2 in l.get('to',[])}
  for l in ls:
    if (l['to'][0],l['type']) not in ex: E[t]['links'].append(l); ex.add((l['to'][0],l['type']))
# recompute inbound
for e in E.values(): e['inbound']=[]
for e in E.values():
  for l in e['links']:
    for t in l.get('to',[]) or []:
      if t in E: E[t]['inbound'].append({'from':e['id'],'type':l['type'],'note':l.get('note','')})
bad=[(e['id'],t) for e in E.values() for l in e['links'] for t in l.get('to',[]) if t in E and rank(t)>rank(e['id'])]
after=sum(len(l.get('to',[])) for e in E.values() for l in e['links'])
for c in CORP: json.dump(data[c],open(D+c+'.json','w'),ensure_ascii=False,separators=(',',':'))
g=json.load(open(D+'graph.json'))
g['edges']=[[e['id'],t,l['type']] for e in E.values() for l in e['links'] for t in (l.get('to',[]) or []) if t in E]
json.dump(g,open(D+'graph.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(moved,open('/mnt/project-files/matrix/tooling/linkdir_moved.json','w'),ensure_ascii=False)
xb=sum(1 for s,t,_,_ in moved if s.split('.')[0]!=t.split('.')[0])
print('links before',before,'after',after,'reoriented',len(moved),'cross-book',xb,'remaining wrong',len(bad),'edges',len(g['edges']))
