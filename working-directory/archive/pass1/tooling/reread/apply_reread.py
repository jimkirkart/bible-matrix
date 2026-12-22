"""Apply matrix/reread/out.json (analyst re-reading of repaired passages) plus range and key-order repairs to the build.
Logs every change in the passage's corrections; rebuilds inbound, graph nodes/edges for dc."""
import json,re,sys
D=sys.argv[1] if len(sys.argv)>1 else '/home/user/build/data/'
DATE='2026-12-12'; SRC='Analyst re-reading after source repair'
CORP=['torah','fp','lp','wr','nt','dc']
data={c:json.load(open(D+c+'.json')) for c in CORP}
L=lambda c:data[c] if isinstance(data[c],list) else data[c]['entries']
E={e['id']:e for c in CORP for e in L(c)}
def log(e,change,reason): e.setdefault('corrections',[]).append({'date':DATE,'source':SRC,'change':change,'reason':reason})
# 1. key order: move misplaced restored keys after their predecessor
def move(book,key,after):
  t=json.load(open(f'{D}text/{book}.json')); v=t.pop(key); it=list(t.items())
  i=[k for k,_ in it].index(after); it.insert(i+1,(key,v)); json.dump(dict(it),open(f'{D}text/{book}.json','w'),ensure_ascii=False,separators=(',',':'))
move('1En','60.16','60.15'); move('1En','91.14','91.13')
# 2. analyst revisions
o=json.load(open('/mnt/project-files/matrix/reread/out.json'))
FIELD={'heb':'Excerpt of the original','gloss':'Literal translation','claim':'Summary','flag':'Uncertainty flag','purposes':'Purpose clauses','divergence':'Textual divergence note','variant':'Variant record','evaluations':'Evaluations','topics':'Topics','keyTerms':'Key terms','kind':'Form and content','ref':'Start reference','end':'End reference'}
n=0
for r in o['revisions']:
  e=E[r['id']]
  for f,v in r['changes'].items():
    old=e.get(f)
    if old==v: continue
    e[f]=v; n+=1
    short=lambda x: (json.dumps(x,ensure_ascii=False) if not isinstance(x,str) else x)[:300]
    log(e,f"{FIELD.get(f,f)} revised (was: {short(old)})",r['reasons'].get(f,'Re-read against the repaired text.'))
# 3. range repairs found during the re-reading (neighbouring passages)
def rng(i,ref=None,end=None,why=''):
  e=E[i]
  if ref and e['ref']!=ref: log(e,f"Start reference {e['ref']} corrected to {ref}",why); e['ref']=ref
  if end and e['end']!=end: log(e,f"End reference {e['end']} corrected to {end}",why); e['end']=end
rng('1Macc.9.23a',end='1Macc.9.25',why='The restored verse division places Bacchides appointing impious men at 9:25, which this passage summarizes.')
rng('1Macc.9.25a',ref='1Macc.9.26',end='1Macc.9.26',why='The restored verse division places the search for the friends of Judas at 9:26.')
rng('1En.91.13a',end='1En.91.14',why='Restored verse 91:14 (the ninth week), which this passage summarizes, follows 91:13.')
rng('1En.60.14a',end='1En.60.16',why='Restored verse 60:16 (the spirit of the sea), which this passage summarizes, follows 60:15.')
# duplicate correction lines
for i in ('Jdt.9.19a','EsthGk.4.1a1a'):
  c=E[i]['corrections']; seen=[]; [seen.append(x) for x in c if x not in seen]; E[i]['corrections']=seen
# 4. new passages
dc=L('dc'); pos=[x['id'] for x in dc].index('Bel.1.33a')+1
for k,p in enumerate(o['new']):
  p=dict(p); p.setdefault('inbound',[]); p['corrections']=[]; log(p,'Passage added: verses restored from Brenton\'s Septuagint and read for the first time','The Swete source lacked Bel 37–42.')
  dc.insert(pos+k,p); E[p['id']]=p
# 5. inbound + graph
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
node={x[0]:x for x in g['nodes']}
for c in CORP:
  for e in L(c):
    cv=e['ref'].split('.',1)[1].replace('.',':')
    nn=[e['id'],e['book'],int(e['ref'].split('.')[1]) if e['ref'].split('.')[1].isdigit() else node.get(e['id'],[0,0,0])[2],c,cv,e['claim']]
    if e['id'] in node: node[e['id']][4:6]=nn[4:6]
    else:
      g['nodes'].insert([x[0] for x in g['nodes']].index('Bel.1.33a')+1+[p['id'] for p in o['new']].index(e['id']),nn); node[e['id']]=nn
g['edges']=[[e['id'],x,l['type']]+([1] if l.get('parallel') else []) for e in E.values() for l in e['links'] for x in (l.get('to') or []) if x in E]
json.dump(g,open(D+'graph.json','w'),ensure_ascii=False,separators=(',',':'))
print('field changes',n,'passages',len(E),'edges',len(g['edges']))
