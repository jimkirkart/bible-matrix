"""Location only. far.py REF [REF..]  REF like Matt.8.5 or Matt.8.5-13 ; --gloss shows English line for OT; --unit prints whole Pass 2 passage."""
import sys,re,os,unicodedata
B='/home/user/bible-matrix/working-directory/source/bible/'
M={}
for d in os.listdir(B):
    f=B+d+'/pass3/prep/text.md'
    if os.path.exists(f):
        ab=open(f,encoding='utf-8').readline().strip().replace('# ','').split(':')[0]; M[ab]=f
C={}
def load(ab):
    if ab in C: return C[ab]
    V={};G={};U={};cur=None;last=None
    for line in open(M[ab],encoding='utf-8'):
        line=line.rstrip('\n')
        m=re.match(r'^▶ (\S+) \((\S+)\)',line)
        if m: cur=m.group(1); continue
        m=re.match(r'^(\d+\.\d+) (.*)$',line)
        if m: V[m.group(1)]=m.group(2); U[m.group(1)]=cur; last=m.group(1); continue
        if line.startswith('   = ') and last: G[last]=line[5:]
    C[ab]=(V,G,U); return C[ab]
def norm(s): return re.sub(r'[⸀⸁⸂⸃⸄⸅\[\]]','',s).replace('’',"'")
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',norm(s)) if not unicodedata.combining(c)).lower()
def verses(ref):
    ab,rest=ref.split('.',1)
    m=re.match(r'(\d+)\.(\d+)(?:-(\d+))?$',rest)
    c,a,b=m.group(1),int(m.group(2)),int(m.group(3) or m.group(2))
    V,G,U=load(ab)
    return [(f"{c}.{v}",V.get(f"{c}.{v}"),G.get(f"{c}.{v}"),U.get(f"{c}.{v}")) for v in range(a,b+1)]
def has(ab,ref,span):
    V,G,U=load(ab); t=V.get(ref)
    if t is None: return None
    t=norm(t); 
    if span in t: return 'exact'
    if strip(span) in strip(t): return 'accents'
    parts=[p for p in re.split(r'\s*…\s*|\s*\.\.\.\s*',span) if p]
    if parts and all(strip(p) in strip(t) for p in parts): return 'parts'
    return False
if __name__=='__main__':
    gl='--gloss' in sys.argv; un='--unit' in sys.argv
    for r in [a for a in sys.argv[1:] if not a.startswith('--')]:
        ab=r.split('.')[0]
        if un:
            V,G,U=load(ab); u=U.get(r.split('.',1)[1].split('-')[0])
            vs=[k for k in V if U[k]==u]; print('##',ab,u)
            for k in vs: print(' ',k,norm(V[k])); 
            continue
        for k,t,g,u in verses(r):
            print(ab,k,'['+str(u)+']',norm(t) if t else '<none>')
            if gl and g: print('    =',g)
