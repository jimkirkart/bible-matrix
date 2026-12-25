"""Location only: print LXX (Rahlfs, CCAT lxxmorph) verses in Unicode Greek.
usage: python3 lxx.py FILEKEY 'Gen 31:30' ['Gen 31:31' ...]   (FILEKEY = part of file name, e.g. 01.Gen.1)"""
import sys,unicodedata,os,re,glob
D='/mnt/project-files/sources/ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxmorph/'
L=dict(zip("ABGDEZHQIKLMNCOPRSTUFXYW","αβγδεζηθικλμνξοπρστυφχψω"))
M={')':'\u0313','(':'\u0314','/':'\u0301','\\':'\u0300','=':'\u0342','|':'\u0345','+':'\u0308'}
def conv(w):
    out=[];cap=False;pend=[]
    i=0
    for ch in w:
        if ch=='*': cap=True; continue
        if ch in L:
            c=L[ch]; out.append(c.upper() if cap else c); cap=False
        elif ch in M: out.append(M[ch])
        else: out.append(ch)
    s=''.join(out)
    s=re.sub(r'σ(?=$|[^\w\u0300-\u036f])','ς',s)
    return unicodedata.normalize('NFC',s)
def load(key):
    fs=[f for f in os.listdir(D) if key in f]
    V={};cur=None
    for f in sorted(fs):
        for line in open(D+f,encoding='latin-1'):
            line=line.rstrip('\n')
            if not line.strip(): continue
            if not line.startswith(' ') and re.match(r'^\S+ \d+:\d+',line) and len(line.split())==2:
                cur=line.strip(); V[cur]=[]; continue
            if cur: V[cur].append(conv(line.split()[0]))
    return V
if __name__=='__main__':
    V=load(sys.argv[1])
    for r in sys.argv[2:]:
        print(r, ' '.join(V.get(r,['<not found>'])))
