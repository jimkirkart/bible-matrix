import json,collections,sys
exec(open('/tmp/fix2/decide.py').read().split('if __name__')[0])
D=json.load(open(sys.argv[1]))
TOT=0
for code in D:
  G=json.load(open(f'/home/user/build/data/text/{code}.json'));e=E(code);ek=list(e);idx={k:i for i,k in enumerate(ek)};sus=[]
  ET={k:et(v) for k,v in e.items()}
  for k,(t,v) in D[code].items():
    if t=='merged' or not v: continue
    gw=set(gt(G[k][0]));s=lex(gw,[w for x in v for w in ET[x]])
    i=idx[v[0]];best=max(((lex(gw,ET[ek[j]]),ek[j]) for j in range(max(0,i-12),min(len(ek),i+13)) if ek[j] not in v),default=(0,None))
    if best[0]-s>=0.3 and len(ET[best[1]])>=3: sus.append((k,v,round(s,2),best[1],round(best[0],2)))
  TOT+=len(sus);print(code,len(sus),sus[:25])
print(TOT)
