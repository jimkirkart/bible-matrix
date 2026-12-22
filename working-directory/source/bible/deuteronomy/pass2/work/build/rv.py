import re
import sys,json
sys.path.insert(0,'/mnt/project-files/matrix/pass2/prep/tools'); import p2
OUT='/mnt/project-files/matrix/pass2/work/Deut/review.jsonl'
bad=[]
SWF={'Deut':'05.Deuteronomium.txt','Gen':'01.Genesis.txt','Exod':'02.Exodus.txt'}
def swv(book,c,v):
    w=[]
    for line in open('/mnt/project-files/matrix/pass2/prep/swete/'+SWF[book]):
        p=line.split()
        if len(p)>1 and p[0].split('.')[-2:]==[c,v]: w.append(p[1])
    return ' '.join(w)
def vt(ref):
    if ref.startswith('LXX.'):
        _,b,c,v=ref.split('.'); return swv(b,c,v)
    b,v=ref.split('.',1)
    if '-' in v:
        a,c=v.split('-'); return ' '.join(t for _,t in p2.rng(b,a,c))
    return dict(p2.edition(b)).get(v,'')
def ck(ref,q):
    if not q or not ref: return True
    for part in re.split(r' (?:…|\.\.\.) ', q):
        if p2.norm(part.strip()) not in p2.norm(vt(ref)): return False
    return True
def R(pid,reading,diffs=(),rels=(),opens=()):
    out={"id":pid,"reading":reading,"differences":[{"field":f,"note":n} for f,n in diffs],"relations":[],"openNotes":[{"n":i+1,"note":o,"status":"open"} for i,o in enumerate(opens)]}
    for r in rels:
        other,direc,read,judg,hr,hq,tr,tq,mx,note=r
        if not ck(hr,hq): bad.append((pid,'here',hr,hq))
        if not ck(tr,tq): bad.append((pid,'there',tr,tq))
        out["relations"].append({"other":other,"direction":direc,"read":read,"judgement":judg,"quotes":{"here":hq,"there":tq},"refs":{"here":hr,"there":tr},"matrix":mx,"note":note})
    return out
def write(recs):
    if bad:
        print("QUOTE FAILURES:"); [print(b) for b in bad]; return False
    with open(OUT,'a') as f:
        for r in recs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print("wrote",len(recs)); return True
