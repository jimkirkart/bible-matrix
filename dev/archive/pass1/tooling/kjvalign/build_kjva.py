import json,collections,re,shutil,os
exec(open('/tmp/fix2/decide.py').read().split('if __name__')[0])
D=json.load(open('/tmp/fix2/decisions2.json'))
OV={'Sir':{'33.38':('al',['33.28','33.29']),'33.39':('al',['33.30','33.31']),'7.16a':('al',['7.16']),'7.16b':('merged','7.16a'),'7.17a':('al',['7.17']),'7.17b':('merged','7.17a'),'17.9':('al',['17.9']),'44.23':('al',['44.23'])},
 '1Macc':{'3.21':('al',['3.21'])},'2Macc':{'4.20':('al',['4.20'])},
 'Wis':{'4.18':('al',['4.18']),'4.21':('al',['5.1']),'5.1':('merged','4.21')},
 'Jdt':{'15.14':('al',['16.1']),'16.1':('al',['16.2'])},
 'PrAzar':{'3.67':('al',['3.70']),'3.68':('al',['3.71']),'3.69':('al',['3.68']),'3.70':('al',['3.73']),'3.73':('al',['3.74']),'3.74':('al',['3.75']),'3.75':('al',['3.76']),'3.76':('al',['3.77']),'3.78':('al',['3.79']),'3.77':('al',['3.78']),'3.79':('al',['3.80']),'3.80':('al',['3.81']),'3.81':('al',['3.82']),'3.82':('al',['3.83']),'3.83':('al',['3.84']),'3.84':('al',['3.85']),'3.85':('al',['3.86']),'3.86':('al',['3.87']),'3.87':('al',['3.88']),'3.88':('al',['3.89']),'3.89':('al',['3.90']),'3.90':('al',['3.91'])}}
for b,o in OV.items():
    for k,v in o.items():
        assert k in D[b],(b,k); D[b][k]=list(v)
def real(code,x):
    c,v=x.split('.')
    if code=='EpJer': return ('Bar 6',str(int(v)+1))
    if code=='PrAzar': return ('Song of the Three',str(int(v)-23))
    return (None,None)
def fmt(keys,code=None):
    if code in('EpJer','PrAzar'):
        r=[real(code,x) for x in keys];return r[0][0]+':'+(r[0][1] if len(r)==1 else r[0][1]+'-'+r[-1][1]) if code=='EpJer' else r[0][0]+' v. '+(r[0][1] if len(r)==1 else r[0][1]+'-'+r[-1][1])
    c=[x.split('.') for x in keys]
    if len(keys)==1: return f'{c[0][0]}:{c[0][1]}'
    if all(x[0]==c[0][0] for x in c): return f'{c[0][0]}:{c[0][1]}-{c[-1][1]}' if len(c)>1 else ''
    return ', '.join(f'{a}:{b}' for a,b in c)
# Brenton prologue for Sirach
bre={l.split('\t')[0]:l.rstrip('\n').split('\t',1)[1] for l in open('/tmp/dl2/bre.tsv') if l.startswith('SIR 1:1\t')}
pro=bre['SIR 1:1'].split('All wisdom cometh')[0].strip()
T='/home/user/build/data/text';report={}
for code,d in D.items():
    G=json.load(open(f'{T}/{code}.json'));e=E(code);used=collections.Counter();n=collections.Counter()
    for k,(t,v) in d.items():
        if t=='merged':
            G[k][1]=f'[Included in the KJV English given at v. {v.replace(".",":")}]';n['merged']+=1;continue
        v=[x for x in v if x in e]
        if not v:
            if code=='Sir' and k=='0.1': G[k][1]=pro+' [Prologue as printed in Brenton (1851), which reproduces the KJV Apocrypha prologue]';n['prologue']+=1;continue
            G[k][1]='[No corresponding verse in the KJV Apocrypha]';n['none']+=1;continue
        for x in v: used[x]+=1
        txt=' '.join(e[x] for x in v)
        if v!=[k] or code in('EpJer','PrAzar'): txt+=f' [KJV {fmt(v,code)}]';n['renumbered']+=1
        else: n['same']+=1
        G[k][1]=txt
    unused=[x for x in e if not used[x]]
    report[code]={**n,'kjv_unused':unused}
    json.dump(G,open(f'{T}/{code}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(report,open('/tmp/fix2/kjva_report.json','w'),indent=0)
for c,r in report.items(): print(c,{k:v for k,v in r.items() if k!='kjv_unused'},'unused KJV:',r['kjv_unused'][:20],len(r['kjv_unused']))
