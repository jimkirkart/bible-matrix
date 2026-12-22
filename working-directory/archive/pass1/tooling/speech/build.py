# Build data/speech/<Book>.json: per verse, [[start,end,type],...] character ranges of quoted speech in the
# displayed English text. Sources: Clear Bible "MACULA Quotation and Speaker Data" (CC BY 4.0) consensus
# ("clear") quotation word ranges + FCBH/Glyssen speakers (MIT). English boundaries: the English text's own
# quotation marks where present (JPS 1917); otherwise speech-introduction cues ("said", "saith", ...)
# located nearest the original-language quotation boundary. Anything not matched stays uncoloured.
import json,re,sys,os,collections
sys.path.insert(0,os.path.dirname(__file__))
from classify import classify,load_max
DL,TXT,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
BOOKS='Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split()
maxsp=load_max(f'{DL}/character_detail.semantic_data.tsv')
sp=json.load(open(f'{DL}/sp.json'))
# word id -> (depth, type)
wsp={}
for key,v in sp.items():
    t=classify(v['SpeakerInstance']['DefaultCharacterId'],maxsp)
    for p in v['Projections']:
        for w in p['Words']:
            d=p['Depth']
            if w['Id'] not in wsp or d<wsp[w['Id']][0]: wsp[w['Id']]=(d,t)
# verse -> list of (wordid, depth)
VW=collections.defaultdict(list)
for line in open(f'{DL}/alignment-quotations-clear.tsv'):
    f=line.rstrip('\n').split('\t')
    if len(f)<5 or not f[0].isdigit():continue
    i=f[1];b=int(i[0:2]);c=int(i[2:5]);vv=int(i[5:8])
    VW[(b,c,vv)].append((f[2],int(re.search(r'!(\d+)',f[3]).group(1))))
def runs(words):
    """contiguous quoted runs: (startfrac,endfrac,type,starts_verse,ends_verse)"""
    if not words:return []
    N=max(k for _,k in words);out=[];cur=None
    for wid,k in words:
        q=wid in wsp and wsp[wid][0]>=2
        if q:
            t=wsp[wid][1]
            if cur and cur[2]==t and cur[1]>=k-2: cur[1]=k
            else:
                if cur: out.append(cur)
                cur=[k,k,t]
    if cur: out.append(cur)
    return [((s0-1)/N,e/N,t,s0==1,e==N) for s0,e,t in out]
SPEECH=r"(said|saith|say|says|saying|spake|spoke|spoken|answered|answering|cried|crying|called|commanded|asked|wrote|written|sware|swear|prayed|replied|told|declared|proclaimed|thus|quoth|sang|sung|shouted|charged|vowed|blessed|cursed|besought|rebuked|calling|asking|testified|exclaimed|lifted up (his|her|their) voice)"
SP_RE=re.compile(r"\b"+SPEECH+r"\b",re.I)
def bounds(s):
    """candidate boundaries: (pos_after_punct, prev_clause, next_clause)"""
    out=[]
    for m in re.finditer(r"[,:;.?!]\s+",s):
        p=m.end();prev=s[max(0,s.rfind(',',0,m.start())+1,s.rfind(';',0,m.start())+1,s.rfind('.',0,m.start())+1,s.rfind(':',0,m.start())+1):m.start()]
        nx=re.split(r"[,:;.?!]",s[p:],maxsplit=1)[0]
        out.append((m.start()+1,p,prev,nx))
    return out
