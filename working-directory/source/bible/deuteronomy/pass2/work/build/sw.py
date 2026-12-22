import sys
# usage: sw.py Book.txt ch:v [ch:v]
f,a=sys.argv[1],sys.argv[2]; b=sys.argv[3] if len(sys.argv)>3 else a
def key(s): c,v=s.split(':'); return (int(c),int(v))
out={}
for line in open('/mnt/project-files/matrix/pass2/prep/swete/'+f):
    p=line.split()
    if len(p)<2: continue
    ref=p[0]; 
    try:
        c,v=ref.split('.')[-2:]; k=(int(c),int(v))
    except: continue
    if key(a)<=k<=key(b): out.setdefault(k,[]).append(p[1])
for k in sorted(out): print('%d:%d'%k,' '.join(out[k]))
