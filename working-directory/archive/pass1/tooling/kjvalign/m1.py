import json,glob,re,unicodedata,collections,math,pickle
import sys; sys.path.insert(0,"/tmp/fix2")
from al2 import strip
ES=set('the and of to that in he i his it a for unto is not be they with them him which shall was ye all you thou them me my as but have by from are this were their thy thee will her when so then there on said there hath had our we us an at or what who o if also no now these into upon do did even out up may might one man men'.split())
def gt(t): return [strip(w).lower()[:5] for w in re.findall(r'\w+',t) if not w.isdigit()]
def et(t): return [w.lower()[:5] for w in re.findall(r"[A-Za-z]+",t) if w.lower() not in ES]
if __name__=='__main__':
    NT='Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split()
    P=[]
    for b in NT:
        for k,(g,e) in json.load(open(f'/home/user/build/data/text/{b}.json')).items():
            if g and e: P.append((gt(g),et(e)))
    t=collections.defaultdict(lambda:1e-3)
    for it in range(6):
        c=collections.defaultdict(float);tot=collections.defaultdict(float)
        for G,E in P:
            G2=G+['NULL']
            for e in E:
                z=sum(t[(e,g)] for g in G2)
                for g in G2:
                    p=t[(e,g)]/z;c[(e,g)]+=p;tot[g]+=p
        t=collections.defaultdict(float,{k:v/tot[k[1]] for k,v in c.items()})
        print('iter',it,len(t))
    T={k:v for k,v in t.items() if v>=0.02}
    pickle.dump(T,open('/tmp/fix2/t.pkl','wb'));print(len(T))
