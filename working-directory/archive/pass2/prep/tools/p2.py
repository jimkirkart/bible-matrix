#!/usr/bin/env python3
"""Pass 2 analyst helper. Scripts locate; analysts judge.
usage:
  p2.py entry <PassageId>            print the base matrix entry (JSON)
  p2.py entries <Book>               list passage ids and ranges of a book
  p2.py text <Book> <c.v>[-<c.v>]    print the frozen edition text for a verse range
  p2.py passage <PassageId>          print the frozen edition text of a passage
  p2.py english <Book> <c.v>[-<c.v>] print the English shown in the matrix
  p2.py words <Book> <c.v>           print word index rows (form, lemma id, grammar) for a verse
  p2.py lemma <LemmaId> [Book]       list every verse containing a lemma (Hebrew: Strong-based id like 1254 or 1254a; Greek: dictionary form)
  p2.py quote <Book> <c.v> "<words>" check that the words stand in that verse of the frozen edition (accents and vowels ignored)
  p2.py candidates <Book>            print script-generated candidate links, citation formulas and Septuagint runs
  p2.py judgements <PassageId>       print relation judgements other analysts have recorded about this passage (read only AFTER writing your own)
  p2.py inbox <Book>                 print open notes other analysts addressed to passages of this book
"""
import sys,json,os,re,unicodedata,glob,functools
P='/mnt/project-files/matrix/pass2'; BASE=P+'/base/data'; PREP=P+'/prep'; WORK=P+'/work'
@functools.lru_cache(None)
def corpora():
    ix=json.load(open(BASE+'/index.json')); return {b:c['key'] for c in ix['corpora'] for b in c['books']}
@functools.lru_cache(None)
def entries(book):
    return [e for e in json.load(open(f"{BASE}/{corpora()[book]}.json")) if e['id'].split('.')[0]==book]
def entry(i):
    for e in entries(i.split('.')[0]):
        if e['id']==i: return e
def key(r):
    c,v=r.split('.')[:2]; return (int(c) if c.lstrip('-').isdigit() else 0, int(re.sub(r'\D','',v) or 0), v)
@functools.lru_cache(None)
def edition(book):
    rows=[]
    for l in open(f'{PREP}/editions/{book}.tsv'):
        r,_,t=l.rstrip('\n').partition('\t'); rows.append((r,t))
    return rows
def rng(book,a,b=None):
    b=b or a; out=[];on=False
    for r,t in edition(book):
        if r==a: on=True
        if on: out.append((r,t))
        if r==b and on: break
    return out
def norm(s): return ''.join(ch for ch in unicodedata.normalize('NFD',s) if unicodedata.category(ch)[0] not in 'MP' ).lower().replace('־',' ')
def main(a):
    cmd=a[0]
    if cmd=='entry': print(json.dumps(entry(a[1]),ensure_ascii=False,indent=1))
    elif cmd=='entries':
        for e in entries(a[1]): print(e['id'],e['ref'],e.get('end'))
    elif cmd in('text','english'):
        x,_,y=a[2].partition('-')
        if cmd=='text':
            for r,t in rng(a[1],x,y or None): print(r,t)
        else:
            t=json.load(open(f'{BASE}/text/{a[1]}.json')); on=False
            for r,(o,e) in t.items():
                if r==x: on=True
                if on: print(r, e if e is not None else o)
                if on and r==(y or x): break
    elif cmd=='passage':
        e=entry(a[1]); b=a[1].split('.')[0]
        for r,t in rng(b,e['ref'].split('.',1)[1],(e.get('end') or e['ref']).split('.',1)[1]): print(r,t)
    elif cmd=='words':
        for l in open(f'{PREP}/words/{a[1]}.tsv'):
            if l.split('\t')[0]==a[2]: print(l.rstrip())
    elif cmd=='lemma':
        books=[a[2]] if len(a)>2 else [os.path.basename(f)[:-4] for f in sorted(glob.glob(PREP+'/words/*.tsv'))]
        pat=re.compile(r'(^|/)'+re.escape(a[1])+r'( |$|/)')
        for b in books:
            for l in open(f'{PREP}/words/{b}.tsv'):
                r=l.rstrip('\n').split('\t')
                if len(r)>=5 and (r[3]==a[1] or pat.search(r[3])): print(b+'.'+r[0],r[2],r[4])
    elif cmd=='quote':
        t=dict(edition(a[1])).get(a[2]); 
        if t is None: print('NO SUCH VERSE'); return
        ok=norm(a[3]).split() and ' '.join(norm(a[3]).split()) in ' '.join(norm(t).split())
        print('FOUND' if ok else 'NOT FOUND', '|', a[1]+'.'+a[2], t)
    elif cmd=='candidates': print(open(f'{PREP}/candidates/{a[1]}.json').read())
    elif cmd=='judgements':
        for f in glob.glob(WORK+'/*/review.jsonl'):
            for l in open(f):
                try: r=json.loads(l)
                except: continue
                for rel in r.get('relations',[]):
                    if a[1] in (rel.get('other'),r.get('id')): print(os.path.basename(os.path.dirname(f)), json.dumps(rel,ensure_ascii=False))
    elif cmd=='inbox':
        for f in glob.glob(WORK+'/*/outbound-notes.jsonl'):
            for l in open(f):
                try: r=json.loads(l)
                except: continue
                if str(r.get('to','')).startswith(a[1]+'.'): print(os.path.basename(os.path.dirname(f)), l.rstrip())
    else: print(__doc__)
if __name__=='__main__': main(sys.argv[1:] or ['help'])
