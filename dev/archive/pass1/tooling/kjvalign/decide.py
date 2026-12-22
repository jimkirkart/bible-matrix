import sys,json,collections;sys.path.insert(0,'/tmp/fix2')
from al3 import lex
from m1 import gt,et
K=json.load(open('/tmp/src/en/KJVA.json'));kb={b['name']:b for b in K['books']}
NM={'Jdt':'Judith','Wis':'Wisdom','Sir':'Sirach','1Macc':'I Maccabees','2Macc':'II Maccabees','1Esd':'I Esdras','Bel':'Bel and the Dragon','Bar':'Baruch','EpJer':'Baruch','PrAzar':'Prayer of Azariah','Sus':'Susanna'}
def E(code):
  d={}
  for c in kb[NM[code]]['chapters']:
    for v in c['verses']:
      cc,vv=c['chapter'],v['verse']
      if code=='EpJer':
        if cc!=6: continue
        cc,vv=1,vv-1
      elif code=='Bar' and cc>5: continue
      if code=='PrAzar': cc,vv=3,vv+23
      d[f'{cc}.{vv}']=v['text'].strip()
  return d
if __name__!="__main__": raise SystemExit
P=json.load(open(sys.argv[1]));TH=float(sys.argv[2]) if len(sys.argv)>2 else 0.15
DEC={}
for code in P:
  G=json.load(open(f'/home/user/build/data/text/{code}.json'));e=E(code);st=collections.Counter();show=[]
  dec={}
  for k,(g,_) in G.items():
    al=P[code].get(k,[]);gw=set(gt(g))
    km=e.get(k);lkm=lex(gw,et(km)) if km else -1
    if al and al[0].startswith('MERGED'): ale=None;lal=-1
    else: ale=' '.join(e[x] for x in al) if al else None;lal=lex(gw,et(ale)) if ale else -1
    if al==[k]: dec[k]=('km',[k]);st['same']+=1;continue
    if km is None and al and not al[0].startswith('MERGED'): dec[k]=('al',al);st['fill']+=1;show.append((k,'FILL',lkm,lal));continue
    if al and al[0].startswith('MERGED') and (km is None or lkm<0.2): dec[k]=('merged',al[0][7:]);st['merged']+=1;show.append((k,'MERGED',lkm,lal));continue
    if ale and lal-lkm>=TH: dec[k]=('al',al);st['realign']+=1;show.append((k,'REAL',round(lkm,2),round(lal,2)));continue
    dec[k]=('km',[k] if km else []);st['keep']+=1
  DEC[code]=dec
  print(code,dict(st),show[:12])
json.dump(DEC,open('/tmp/fix2/decisions.json','w'))
