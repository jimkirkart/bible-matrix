import json,sys
exec(open('/tmp/fix2/decide.py').read().split('if __name__')[0])
D=json.load(open(''+(sys.argv[0] and __import__('os').environ.get('DEC','decisions2.json'))+''));code=sys.argv[1];G=json.load(open(f'/home/user/build/data/text/{code}.json'));e=E(code)
for pre in sys.argv[2:]:
  for k in [k for k in G if k.split('.')[0]==pre]:
    t,v=D[code][k];en=('<merged '+v+'>') if t=='merged' else ' '.join(e.get(x,'') for x in v)
    print(f'{k:6} {t:6} {",".join(v) if t!="merged" else "":12} {G[k][0][:55]:55} || {en[:70]}')
