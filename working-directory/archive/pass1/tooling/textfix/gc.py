import json,collections,math,re,sys
L=collections.defaultdict(list)
for line in open('/tmp/dl/lxxup.tsv',encoding='utf-8'):
    r,_,t=line.rstrip('\n').partition('\t');b,cv=r.split(' ');c,v=cv.split(':')
    if t.strip(): L[b].append((f'{c}.{v}',t.strip()))
def align(G,E,maxk=40):
    gl=[len(re.sub(r'\s+',' ',x)) for _,x in G];el=[len(x) for _,x in E]
    r=sum(el)/sum(gl)
    n,m=len(G),len(E);INF=1e18
    D=[[INF]*(m+1) for _ in range(n+1)];B=[[None]*(m+1) for _ in range(n+1)];D[0][0]=0
    pg=[0];[pg.append(pg[-1]+x) for x in gl];pe=[0];[pe.append(pe[-1]+x) for x in el]
    def cost(a,b):
        if a==0 or b==0: return 9.0
        g=(pg[a[1]]-pg[a[0]])*r;e=pe[b[1]]-pe[b[0]]
        d=abs(g-e)/math.sqrt(max(g,1)*0.25*1+ (e*0.25))
        return d + 2.5*((a[1]-a[0]-1)+(b[1]-b[0]-1))
    moves=[(1,1),(1,0),(0,1),(2,1),(1,2)]+[(k,1) for k in range(3,maxk)]+[(1,k) for k in range(3,8)]
    for i in range(n+1):
        for j in range(m+1):
            if D[i][j]>=INF:continue
            for a,b in moves:
                ii,jj=i+a,j+b
                if ii>n or jj>m:continue
                c=D[i][j]+(cost((i,ii) if a else 0,(j,jj) if b else 0))
                if c<D[ii][jj]:D[ii][jj]=c;B[ii][jj]=(i,j)
    path=[];i,j=n,m
    while (i,j)!=(0,0):
        pi,pj=B[i][j];path.append(((pi,i),(pj,j)));i,j=pi,pj
    return path[::-1]
