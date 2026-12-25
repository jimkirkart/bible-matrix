import re,sys,unicodedata; sys.path.insert(0,'.'); import lk
from concepts_def import D
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',lk.norm(s).lower()) if not unicodedata.combining(c))
for cid,d in sorted(D.items()):
    w=d['words']
    # split into segments by ';' and words before refs
    for seg in re.split(r';',w):
        greek=re.findall(r'[\u0370-\u03ff\u1f00-\u1fff]+',seg)
        if not greek: 
            lastg=None
        else: lastg=greek
        refs=[];ch=None
        for m in re.finditer(r'(\d+)\.(\d+)(?:–(\d+))?|(?<![\.\d])(\d+)(?:–(\d+))?(?![\.\d])',seg):
            if m.group(1): ch=int(m.group(1)); a=int(m.group(2)); b=int(m.group(3) or a)
            elif ch: a=int(m.group(4)); b=int(m.group(5) or a)
            else: continue
            for v in range(a,b+1): refs.append(f"{ch}.{v}")
        if not lastg: continue
        stems=[strip(g)[:4] for g in lastg if len(g)>3]
        for r in refs:
            t=strip(lk.V.get(r,''))
            if not t: print(cid,'NOREF',r); continue
            if not any(s in t for s in stems): print(cid,r,stems[:3])
