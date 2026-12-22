import json,sys,collections,re
sys.path.insert(0,'/tmp/fix2');from al3 import align
T='/home/user/build/data/text'
K=json.load(open('/tmp/src/en/KJVA.json'));kb={b['name']:b for b in K['books']}
def kjv(name,vmap=lambda c,v:(c,v)):
    out=collections.OrderedDict()
    for c in kb[name]['chapters']:
        for v in c['verses']:
            cc,vv=vmap(c['chapter'],v['verse'])
            if cc is not None: out.setdefault(str(cc),[]).append((f'{cc}.{vv}',v['text'].strip()))
    return out
SPEC={'Jdt':('Judith',None),'Wis':('Wisdom',None),'Sir':('Sirach',None),'1Macc':('I Maccabees',None),'2Macc':('II Maccabees',None),'1Esd':('I Esdras',None),'Sus':('Susanna',None),'Bel':('Bel and the Dragon',None),
 'Bar':('Baruch',lambda c,v:(c,v) if c<=5 else (None,None)),'EpJer':('Baruch',lambda c,v:(1,v-1) if c==6 else (None,None)),'PrAzar':('Prayer of Azariah',lambda c,v:(3,v+23))}
res={}
import os
IDB=float(os.environ.get('IDB','1'));ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None
for code,(nm,vm) in SPEC.items():
    if ONLY and code not in ONLY: continue
    G=json.load(open(f'{T}/{code}.json'));E=kjv(nm,vm) if vm else kjv(nm)
    gch=collections.OrderedDict()
    for k,(g,e) in G.items(): gch.setdefault(k.split('.')[0],[]).append((k,g))
    pairs={};diff=0;miss=0;chs=[]
    for c,gl in gch.items():
        el=E.get(c)
        if not el: chs.append(c);continue
        r=sum(len(x) for _,x in el)/max(1,sum(len(x) for _,x in gl))
        path=align(gl,el,idb=IDB)
        for (a,b),(x,y) in path:
            gk=[gl[i][0] for i in range(a,b)];ek=[el[j][0] for j in range(x,y)]
            for n,k in enumerate(gk): pairs[k]=(ek if n==0 else ['MERGED:'+gk[0]]) if ek else []
        for k in [k for k,_ in gl]:
            cur=k if (G[k][1] is not None) else None
            new=pairs.get(k,[])
            if not new or new[0].startswith('MERGED'): continue
            if new!=[k]: diff+=1
    res[code]=pairs
    nG=len(G);print(code,'greek',nG,'kjv',sum(len(v) for v in E.values()),'pairings differing from key-match',diff,'chapters w/o kjv',chs)
json.dump(res,open('/tmp/fix2/kjva_pairs_'+os.environ.get('TAG','x')+'.json','w'))
