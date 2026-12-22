"""Build glossary worklist: candidates from select_1.json with their occurrence references; unmatched single-word lemmas as 'check' items; split into 20 batches."""
import json,re,glob,unicodedata,collections
S='/home/user/gl/src/'; G='/mnt/project-files/matrix/glossary/'
d=json.load(open(G+'select_1.json'))
gk=lambda s:''.join(ch for ch in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(ch)[0]=='L').replace('ς','σ')
# NT book codes: MorphGNT file order -> matrix book names
NT=['Matt','Mark','Luke','John','Acts','Rom','1Cor','2Cor','Gal','Eph','Phil','Col','1Thess','2Thess','1Tim','2Tim','Titus','Phlm','Heb','Jas','1Pet','2Pet','1John','2John','3John','Jude','Rev']
gref=collections.defaultdict(list)
for f in sorted(glob.glob(S+'*morphgnt.txt')):
  for l in open(f):
    p=l.split(); bc=p[0]; b=NT[int(bc[:2])-1]; gref[gk(p[6])].append(f"{b}.{int(bc[2:4])}.{int(bc[4:6])}")
href=collections.defaultdict(list)
for f in glob.glob(S+'*.xml'):
  if 'Strong' in f or 'Brown' in f or 'abbott' in f: continue
  x=open(f).read()
  for vm in re.finditer(r'<verse osisID="([^"]+)">(.*?)</verse>',x,re.S):
    for m in re.finditer(r'lemma="([^"]+)"',vm.group(2)):
      for p in m.group(1).split('/'):
        n=re.sub(r'\D','',p.split(' ')[0])
        if n: href[n].append(vm.group(1))
items=[]
for w in d['words']:
  if w['testament']=='nt': refs=gref[w['key'][2:]]
  else: refs=[r for i in w['key'][1:].split('/') for r in href[i]]
  items.append({'id':w['key'],'type':'candidate','lemma':w['lemma'],'gloss':w['gloss'],'testament':w['testament'],'count':w['count'],'occurrences':refs,'passages':w['passages']})
# unmatched single words: find passages
P=collections.defaultdict(list)
for c in ['torah','fp','lp','wr','nt']:
  dd=json.load(open('/home/user/build/data/'+c+'.json')); dd=dd if isinstance(dd,list) else dd['entries']
  for e in dd:
    for k in e.get('keyTerms') or []: P[k.get('lemma')].append(e['id'])
for lem,n in d['unmatched']:
  if ' ' in lem or '־' in lem: continue
  items.append({'id':'U:'+lem,'type':'check','lemma':lem,'testament':'nt' if re.search('[Ͱ-Ͽἀ-῿]',lem) else 'ot','passages':sorted(set(P[lem]))[:50]})
items.sort(key=lambda i:(i['testament'],i['type']))
N=20; B=[items[i::N] for i in range(N)]
for i,b in enumerate(B,1): json.dump(b,open(G+f'batches/g{i:02d}.json','w'),ensure_ascii=False,indent=0)
print(len(items),collections.Counter(i['type'] for i in items),[len(b) for b in B])
