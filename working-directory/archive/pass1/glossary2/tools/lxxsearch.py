#!/usr/bin/env python3
"""Search Swete's Septuagint (whole Greek OT, one token per line) for word forms.
Usage: python3 lxxsearch.py <pattern> [--books] [--ctx N]
<pattern> is a regular expression matched against each token with accents, breathings and case removed
(final sigma = sigma), e.g. '^ακρογωνια' or 'ζωγραφ'. Prints every hit: file, ref, token, and the verse text.
Parallel recensions (Daniel, Susanna, Bel: translatio Graeca and Theodotion) are separate files: count
the same verse in both once."""
import sys,re,glob,os,unicodedata,collections
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','swete')
def norm(s):
  s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if unicodedata.category(c)[0]=='L').replace('ς','σ')
pat=re.compile(sys.argv[1]); verses=collections.OrderedDict(); hits=[]
for f in sorted(glob.glob(S+'/*.txt')):
  if 'README' in f: continue
  bk=os.path.basename(f)[:-4]
  for l in open(f,encoding='utf-8'):
    p=l.rstrip('\n').split(' ',1)
    if len(p)<2: continue
    ref,tok=p; verses.setdefault((bk,ref),[]).append(tok)
    if pat.search(norm(tok)): hits.append((bk,ref,tok))
for bk,ref,tok in hits:
  print(f"{bk} {ref} [{tok}] :: {' '.join(verses[(bk,ref)])}")
print(f"-- {len(hits)} token hits in {len({(b,r) for b,r,_ in hits})} verses",file=sys.stderr)
