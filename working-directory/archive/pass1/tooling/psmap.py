import json,re
exec(open('/tmp/scripts/versemap.py').read().split('out={}')[0])
JB={x['name']:x for x in J['books']};AB={x['name']:x for x in A['books']}
H=flat(JB['Psalms']);E=flat(AB['Psalms'])
res={};report=[]
for c in range(1,151):
    h=[x for x in H if x[0]==c];e=[x for x in E if x[0]==c];nH,nE=len(h),len(e);d=nH-nE
    s=d
    if d==0 and nH>1 and sim(e[0][2],h[1][2])>sim(e[0][2],h[0][2]): s=1
    if s<0: report.append((c,nH,nE,'NEG'));continue
    if s: report.append((c,nH,nE,s))
    for v in range(1,nH+1):
        k=f'Ps.{c}.{v}'
        if v<=s: res[k]=[f'{c}.title']
        elif s and d==0 and v==nH: res[k]=[f'{c}.{nE-1}',f'{c}.{nE}']
        elif s: res[k]=[f'{c}.{v-s}']
print([r for r in report if r[3] not in (1,2)], len(report))
print([r for r in report if r[3]==1 and r[1]==r[2]])
m=json.load(open('/tmp/work/versemap_ot.json'))
m={k:v for k,v in m.items() if not k.startswith('Ps.')};m.update(res)
json.dump(m,open('/tmp/work/versemap_ot.json','w'));print(len(m))
for k in ['Ps.3.1','Ps.3.2','Ps.51.1','Ps.51.2','Ps.51.3','Ps.13.5','Ps.13.6','Ps.18.1','Ps.18.51','Ps.60.2','Ps.23.1']: print(k,m.get(k))
