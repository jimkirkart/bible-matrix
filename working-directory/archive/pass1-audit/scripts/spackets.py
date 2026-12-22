# Build speech-colourisation audit packets from the CURRENT matrix build (read-only on the matrix).
# Usage: python3 spackets.py <corpus> [<corpus>...]   corpora: torah fp lp wr nt dc
import json,os,sys,collections
M='/mnt/project-files/matrix/v2/data';OUT='/mnt/project-files/audit/speech/packets';os.makedirs(OUT,exist_ok=True)
TAG={'god':'GOD','christ':'JESUS','prophet':'PROPHET','apostle':'APOSTLE','human':'HUMAN','collective':'COLLECTIVE','other_being':'OTHER-BEING','narrator':'NARRATOR'}
TARGET=250
def mark(s,spans):
    o='';p=0
    for a,z,t in sorted(spans or []):
        o+=s[p:a]+'⟦'+TAG.get(t,t.upper())+': '+s[a:z]+'⟧';p=z
    return o+s[p:]
units=json.load(open(f'{OUT}/../units.json')) if os.path.exists(f'{OUT}/../units.json') else []
units=[u for u in units if u['corpus'] not in sys.argv[1:]]
for c in sys.argv[1:]:
    books=list(collections.OrderedDict.fromkeys(e['book'] for e in json.load(open(f'{M}/{c}.json'))))
    for b in books:
        T=json.load(open(f'{M}/text/{b}.json'))
        try: S=json.load(open(f'{M}/speech/{b}.json'))
        except FileNotFoundError: S=None
        keys=list(T.keys()); chaps=collections.OrderedDict()
        for k in keys: chaps.setdefault(k.split('.')[0],[]).append(k)
        groups=[];cur=[]
        for ch,ks in chaps.items():
            if cur and len(cur)+len(ks)>TARGET: groups.append(cur);cur=[]
            cur+=ks
        if cur: groups.append(cur)
        for i,g in enumerate(groups):
            uid=f'{b}-{i+1:02d}'
            with open(f'{OUT}/{uid}.tsv','w') as f:
                f.write(f'# {b} {g[0]}-{g[-1]} | speech data file present: {S is not None} | build files: text/{b}.json, speech/{b}.json\n')
                for k in g:
                    o,e=T[k][0],T[k][1] or ''
                    f.write(f'{b}.{k}\tORIG\t{o}\n{b}.{k}\tENG\t{mark(e,(S or {}).get(k))}\n')
            units.append({'unit':uid,'corpus':c,'book':b,'verses':len(g),'first':g[0],'last':g[-1],'speech_file':S is not None,'spans':sum(len((S or {}).get(k) or []) for k in g)})
json.dump(units,open(f'{OUT}/../units.json','w'),indent=0)
for c in sys.argv[1:]: print(c,sum(1 for u in units if u['corpus']==c),'units',sum(u['verses'] for u in units if u['corpus']==c),'verses')
