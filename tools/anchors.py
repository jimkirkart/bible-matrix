"""Verse anchors for the reading view's link lines. For each link "citing>cited" it gives [citing verse, cited verse].
Each end is anchored at the verse the analyst's note names inside that passage, in any of the
forms the notes use ("Luke.17.19", "Luke 17:19", "LXX Dan 2.44", "1 John 2.3"). Where the note names no verse inside the
passage, the cited end falls back to the link's recorded ref (if inside the cited passage), then to a verse the link's
argument names; the citing end falls back to the argument; otherwise the passage start (empty). The link data itself is not changed.
Writes data/anchors.json (and the offline wrapper data/anchors.js when a second path is given)."""
import json,re,sys,os
src=sys.argv[1];A={}
CORP=('torah','fp','lp','wr','nt','dc')
E={}
for c in CORP:
    f=os.path.join(src,'data',c+'.json')
    if os.path.exists(f):
        for e in json.load(open(f)):E[e['id']]=e
BOOKS={e['id'].split('.')[0] for e in E.values()}
NORM={re.sub(r'[\s.]','',b).lower():b for b in BOOKS}
ALIAS={'psalm':'Ps','psalms':'Ps','pss':'Ps','song':'Song','sos':'Song','eccles':'Eccl','qoh':'Eccl','phil':'Phil','jas':'Jas','jn':'John','mt':'Matt','mk':'Mark','lk':'Luke'}
def book(tok):
    t=re.sub(r'[\s.]','',tok).lower()
    return NORM.get(t) or ALIAS.get(t)
def vnum(v):return int(re.sub(r'\D','',v) or 0)
def rng(e):
    b,c1,v1=e['ref'].split('.')[:3];_,c2,v2=(e.get('end') or e['ref']).split('.')[:3]
    return b,(int(c1),vnum(v1)),(int(c2),vnum(v2))
REF=re.compile(r'(?<![A-Za-z0-9])([1-4]\s?)?([A-Z][a-z]+)\.?\s?(\d+)[.:](\d+)')
def refs(s):
    out=[]
    for m in REF.finditer(s or ''):
        b=book((m[1] or '')+m[2])
        if b:out.append((b,int(m[3]),int(m[4])))
    return out
def pick(rs,r):
    b,lo,hi=r
    for bb,c,v in rs:
        if bb==b and lo<=(c,v)<=hi:return f'{c}.{v}'
    return ''
def key(r):
    p=r.split('.');return p[1]+'.'+re.sub(r'\D','',p[2]) if len(p)>=3 else ''
for e in E.values():
    re_=rng(e)
    for l in e.get('links') or []:
        rs=refs(l.get('note'));ra=refs(l.get('argument'))
        cite=pick(rs,re_) or pick(ra,re_)
        for t in l.get('to') or []:
            tgt=E.get(t);cited=''
            if tgt:
                tr=rng(tgt);cited=pick(rs,tr)
                if not cited and l.get('ref'):
                    k=key(l['ref'])
                    if k and tr[0]==l['ref'].split('.')[0]:
                        c,v=map(int,k.split('.'))
                        if tr[1]<=(c,v)<=tr[2]:cited=k
                if not cited:cited=pick(ra,tr)
            A[e['id']+'>'+t]=[cite,cited]
s=json.dumps(A,separators=(',',':'))
open(os.path.join(src,'data','anchors.json'),'w').write(s)
if len(sys.argv)>2:open(os.path.join(sys.argv[2],'data','anchors.js'),'w').write('window.__D["data/anchors.json"]='+json.dumps(s)+';')
print(len(A),'links',len(s),'bytes')
