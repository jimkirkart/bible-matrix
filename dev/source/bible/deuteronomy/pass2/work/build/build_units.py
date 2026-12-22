import json,sys,importlib
sys.path.insert(0,'/mnt/project-files/matrix/pass2/prep/tools'); import p2
sys.path.insert(0,'.')
P=[]
for m in 'abcdefg': P+=importlib.import_module('units_'+m).P
from sections import S
from structures import T
def first_words(ref,n=4):
    t=dict(p2.edition('Deut'))[ref]; return ' '.join(t.split()[:n])
refs=[r for r,_ in p2.edition('Deut')]
passages=[]
for i,(rg,p1,ch,pt,rs) in enumerate(P):
    a,b=rg.split('-')
    # boundary: words where the next passage begins
    if i+1<len(P):
        na=P[i+1][0].split('-')[0]
        if na==a: bw="(same verse) 'לֹא־תְבַשֵּׁל גְּדִי' begins the next saying" if rg=="14.21-14.21" and p1==["14.21a"] else ""
        else: bw=first_words(na)
    else: bw="(end of the book)"
    passages.append({"range":rg,"point":pt,"boundaryWording":bw,"pass1":["Deut."+x for x in p1],"change":ch,"reason":rs})
# 14.21b boundary
for p in passages:
    if p["pass1"]==["Deut.14.21b"]: p["boundaryWording"]=first_words("14.22")
secs=[]
for (sid,rg,par,bw,spk,intent,rel) in S:
    for k,v in intent.items():
        if not v["statement"]:
            v["statement"]="The section's wording states no intent toward this level beyond that recorded for its parent section; none is added."
            v["basis"]="stated"; v["evidence"]="no separate statement in the text"
    secs.append({"id":sid,"range":rg,"parent":par,"boundaryWording":bw,"speakers":spk,"intent":intent,"relations":rel})
structs=[{"kind":k,"passages":ps,"points":[{"ref":"Deut."+r,"wording":w} for r,w in pts],"status":st,"note":nt} for k,ps,pts,st,nt in T]
# check quotes
bad=[]
for s in structs:
    for pt in s["points"]:
        t=dict(p2.edition('Deut'))[pt["ref"][5:]]
        if p2.norm(pt["wording"]) not in p2.norm(t): bad.append(pt)
print("bad struct quotes",bad)
# coverage check
cov=[]
for p in passages:
    a,b=p["range"].split('-'); ia,ib=refs.index(a),refs.index(b); cov+=refs[ia:ib+1]
missing=[r for r in refs if r not in cov]; print("missing",missing)
allp1=[l.split()[0] for l in open('p1ids.txt')]
used=set(x for p in passages for x in p["pass1"]); print("unused p1",[x for x in allp1 if x not in used])
print("passages",len(passages), "joins",sum(1 for p in passages if p['change']=='join'),"splits",sum(1 for p in passages if p['change']=='split'))
json.dump({"book":"Deut","date":"2026-12-15","passages":passages,"sections":secs,"structures":structs},open('../units.json','w'),ensure_ascii=False,indent=1)
