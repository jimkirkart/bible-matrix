# Pass 2 preparation: candidate links (pointers only; analysts judge every one).
import json,re,os,collections,unicodedata,itertools
P='/mnt/project-files/matrix/pass2/prep'; BASE='/mnt/project-files/matrix/pass2/base/data'; SW='/home/user/p2src/lxx-swete/data'
ix=json.load(open(BASE+'/index.json')); corp={c['key']:c['books'] for c in ix['corpora']}
order=[b for c in ix['corpora'] for b in c['books']]
OT=sum([corp[k] for k in ('torah','fp','lp','wr')],[]); NT=corp['nt']; DC=corp['dc']
# verse -> passage id
v2p={}; existing=set()
def vkey(r):
    b,c,v=r.split('.'); return b,int(c) if c.isdigit() else c, v
for k in ('torah','fp','lp','wr','nt','dc'):
    for e in json.load(open(f'{BASE}/{k}.json')):
        b=e['id'].split('.')[0]; s=e['ref'].split('.'); en=e.get('end') or e['ref']; t=en.split('.')
        for l in e.get('links',[]) or []:
            if isinstance(l,dict) and l.get('ref'): existing.add((e['id'],l['ref']))
        try:
            c0,v0,c1,v1=int(s[1]),int(re.sub(r'\D','',s[2]) or 0),int(t[1]),int(re.sub(r'\D','',t[2]) or 0)
        except: v2p.setdefault(e['ref'].split('.',1)[1],None); continue
        for c in range(c0,c1+1):
            for v in range(v0 if c==c0 else 1, (v1 if c==c1 else 200)+1):
                v2p.setdefault(f'{b}.{c}.{v}',e['id'])
def pid(b,ref): return v2p.get(f'{b}.{ref}')
def words(b):
    out=collections.defaultdict(list); p=f'{P}/words/{b}.tsv'
    if not os.path.exists(p): return out
    for l in open(p):
        r=l.rstrip('\n').split('\t')
        if len(r)<5 or r[1]=='q': continue
        ref,_,f,lem,m=r
        if b in OT:
            parts=[x for x in lem.split('/') if re.search(r'\d',x)]
            mm=m[1:].split('/') if m else []
            for x in parts: out[ref].append('H'+re.sub(r'\s','',x))
        else:
            if lem!='?': out[ref].append('G'+lem)
    return out
W={b:words(b) for b in OT+NT+DC}
# content filter: frequency
freq=collections.Counter(); bookset=collections.defaultdict(set)
for b,d in W.items():
    for ref,ls in d.items():
        for x in set(ls): freq[x]+=1; bookset[x].add(b)
cand=collections.defaultdict(list)
def add(b1,r1,b2,r2,src,ev):
    a=pid(b1,r1); z=pid(b2,r2)
    if not a or not z or a==z: return
    # later -> earlier by canonical layer order used in the matrix
    cand[b1].append({'from':a,'fromVerse':f'{b1}.{r1}','to':z,'toVerse':f'{b2}.{r2}','source':src,'evidence':ev,'existing':(a,z) in existing or (z,a) in existing})
    cand[b2].append({'from':z,'fromVerse':f'{b2}.{r2}','to':a,'toVerse':f'{b1}.{r1}','source':src,'evidence':ev,'existing':(a,z) in existing or (z,a) in existing})
# 1 shared rare words (cross-book, >=2 shared lemmas each occurring in <=6 verses)
inv=collections.defaultdict(list)
for b,d in W.items():
    for ref,ls in d.items():
        for x in set(ls):
            if 2<=freq[x]<=6 and len(bookset[x])>1: inv[x].append((b,ref))
pairs=collections.defaultdict(set)
for x,occ in inv.items():
    for (b1,r1),(b2,r2) in itertools.combinations(occ,2):
        if b1!=b2: pairs[((b1,r1),(b2,r2))].add(x)
n1=0
for ((b1,r1),(b2,r2)),xs in pairs.items():
    if len(xs)>=2: add(b1,r1,b2,r2,'shared words',sorted(xs)); n1+=1
# 2 citation formulas
pat=re.compile(r'(γέγραπται|γεγραμμέν|πληρωθ|ἐπληρώθη|πεπλήρωται|ἡ γραφὴ|τὸ ῥηθὲν|εἴρηται|καθὼς εἶπεν|ὡς εἶπεν|כַּכָּתוּב|כַּכָּת֣וּב|כָּתוּב|לְמַלֹּאות|לְמַלֹּאת)')
formulas=collections.defaultdict(list); n2=0
for b in OT+NT+DC:
    for l in open(f'{P}/editions/{b}.tsv'):
        ref,_,t=l.rstrip('\n').partition('\t')
        m=pat.findall(t)
        if m: formulas[b].append({'verse':f'{b}.{ref}','passage':pid(b,ref),'formula':sorted(set(m)),'text':t}); n2+=1
