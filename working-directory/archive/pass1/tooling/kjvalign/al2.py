import math,re,unicodedata
TR={'α':'a','β':'b','γ':'g','δ':'d','ε':'e','ζ':'z','η':'e','θ':'th','ι':'i','κ':'c','λ':'l','μ':'m','ν':'n','ξ':'x','ο':'o','π':'p','ρ':'r','σ':'s','ς':'s','τ':'t','υ':'u','φ':'ph','χ':'ch','ψ':'ps','ω':'o'}
STOP=set('and the for but then now when he she it they his her o lord god thou thy ye i my so as if let who what which this that these those there in of to with by from be not all also therefore wherefore behold moreover howbeit yea after before neither nor or king israel'.split())
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
def skel(w):
    w=w.lower();w=w.replace('k','c').replace('y','u').replace('j','i').replace('v','u').replace('ph','f').replace('th','t').replace('ch','c')
    c=re.sub(r'[aeiouh]','',w);return c[:3] if len(c)>=3 else None
def gnames(t):
    out=set()
    for w in re.findall(r'\w+',t):
        w0=strip(w)
        if w0[:1].isupper() and len(w0)>2:
            s=skel(''.join(TR.get(c,c) for c in w0.lower()))
            if s: out.add(s)
    return out
def enames(t):
    out=set();ws=re.findall(r"[A-Za-z]+",t)
    for i,w in enumerate(ws):
        if w[0].isupper() and w.lower() not in STOP and len(w)>2 and w.upper()!=w:
            s=skel(w)
            if s: out.add(s)
    return out
def align(G,E,idb=1.2,nb=1.0,pen=2.5):
    gl=[len(re.sub(r'\s+',' ',x)) for _,x in G];el=[len(x) for _,x in E]
    r=sum(el)/max(1,sum(gl));n,m=len(G),len(E);INF=1e18
    gn=[gnames(x) for _,x in G];en=[enames(x) for _,x in E]
    gk=[k for k,_ in G];ek=[k for k,_ in E]
    pg=[0];[pg.append(pg[-1]+x) for x in gl];pe=[0];[pe.append(pe[-1]+x) for x in el]
    def cost(a,b):
        if a==0 or b==0: return 9.0
        g=(pg[a[1]]-pg[a[0]])*r;e=pe[b[1]]-pe[b[0]]
        d=abs(g-e)/math.sqrt(max(g,1)*0.25+e*0.25)+pen*((a[1]-a[0]-1)+(b[1]-b[0]-1))
        gs=set().union(*gn[a[0]:a[1]]);es=set().union(*en[b[0]:b[1]])
        d-=nb*min(3,len(gs&es))
        if set(re.sub(r'[a-z]$','',k) for k in gk[a[0]:a[1]]) & set(ek[b[0]:b[1]]): d-=idb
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
