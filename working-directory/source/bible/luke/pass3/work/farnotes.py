"""Wording check only: for each link, Hebrew runs (OT) and Greek runs (NT far ends) quoted in note/argument that are found
neither in Luke nor in the far book's text (chapters c-1..c+1). Prints misses. Hebrew compared without points; maqaf as space."""
import json,re,sys,unicodedata as ud
sys.path.insert(0,'.'); import lk, far
def st(x):
    x=far.norm(x).replace('\u05be',' ').replace('־',' ')
    x=''.join(c for c in ud.normalize('NFD',x) if not ud.combining(c) and not ('\u0591'<=c<='\u05c7' and c not in '\u05be'))
    return re.sub(r'\s+',' ',x.lower().replace("'",'').replace('’','').replace('/',' ')).strip()
LUKE=st(' '.join(lk.V.values()))
L=json.load(open('links.json',encoding='utf-8'))
HE=re.compile(r"[\u05d0-\u05ea][\u0591-\u05f4 \u05be/]*[\u05d0-\u05ea\u05b0-\u05c7]")
GR=re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff'’ ]*[\u0370-\u03ff\u1f00-\u1fff]")
out={}
for l in L:
    fab=l['to'].split('.')[0]
    if fab not in far.M: continue
    V,G,U=far.load(fab); ch=int(l['to'].split('.')[1])
    T=st(' '.join(v for k,v in V.items() if abs(int(k.split('.')[0])-ch)<=1))
    nt=fab in ('Matt','Mark','Luke','John','Acts','1Pet','1Thess')
    pat=GR if nt else HE
    miss=[]
    for g in pat.findall(l['note']+' '+l['argument']):
        if len(g.split())<2: continue
        s=st(g)
        if s not in LUKE and s not in T: miss.append(g)
    if miss: out[l['id']]=miss
json.dump(out,open('farnotes.json','w'),ensure_ascii=False,indent=0)
print(len(out))
