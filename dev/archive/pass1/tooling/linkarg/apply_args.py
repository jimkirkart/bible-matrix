"""Apply link-argument/ops.json: attach each link's argument (l.argument, l.doubt), retype (type_new), remove (outcome removed).
Links with several targets are split into one link per target. Logs retypes and removals in corrections; rebuilds inbound + graph edges."""
import json,collections,sys
D=sys.argv[1] if len(sys.argv)>1 else '/home/user/build/data/'
DATE='2026-12-12'; SRC='Analyst argument of each cross-reference'
CORP=['torah','fp','lp','wr','nt','dc']
data={c:json.load(open(D+c+'.json')) for c in CORP}
L=lambda c:data[c] if isinstance(data[c],list) else data[c]['entries']
E={e['id']:e for c in CORP for e in L(c)}
ops={}
for o in json.load(open('/mnt/project-files/matrix/link-argument/ops.json')): ops[(o['from'],o['to'],o['type'])]=o
used=set(); st=collections.Counter(); nolink=0
def log(e,ch,r): e.setdefault('corrections',[]).append({'date':DATE,'source':SRC,'change':ch,'reason':r})
for e in E.values():
  new=[]
  for l in e.get('links') or []:
    tos=l.get('to') or []
    if not tos:
      k=(e['id'],l.get('ref'),l['type']); o=ops.get(k); nolink+=1
      if o:
        used.add(k)
        if o['outcome']=='removed': log(e,f"Cross-reference to {l.get('ref')} ({l['type']}) removed",o['argument']); st['removed']+=1; continue
        if o.get('type_new') and o['type_new']!=l['type']: log(e,f"Cross-reference to {l.get('ref')} retyped from {l['type']} to {o['type_new']}",o['argument']); l['type']=o['type_new']; st['retyped']+=1
        l['argument']=o['argument']
        if o['outcome']=='argued with doubt stated': l['doubt']=True; st['doubt']+=1
        else: st['argued']+=1
      new.append(l); continue
    for x in tos:
      k=(e['id'],x,l['type']); o=ops.get(k)
      n={kk:v for kk,v in l.items() if kk!='to'}; n['to']=[x]
      if o is None: st['no op']+=1; new.append(n); continue
      used.add(k)
      if o['outcome']=='removed':
        log(e,f"Cross-reference to {x} ({l['type']}) removed",o['argument']); st['removed']+=1; continue
      if o.get('type_new') and o['type_new']!=l['type']:
        log(e,f"Cross-reference to {x} retyped from {l['type']} to {o['type_new']}",o['argument']); n['type']=o['type_new']; st['retyped']+=1
      n['argument']=o['argument']
      if o['outcome']=='argued with doubt stated': n['doubt']=True; st['doubt']+=1
      else: st['argued']+=1
      # merge duplicate (same target, same type)
      dup=next((y for y in new if y.get('to')==[x] and y['type']==n['type']),None)
      if dup:
        if n['argument'] and n['argument'] not in (dup.get('argument') or ''): dup['argument']=((dup.get('argument') or '')+' '+n['argument']).strip()
        log(e,f"Duplicate cross-reference to {x} ({n['type']}) merged",'Same target and type after retyping.'); st['merged']+=1; continue
      new.append(n)
  e['links']=new
for e in E.values(): e['inbound']=[]
for e in E.values():
  for l in e['links']:
    for x in l.get('to') or []:
      if x in E:
        ib={'from':e['id'],'type':l['type'],'note':l.get('note','')}
        if l.get('parallel'): ib['parallel']=True
        if l.get('argument'): ib['argument']=l['argument']
        if l.get('doubt'): ib['doubt']=True
        E[x]['inbound'].append(ib)
for c in CORP: json.dump(data[c],open(D+c+'.json','w'),ensure_ascii=False,separators=(',',':'))
g=json.load(open(D+'graph.json'))
g['edges']=[[e['id'],x,l['type']]+([1] if l.get('parallel') else []) for e in E.values() for l in e['links'] for x in (l.get('to') or []) if x in E]
json.dump(g,open(D+'graph.json','w'),ensure_ascii=False,separators=(',',':'))
unused=[k for k in ops if k not in used]
print(dict(st),'unresolved-ref links',nolink,'ops unused',len(unused),unused[:8],'edges',len(g['edges']))