def cue_segments(s,rs):
    L=len(s);base=0
    if s.startswith('['):
        j=s.find(']');base=j+2 if j>=0 else 0
    if base>=L:return []
    B=bounds(s);segs=[]
    for fs,fe,t,s0,e1 in rs:
        if t is None:continue
        if s0: a=base
        else:
            lo=segs[-1][1] if segs else 0
            c=[(abs(p-(base+fs*(L-base))),p) for (_,p,prev,nx) in B if p>=lo and SP_RE.search(prev) and ((nx.lstrip()[:1].isupper()) or re.match(r'\s*(saith|said|says)\b',prev))]
            if not c: continue
            a=min(c)[1]
        if e1: z=L
        else:
            c=[(abs(e-(base+fe*(L-base))),e) for (e,p,prev,nx) in B if e>a and SP_RE.search(nx)]
            if not c:
                c=[(abs(e-(base+fe*(L-base))),e) for (e,p,prev,nx) in B if e>a and s[e-1] in '.?!;']
            if not c: continue
            z=min(c)[1]
        if z-a>1 and (not segs or a>=segs[-1][1]): segs.append([a,z,t])
    return segs
def quote_scan(verses):
    """JPS single-quote scan across a book; returns {key:[(a,z)]} with quote marks included"""
    res={};inq=False
    for k,s in verses:
        segs=[];a=0 if inq else None
        for m in re.finditer("'",s):
            i=m.start();pv=s[i-1] if i else ' ';nx=s[i+1] if i+1<len(s) else ' '
            if pv.isalpha() and nx.isalpha(): continue          # thy father's
            if not inq and (pv in ' (:;,—-"' or i==0) and (nx.isalpha() or nx in '"'):
                inq=True;a=i
            elif inq and (nx in ' ,.;:?!)—-"' or i+1==len(s)) and not pv==' ' and not (pv.isalpha() and re.match(r" [a-z]",s[i+1:i+3] or '')):
                inq=False;segs.append((a,i+1));a=None
        if inq and a is not None: segs.append((a,len(s)))
        res[k]=segs
    return res

# --- verse-level speaker lists from Glyssen CharacterVerse (English versification) ---
USFM='GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
CV=collections.defaultdict(list)
KEEP={'Normal','Dialogue','Implicit','Quotation','Hypothetical',''}
for line in open(f'{DL}/cv.txt'):
    f=line.rstrip('\n').split('\t')
    if len(f)<7 or f[0].startswith('#') or f[0] not in USFM or f[6] not in KEEP: continue
    try: c=int(f[1])
    except ValueError: continue
    vs=f[2].split('-')
    try: v0=int(vs[0]);v1=int(vs[-1])
    except ValueError: continue
    t=classify(f[3],maxsp)
    if t is None: continue
    for v in range(v0,v1+1): CV[(f[0],c,v)].append((f[3],t,f[5]))
VM=json.load(open(sys.argv[4])) if len(sys.argv)>4 else {}
def names(cid,alias):
    if cid=='God': return ['LORD','God','Lord GOD','Almighty','Lord']
    if cid=='Jesus': return ['Jesus','Lord']
    out=[]
    for part in re.split(r'[,()]',cid+','+(alias or '')):
        p=part.strip()
        if not p or p[0].isdigit(): continue
        out.append(p if not p[0].isupper() else p.split()[0])
    return [n for n in out if n not in ('king','the','son','old','young','1st','2nd','3rd')]
def cands(bk,bi,c,v):
    keys=[(c,v)]
    if bi<=39:
        m=VM.get(f'{bk}.{c}.{v}')
        if m is not None: keys=[tuple(int(x) if x.isdigit() else 0 for x in e.split('.')) for e in m]
    out=[]
    for kc,kv in keys:
        for x in CV.get((USFM[bi-1],kc,kv),[]):
            if x[0] not in [y[0] for y in out]: out.append(x)
    return out
