"""Apply analysts' verification of divergence notes (matrix/variants/out/r*.json): rewrite e.divergence, store e.variant {status,witnesses,sources,resolution}, log in corrections."""
import json,glob
D='/home/user/build/data/'
P={}
for f in sorted(glob.glob('/mnt/project-files/matrix/variants/out/r*.json')): P.update(json.load(open(f))['passages'])
n=0;ch=0
for c in ['torah','fp','lp','wr','nt','dc']:
  d=json.load(open(D+c+'.json'))
  for e in (d['entries'] if isinstance(d,dict) else d):
    p=P.get(e['id'])
    if not p: continue
    old=e.get('divergence','')
    e['divergence']=p['divergence']
    e['variant']={'status':p['status'],'witnesses':p.get('witnesses',[]),'sources':p.get('sources',[]),'resolution':p.get('resolution','')}
    e.setdefault('corrections',[]).append({'date':'2026-12-12','source':'Analyst verification of textual divergence notes','change':('Divergence note rewritten after checking the witnesses held. Previous note: '+old) if old!=p['divergence'] else 'Divergence note checked against the witnesses held; unchanged.','reason':p.get('resolution','')})
    n+=1; ch+= old!=p['divergence']
  json.dump(d,open(D+c+'.json','w'),ensure_ascii=False,separators=(',',':'))
print('applied',n,'rewritten',ch)
