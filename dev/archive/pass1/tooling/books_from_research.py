"""Rebuild data/books.json from books-research/<Book>.json: books_json + display.purpose/function + timeline."""
import json,glob,sys
D=sys.argv[1] if len(sys.argv)>1 else '/home/user/build/data/'
old=json.load(open(D+'books.json')); B={}
for f in sorted(glob.glob('/mnt/project-files/matrix/books-research/*.json')):
  r=json.load(open(f)); k=r.get('book')
  if not k or 'books_json' not in r: continue
  b=dict(r['books_json']); d=r.get('display') or {}
  if d.get('purpose'): b['purpose']=d['purpose']
  if d.get('function'): b['function']=d['function']
  if r.get('timeline'): b['timeline']=r['timeline']
  B[k]=b
order=list(old)+[k for k in B if k not in old]
B={k:B.get(k,old.get(k)) for k in order}
ch=[k for k in B if B[k]!=old.get(k)]
json.dump(B,open(D+'books.json','w'),ensure_ascii=False,indent=0)
print('books',len(B),'changed',len(ch),ch[:90])
