# Pass 2 preparation: frozen reading editions + word index per book.
# Sources: OSHB (openscriptures/morphhb), MorphGNT (morphgnt/sblgnt), matrix base snapshot text/ (Swete DC, English-only books).
import json,re,os,hashlib,unicodedata,xml.etree.ElementTree as ET,collections,subprocess
SRC='/home/user/p2src'; BASE='/mnt/project-files/matrix/pass2/base/data'; OUT='/mnt/project-files/matrix/pass2/prep'
os.makedirs(OUT+'/editions',exist_ok=True); os.makedirs(OUT+'/words',exist_ok=True)
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
acc=re.compile('[֑-ֽ֯׀׃]')
ix=json.load(open(BASE+'/index.json'))
corp={c['key']:c['books'] for c in ix['corpora']}
def rev(p): return subprocess.run(['git','-C',p,'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()
man={}
def clean(s): return acc.sub('',s).replace('/','')
# Hebrew Bible
for b in sum([corp[k] for k in ('torah','fp','lp','wr')],[]):
    root=ET.parse(f'{SRC}/morphhb/wlc/{b}.xml').getroot(); el=[];wl=[]
    for v in root.iter(NS+'verse'):
        _,c,vv=v.get('osisID').split('.'); ref=f'{c}.{vv}'; toks=[];n=0
        for e in v:
            if e.tag==NS+'w':
                f=clean(''.join(e.itertext())); toks.append(f); n+=1
                wl.append([ref,n,f,e.get('lemma',''),e.get('morph','')])
            elif e.tag==NS+'seg':
                t=e.get('type')
                if t=='x-maqqef' and toks: toks[-1]+='־'
                elif t=='x-sof-pasuq': toks.append('׃')
                elif t=='x-pe': toks.append('{פ}')
                elif t=='x-samekh': toks.append('{ס}')
            elif e.tag==NS+'note' and e.get('type')=='variant':
                q=[clean(''.join(w.itertext())) for w in e.iter(NS+'w')]
                if q: toks.append('⟨qere: '+' '.join(q)+'⟩')
                for w in e.iter(NS+'w'):
                    wl.append([ref,'q',clean(''.join(w.itertext())),w.get('lemma',''),w.get('morph','')])
        el.append(ref+'\t'+' '.join(toks).replace('־ ','־'))
    open(f'{OUT}/editions/{b}.tsv','w').write('\n'.join(el)+'\n')
    open(f'{OUT}/words/{b}.tsv','w').write('\n'.join('\t'.join(map(str,r)) for r in wl)+'\n')
    man[b]={'edition':'Westminster Leningrad Codex 4.20 via Open Scriptures Hebrew Bible (accents removed; vowels kept; qere shown as ⟨qere: ...⟩)','source':'github.com/openscriptures/morphhb@'+rev(SRC+'/morphhb'),'numbering':'Masoretic'}
# NT
ntmap={}
for f in sorted(os.listdir(SRC+'/sblgnt')):
    if f.endswith('morphgnt.txt'): ntmap[int(f[:2])-61]=f
lemmap=collections.defaultdict(collections.Counter)
for i,b in enumerate(corp['nt']):
    vs=collections.OrderedDict(); wl=[]; cnt=collections.Counter()
    for l in open(SRC+'/sblgnt/'+ntmap[i],encoding='utf-8'):
        bcv,pos,parse,text,word,norm,lemma=l.split()
        ref=f'{int(bcv[2:4])}.{int(bcv[4:6])}'; vs.setdefault(ref,[]).append(text); cnt[ref]+=1
        wl.append([ref,cnt[ref],word,lemma,pos+' '+parse]); lemmap[norm.lower()][lemma]+=1
    open(f'{OUT}/editions/{b}.tsv','w').write(''.join(f'{r}\t{" ".join(t)}\n' for r,t in vs.items()))
    open(f'{OUT}/words/{b}.tsv','w').write('\n'.join('\t'.join(map(str,r)) for r in wl)+'\n')
    man[b]={'edition':'SBL Greek New Testament (2010) with MorphGNT analysis','source':'github.com/morphgnt/sblgnt@'+rev(SRC+'/sblgnt'),'numbering':'standard'}
# DC and English-only
def strip(w): return unicodedata.normalize('NFC',re.sub(r'[^\w]','',w)).lower()
for b in corp['dc']:
    t=json.load(open(f'{BASE}/text/{b}.json'))
    eng = b in ('1En','Jub','2Esd')
    rows=[]; wl=[]; unk=0; tot=0
    for ref,(o,e) in t.items():
        rows.append(f'{ref}\t{o or ""}')
        if not eng and o:
            for n,w in enumerate(re.sub(r'\[[^\]]*\]','',o).split(),1):
                s=strip(w)
                if not s: continue
                tot+=1; c=lemmap.get(s); lem=c.most_common(1)[0][0] if c else '?'
                if lem=='?': unk+=1
                wl.append([ref,n,w,lem,'auto'])
    open(f'{OUT}/editions/{b}.tsv','w').write('\n'.join(rows)+'\n')
    if wl: open(f'{OUT}/words/{b}.tsv','w').write('\n'.join('\t'.join(map(str,r)) for r in wl)+'\n')
    if b in ('1En','Jub'): ed="R. H. Charles's English translation (scrollmapper deuterocanonical collection, as in the matrix); no source identifies which Charles edition"
    elif b=='2Esd': ed='King James Version (1611) Apocrypha, eBible.org text as in the matrix; Latin not checked'
    else: ed="Swete, The Old Testament in Greek, machine-read text (nathans/lxx-swete, Open Greek and Latin) with the matrix's logged corrections"
    man[b]={'edition':ed,'source':'matrix base snapshot 1797367692-a89d text/'+b+'.json','auto_lemma_unknown':f'{unk}/{tot}' if tot else None}
for b,m in man.items():
    for kind in ('editions','words'):
        p=f'{OUT}/{kind}/{b}.tsv'
        if os.path.exists(p): m[kind+'_file']=p; m[kind+'_sha256']=hashlib.sha256(open(p,'rb').read()).hexdigest()
json.dump(man,open(OUT+'/MANIFEST.json','w'),ensure_ascii=False,indent=1)
print(len(man))
