import sys;sys.path.insert(0,'/tmp/fix2')
import math,re,pickle,collections
from al2 import gnames,enames
from m1 import gt,et
T=pickle.load(open('/tmp/fix2/t.pkl','rb'))
TE=collections.defaultdict(set)
for (e,g),v in T.items():
    if v>=0.03: TE[e].add(g)
def lex(gs,es):
    if not es: return 0.3
    return sum(1 for e in es if TE.get(e) and TE[e]&gs)/len(es)
def align(G,E,idb=1.0,nb=1.0,pen=2.5,L=5.0):
    gl=[len(re.sub(r'\s+',' ',x)) for _,x in G];el=[len(x) for _,x in E]
    r=sum(el)/max(1,sum(gl));n,m=len(G),len(E);INF=1e18
    gn=[gnames(x) for _,x in G];en=[enames(x) for _,x in E]
    gw=[set(gt(x)) for _,x in G];ew=[et(x) for _,x in E]
    gk=[k for k,_ in G];ek=[k for k,_ in E]
    pg=[0];[pg.append(pg[-1]+x) for x in gl];pe=[0];[pe.append(pe[-1]+x) for x in el]
    def cost(a,b):
        if a==0 or b==0: return 9.0
        g=(pg[a[1]]-pg[a[0]])*r;e=pe[b[1]]-pe[b[0]]
        d=abs(g-e)/math.sqrt(max(g,1)*0.25+e*0.25)+pen*((a[1]-a[0]-1)+(b[1]-b[0]-1))
        gs=set().union(*gn[a[0]:a[1]]);es=set().union(*en[b[0]:b[1]])
        d-=nb*min(3,len(gs&es))
        if set(re.sub(r'[a-z]$','',k) for k in gk[a[0]:a[1]]) & set(ek[b[0]:b[1]]): d-=idb
        GW=set().union(*gw[a[0]:a[1]]);EW=[w for j in range(b[0],b[1]) for w in ew[j]]
        d-=L*lex(GW,EW)*((a[1]-a[0])+(b[1]-b[0]))/2
        return d
    moves=[(1,1),(1,0),(0,1),(2,1),(1,2)]+[(k,1) for k in range(3,40)]+[(1,k) for k in range(3,8)]
    D=[[INF]*(m+1) for _ in range(n+1)];B=[[None]*(m+1) for _ in range(n+1)];D[0][0]=0
    for i in range(n+1):
        for j in range(m+1):
            if D[i][j]>=INF:continue
            for a,b in moves:
                ii,jj=i+a,j+b
                if ii>n or jj>m:continue
                c=D[i][j]+cost((i,ii) if a else 0,(j,jj) if b else 0)
                if c<D[ii][jj]:D[ii][jj]=c;B[ii][jj]=(i,j)
    path=[];i,j=n,m
    while (i,j)!=(0,0):
        pi,pj=B[i][j];path.append(((pi,i),(pj,j)));i,j=pi,pj
    return path[::-1]
