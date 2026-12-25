# Location and checking helpers only (no meaning is found by script).
import re, json, unicodedata, sys
BASE='/home/user/analysts/luke/working-directory/source/bible/luke/'
MARKS=re.compile('[⸀⸁⸂⸃⸄⸅\\[\\]]')
def norm(s):
    s=unicodedata.normalize('NFC',s)
    s=MARKS.sub('',s).replace('\u2019',"'").replace('ʼ',"'")
    return re.sub(r'\s+',' ',s).strip()
V={}
for line in open(BASE+'pass2/prep/edition/Luke.tsv',encoding='utf-8'):
    if '\t' in line:
        r,t=line.rstrip('\n').split('\t',1); V[r]=norm(t)
def key(r):
    c,v=r.split('.'); return (int(c),int(v))
P=[]
for line in open(BASE+'pass3/prep/matrix.md',encoding='utf-8'):
    m=re.match(r'### (Luke\.\S+) · (\d+)\.(\d+)–(\d+)\.(\d+)',line)
    if m: P.append((m.group(1),(int(m.group(2)),int(m.group(3))),(int(m.group(4)),int(m.group(5)))))
def passage(ref):
    ref=ref.split('a')[0].split('b')[0] if re.match(r'^\d+\.\d+[ab]$',ref) else ref
    k=key(ref)
    for pid,a,b in P:
        if a<=k<=b: return pid
    return None
def strip_acc(s):
    return ''.join(ch for ch in unicodedata.normalize('NFD',s) if unicodedata.category(ch)!='Mn').lower()
def check(ref,span):
    """True if every word of span occurs in order in the verse (span may be broken by other words: use ' … ')."""
    t=norm(V.get(ref,''))
    parts=[norm(p) for p in re.split(r'\s*…\s*',span) if p.strip()]
    pos=0
    for p in parts:
        i=t.find(p,pos)
        if i<0:
            i=strip_acc(t).find(strip_acc(p),pos)
            if i<0: return False
        pos=i+len(p)
    return True
def find(word):
    """Location only: refs whose text contains the string (accent-insensitive)."""
    w=strip_acc(word)
    return [r for r in sorted(V,key=key) if w in strip_acc(V[r])]
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='find':
        for r in find(sys.argv[2]): print(r, passage(r), V[r] if len(sys.argv)>3 else '')
    elif cmd=='verse':
        for r in sys.argv[2:]: print(r, V.get(r))
    elif cmd=='pid':
        for r in sys.argv[2:]: print(r, passage(r))
