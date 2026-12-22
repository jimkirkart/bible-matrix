# Builds data/navmap.json for nav.html: {book: {chapter: [[verse, passageId], ...]}} from the text files
# (every verse that has text) and the passage ranges. A verse inside a range maps to the covering passage.
import json,re,sys,os
B=sys.argv[1] if len(sys.argv)>1 else '/home/user/build'
P=lambda r:(lambda m:(m[1],int(m[2]),int(m[3])) if m else None)(re.match(r'^([1-4]?[A-Za-z]+[0-9]*)\.(\d+)\.(\d+)',r))
cov={}
for f in ['torah','fp','lp','wr','nt','dc']:
    for e in json.load(open(f'{B}/data/{f}.json')):
        a=P(e['ref']);z=P(e.get('end') or e['ref'])
        if a and z: cov.setdefault(a[0],[]).append((a[1]*1000+a[2],z[1]*1000+z[2],e['id']))
ix=json.load(open(f'{B}/data/index.json'));out={}
for k in ix['corpora']:
    for b in k['books']:
        t=json.load(open(f'{B}/data/text/{b}.json'));rs=sorted(cov.get(b,[]));ch={}
        for key in t:
            m=re.match(r'^(\d+)\.(\d+)',key)
            if not m: continue
            c,v=int(m[1]),int(m[2]);x=c*1000+v
            pid=next((i for s,e,i in rs if s<=x<=e),None)
            if pid is None: pid=next((i for s,e,i in rs if s>=x),None)  # nearest following passage
            ch.setdefault(c,{})[v]=pid
        out[b]={str(c):[[v,ch[c][v]] for v in sorted(ch[c])] for c in sorted(ch)}
json.dump(out,open(f'{B}/data/navmap.json','w'),separators=(',',':'))
print(len(out),os.path.getsize(f'{B}/data/navmap.json'))