def resolve(s,segs,cs,prev):
    if not cs: return [x for x in segs if x[2]]
    types={t for _,t,_ in cs}
    if len(types)==1:
        t=types.pop(); return [[a,z,t] for a,z,_ in segs]
    def find(span):
        best=None
        for cid,t,al in cs:
            for n in names(cid,al):
                m=re.search(r'\b'+re.escape(n)+r'\b',span,0 if n[0].isupper() else re.I)
                if m:
                    sc=m.start()+(1000 if n=='Lord' else 0)
                    if best is None or sc<best[0]: best=(sc,cid)
        return best[1] if best else None
    who=[None]*len(segs);pe=0
    for i,(a,z,_) in enumerate(segs):
        span=s[pe:a]
        for vm in reversed(list(SP_RE.finditer(span))):
            vend=vm.start();cut=max(span.rfind(ch,0,vend) for ch in '.;:?!')+1
            who[i]=find(span[cut:vend])
            if who[i]: break
        if not who[i] and i==0 and not span.strip(' [') and prev in [x[0] for x in cs]: who[i]=prev
        if not who[i]:
            nxt=s[z:segs[i+1][0] if i+1<len(segs) else len(s)]
            m=re.match(r"[\s,;:.?!'\"]*(saith|said|says)\b(.{0,40})",nxt)
            if m: who[i]=find(m.group(2))
        pe=z
    ids=[x[0] for x in cs]
    if len(ids)==2:
        for i in range(len(segs)):
            if who[i] is None:
                nb=[who[j] for j in (i-1,i+1) if 0<=j<len(segs) and who[j]]
                if nb and all(n==nb[0] for n in nb): who[i]=ids[1] if nb[0]==ids[0] else ids[0]
    T={x[0]:x[1] for x in cs}
    out=[[a,z,T[w]] for (a,z,_),w in zip(segs,who) if w]
    if len(segs)==1 and not who[0] and segs[0][2] in types: out=[segs[0]]   # single quotation: Clear's own speaker
    return out

os.makedirs(OUT,exist_ok=True);stat=collections.Counter()
for bi,bk in enumerate(BOOKS,1):
    try: T=json.load(open(f'{TXT}/{bk}.json'))
    except FileNotFoundError: continue
    keys=sorted(T,key=lambda k:tuple(int(x) if x.isdigit() else 0 for x in k.split('.')))
    verses=[(k,T[k][1] or '') for k in keys]
    Q=quote_scan(verses) if bi<=39 else {}
    out={};prevc=None
    for k,s in verses:
        try:c,v=map(int,k.split('.'))
        except ValueError: continue
        rs=runs(VW.get((bi,c,v),[]))
        q=Q.get(k) or []
        if not rs and not q: stat['verse_noquote']+=1;continue
        if q:
            segs=[]
            rsp=[r for r in rs if r[2]]
            for qi,(a,z) in enumerate(q):
                L=len(s) or 1
                if len(rsp)==len(q): segs.append([a,z,rsp[qi][2]]);stat['jps_quote']+=1;continue;mid=(a+z)/2/L
                # speaker: run overlapping most in relative position
                if not rs: segs.append([a,z,None]);continue
                best=max(rs,key=lambda r:min(r[1],z/L)-max(r[0],a/L))
                ov=min(best[1],z/L)-max(best[0],a/L)
                segs.append([a,z,best[2] if ov>0 else None]);stat['jps_quote']+=1
            if segs:   # Clear quotations that the JPS leaves unmarked (e.g. prophetic speech): add by speech cues
                L=len(s) or 1
                free=[r for r in rs if r[2] and not any(min(r[1],z/L)>max(r[0],a/L) for a,z,_ in segs)]
                for x in cue_segments(s,free):
                    if not any(x[0]<z and a<x[1] for a,z,_ in segs): segs.append(x)
                segs.sort()
        else:
            segs=cue_segments(s,rs);stat['cue_seg']+=len(segs);stat['cue_runs']+=len([r for r in rs if r[2]])
        cs=cands(bk,bi,c,v);n0=len(segs)
        segs=resolve(s,segs,cs,prevc);stat['dropped_unresolved']+=n0-len(segs)
        if segs:
            out[k]=segs;inv={x[1]:x[0] for x in cs};prevc=None
            # remember last speaker (by type) for continuation
            last=segs[-1][2];m=[x[0] for x in cs if x[1]==last];prevc=m[0] if len(m)==1 else None
    json.dump(out,open(f'{OUT}/{bk}.json','w'),separators=(',',':'))
print(dict(stat))
