# Map Masoretic (Hebrew) verse numbers to English (ASV/KJV-tradition) verse numbers by aligning
# JPS 1917 (MT numbering) with ASV 1901 (English numbering), verse by verse, on shared vocabulary.
import json,re
J=json.load(open('/tmp/src/en/JPS.json'));A=json.load(open('/tmp/src/en/ASV.json'))
OT=['Gen','Exod','Lev','Num','Deut','Josh','Judg','Ruth','1Sam','2Sam','1Kgs','2Kgs','1Chr','2Chr','Ezra','Neh','Esth','Job','Ps','Prov','Eccl','Song','Isa','Jer','Lam','Ezek','Dan','Hos','Joel','Amos','Obad','Jonah','Mic','Nah','Hab','Zeph','Hag','Zech','Mal']
STOP=set('the and of to in that a he i is his for they be with not shall unto them it will thou thee thy him her was have my me all which are by from upon as but o were their your you this said so we ye our there when then had at out on or what who an us one into hath also no'.split())
toks=lambda s:set(w for w in re.findall(r"[a-z]+",s.lower()) if w not in STOP and len(w)>2)
flat=lambda book:[(c['chapter'],v['verse'],toks(v['text'])) for c in book['chapters'] for v in c['verses']]
sim=lambda a,b:len(a&b)/max(1,min(len(a),len(b))) if a and b else 0
out={}
def align(b,H,E,DEL):
    n,m=len(H),len(E);INF=-1e9;W=60
    dp=[[INF]*(m+1) for _ in range(n+1)];bk=[[None]*(m+1) for _ in range(n+1)];dp[0][0]=0
    for x in range(n+1):
        c=int(x*m/max(n,1));lo=max(0,c-W);hi=min(m,c+W)
        for y in range(lo,hi+1):
            cur=dp[x][y]
            if cur==INF: continue
            for dx,dy in((1,1),(1,2),(2,1),(1,0),(0,1)):
                X,Y=x+dx,y+dy
                if X>n or Y>m: continue
                if dx and dy:
                    s=sim(set().union(*[H[k][2] for k in range(x,X)]),set().union(*[E[k][2] for k in range(y,Y)]))-(0.15 if (dx,dy)!=(1,1) else 0)
                else: s=DEL
                if cur+s>dp[X][Y]: dp[X][Y]=cur+s;bk[X][Y]=(x,y)
    x,y=n,m
    while (x,y)!=(0,0):
        px,py=bk[x][y]
        for k in range(px,x):
            h=f'{b}.{H[k][0]}.{H[k][1]}'
            es=[f'{E[j][0]}.{E[j][1]}' for j in range(py,y)]
            if not es: out[h]=['%d.title'%H[k][0]] if b=='Ps' else []
            elif es!=[f'{H[k][0]}.{H[k][1]}']: out[h]=es
        x,y=px,py
JB={x['name']:x for x in J['books']}
for i,b in enumerate(OT):
    nm=A['books'][i]['name'];Hall=flat(JB[nm]);Eall=flat(A['books'][i])
    if b=='Ps':
        for c in range(1,151): align(b,[h for h in Hall if h[0]==c],[e for e in Eall if e[0]==c],-0.25)
    else: align(b,Hall,Eall,-0.6)
json.dump(out,open('/tmp/work/versemap_ot.json','w'))
print('differing:',len(out))