# 3 runs of Greek words shared with Swete OT (4-word runs, accents removed)
def norm(w): return ''.join(ch for ch in unicodedata.normalize('NFD',re.sub(r'[^\w]','',w)).lower() if unicodedata.category(ch)!='Mn')
swmap={'01.Genesis':'Gen','02.Exodus':'Exod','03.Leviticus':'Lev','04.Numeri':'Num','05.Deuteronomium':'Deut','06.Josue':'Josh','08.Judices':'Judg','10.Ruth':'Ruth','11.Regnorum_I':'1Sam','12.Regnorum_II':'2Sam','13.Regnorum_III':'1Kgs','14.Regnorum_IV':'2Kgs','15.Paralipomenon_I':'1Chr','16.Paralipomenon_II':'2Chr','18.Esdras_B':'Ezra-Neh','19.Esther':'Esth','27.Psalmi':'Ps','29.Proverbia':'Prov','31.Canticum':'Song','32.Job':'Job','36.Osee':'Hos','37.Amos':'Amos','38.Michaeas':'Mic','39.Joel':'Joel','40.Abdias':'Obad','41.Jonas':'Jonah','42.Nahum':'Nah','43.Habacuc':'Hab','44.Sophonias':'Zeph','45.Aggaeus':'Hag','46.Zacharias':'Zech','47.Malachias':'Mal','48.Isaias':'Isa','49.Jeremias':'Jer','51.Threni_seu_Lamentationes':'Lam','53.Ezechiel':'Ezek','56.Daniel_translatio_Graeca':'Dan(OG)','57.Daniel_Theodotionis_versio':'Dan(Th)'}
grams=collections.defaultdict(set); swtext={}
for f,code in swmap.items():
    seq=[]
    for l in open(f'{SW}/{f}.txt',encoding='utf-8'):
        k,_,w=l.rstrip('\n').partition(' '); n=norm(w)
        if n: seq.append((k.split('.',1)[1],n))
    for i in range(len(seq)-3):
        g=tuple(x[1] for x in seq[i:i+4]); grams[g].add(f'{code} {seq[i][0]} (Swete numbering)')
common=set(g for g,s in grams.items() if len(s)>8)
lxx=collections.defaultdict(list); n3=0
for b in NT+[d for d in DC if d not in ('1En','Jub','2Esd')]:
    for l in open(f'{P}/editions/{b}.tsv'):
        ref,_,t=l.rstrip('\n').partition('\t'); ws=[norm(w) for w in re.sub(r'\[[^\]]*\]','',t).split()]; ws=[w for w in ws if w]
        hits=collections.defaultdict(int)
        for i in range(len(ws)-3):
            g=tuple(ws[i:i+4])
            if g in grams and g not in common:
                for s in grams[g]: hits[s]+=1
        good={s:h for s,h in hits.items() if h>=2}
        if good: lxx[b].append({'verse':f'{b}.{ref}','passage':pid(b,ref),'swete':sorted(good,key=lambda s:-good[s])[:8],'note':'Swete location uses Swete chapter/verse; trace to the Hebrew passage yourself'}); n3+=1
# 4 parallel accounts (verse pairs sharing >=6 lemmas with Jaccard >=0.5, different books)
n4=0; byb=collections.defaultdict(list)
for b,d in W.items():
    for ref,ls in d.items():
        s=set(x for x in ls if freq[x]<2000)
        if len(s)>=6: byb[b].append((ref,s))
inv2=collections.defaultdict(list)
for b,rows in byb.items():
    for ref,s in rows:
        for x in s:
            if freq[x]<=300: inv2[x].append((b,ref,s))
seen=set()
for x,occ in inv2.items():
    for (b1,r1,s1),(b2,r2,s2) in itertools.combinations(occ,2):
        if b1==b2 or ((b1,r1),(b2,r2)) in seen: continue
        seen.add(((b1,r1),(b2,r2)))
        j=len(s1&s2)/len(s1|s2)
        if len(s1&s2)>=6 and j>=0.5: add(b1,r1,b2,r2,'parallel account',sorted(s1&s2)); n4+=1
os.makedirs(P+'/candidates',exist_ok=True)
for b in order:
    json.dump({'links':cand.get(b,[]),'citationFormulas':formulas.get(b,[]),'septuagintRuns':lxx.get(b,[])},open(f'{P}/candidates/{b}.json','w'),ensure_ascii=False)
print('shared',n1,'formula verses',n2,'lxx verses',n3,'parallel',n4)
