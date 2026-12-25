"""Location/wording check only: for links to OT/apocrypha, find each Greek run quoted in note or argument that is
found neither in Luke (edition) nor in the Rahlfs LXX of the far book near the far chapter. Prints the misses."""
import json,re,sys,unicodedata as ud
sys.path.insert(0,'.'); import lk, lxx, review as R
def st(x): return re.sub(r'\s+',' ',''.join(c for c in ud.normalize('NFD',x) if not ud.combining(c)).lower().replace("'",'').replace('’','').replace('᾽',''))
LUKE=st(' '.join(lk.V.values()) if hasattr(lk,'V') else '')
L=json.load(open('links.json',encoding='utf-8'))
GR=re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff'’ ,·.;]*[\u0370-\u03ff\u1f00-\u1fff]")
cache={}
out={}
for l in L:
    fab=l['to'].split('.')[0]
    if fab not in R.LXXMAP: continue
    key,hd=R.LXXMAP[fab]
    if key not in cache: cache[key]=lxx.load(key)
    D=cache[key]
    ch=int(l['to'].split('.')[1]); chs={ch-1,ch,ch+1}
    txt=' '.join(' '.join(v) for k,v in D.items() if re.search(r' (\d+):',k) and int(re.search(r' (\d+):',k).group(1)) in chs)
    T=st(txt); miss=[]
    for g in GR.findall(l['note']+' '+l['argument']):
        parts=[p.strip() for p in re.split(r'[,·.;]| … |…',g) if len(p.strip().split())>=2]
        for p in parts:
            s=st(p)
            if s not in LUKE and s not in T: miss.append(p)
    if miss: out[l['id']]=miss
json.dump(out,open('lxxnotes.json','w'),ensure_ascii=False,indent=0)
print(len(out),'links with Greek runs not located')
