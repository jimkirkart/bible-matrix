import sys,json
exec(open('/tmp/fix2/decide.py').read().split('if __name__')[0])
D=json.load(open('/tmp/fix2/decisions.json'))
code=sys.argv[1];keys=sys.argv[2:]
G=json.load(open(f'/home/user/build/data/text/{code}.json'));e=E(code)
for k in keys:
  t,v=D[code][k]
  en=('[merged into '+v+']') if t=='merged' else ' '.join(e.get(x,'') for x in v)
  print(k,t,v,'|',G[k][0][:70]);print('      ',en[:110])
