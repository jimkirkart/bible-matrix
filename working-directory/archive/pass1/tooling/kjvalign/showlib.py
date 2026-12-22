import json,sys

K=json.load(open('/tmp/src/en/KJVA.json'));kb={b['name']:b for b in K['books']}
NM={'Jdt':'Judith','Wis':'Wisdom','Sir':'Sirach','1Macc':'I Maccabees','2Macc':'II Maccabees','1Esd':'I Esdras','Bel':'Bel and the Dragon','Bar':'Baruch','EpJer':'Baruch','PrAzar':'Prayer of Azariah','Sus':'Susanna'}
def E(code):
  nm=NM[code];d={}
  for c in kb[nm]['chapters']:
    for v in c['verses']:
      cc,vv=c['chapter'],v['verse']
      if code=='EpJer':
        if cc!=6: continue
        cc,vv=1,vv-1
      if code=='PrAzar': cc,vv=3,vv+23
      d[f'{cc}.{vv}']=v['text']
  return d
if __name__=='__main__':
  P=json.load(open(sys.argv[1]))
  code=sys.argv[2];n=int(sys.argv[3]) if len(sys.argv)>3 else 99
  G=json.load(open('/home/user/build/data/text/%s.json'%code));e=E(code);c=0
  for k,v in P[code].items():
  if v and not v[0].startswith('M') and v!=[k]:
    print(k,'|',G[k][0][:60]);print('   KM:',(e.get(k) or '-')[:75]);print('   AL',v,':',' '.join(e.get(x,'') for x in v)[:75]);c+=1
    if c>=n:break
