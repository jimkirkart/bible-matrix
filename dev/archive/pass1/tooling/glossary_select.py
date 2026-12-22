"""Select rare words for the glossary: lemmas the analysts recorded as key terms (keyTerms) whose lemma occurs
at most MAX times in the lemmatized text of its testament (Hebrew Bible: OSHB/WLC Strong's lemmas; NT: MorphGNT SBLGNT lemmas)."""
import json,re,glob,unicodedata,collections,sys
MAX=int(sys.argv[1]) if len(sys.argv)>1 else 3
D='/home/user/build/data/'; S='/home/user/gl/src/'
def cons(s): # Hebrew consonants only
  s=unicodedata.normalize('NFD',s); return ''.join(ch for ch in s if 'א'<=ch<='ת')
def gk(s):
  s=unicodedata.normalize('NFD',s.lower()); return ''.join(ch for ch in s if unicodedata.category(ch)[0]=='L').replace('ς','σ')
# Hebrew counts per Strong's (base number, letters stripped)
hc=collections.Counter(); hplaces=collections.defaultdict(list)
for f in glob.glob(S+'*.xml'):
  if 'Strong' in f: continue
  x=open(f).read()
  for m in re.finditer(r'<w [^>]*?lemma="([^"]+)"[^>]*n?[^>]*>',x):
    for p in m.group(1).split('/'):
      p=p.strip(); n=re.sub(r'\D','',p.split(' ')[0])
      if n: hc[n]+=1
lex={};lex2={}
dm=lambda s: re.sub('[וי]','',s)
for m in re.finditer(r'<entry id="H(\d+)">\s*<w [^>]*>([^<]+)</w>',open(S+'HebrewStrong.xml').read()):
  lex.setdefault(cons(m.group(2)),[]).append(m.group(1)); lex2.setdefault(dm(cons(m.group(2))),[]).append(m.group(1))
gc=collections.Counter()
for f in glob.glob(S+'*morphgnt.txt'):
  for l in open(f):
    p=l.split(); gc[gk(p[6])]+=1
out=[];unmatched=collections.Counter()
for c,test in [('torah','ot'),('fp','ot'),('lp','ot'),('wr','ot'),('nt','nt')]:
  d=json.load(open(D+c+'.json')); d=d if isinstance(d,list) else d['entries']
  for e in d:
    for k in e.get('keyTerms') or []:
      lem=k.get('lemma') or ''
      if test=='ot':
        ids=lex.get(cons(lem)) or lex2.get(dm(cons(lem))) or (lex2.get(dm(cons(lem))[:-2]) if cons(lem).endswith(('ים','ות')) else None)
        if not ids: unmatched[lem]+=1; continue
        n=sum(hc[i] for i in ids); key='H'+'/'.join(ids)
      else:
        n=gc.get(gk(lem))
        if not n: unmatched[lem]+=1; continue
        key='G:'+gk(lem)
      if n<=MAX: out.append({'key':key,'lemma':lem,'gloss':k.get('gloss'),'count':n,'testament':test,'passage':e['id']})
words=collections.OrderedDict()
for o in out:
  w=words.setdefault(o['key'],{'key':o['key'],'lemma':o['lemma'],'gloss':o['gloss'],'count':o['count'],'testament':o['testament'],'passages':[]})
  if o['passage'] not in w['passages']: w['passages'].append(o['passage'])
print('MAX',MAX,'words',len(words),'by testament',collections.Counter(w['testament'] for w in words.values()),'unmatched lemmas',len(unmatched),'occurrences',sum(unmatched.values()))
json.dump({'max':MAX,'words':list(words.values()),'unmatched':unmatched.most_common()},open(f'/mnt/project-files/matrix/glossary/select_{MAX}.json','w'),ensure_ascii=False,indent=0)
