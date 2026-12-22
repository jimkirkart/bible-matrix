import json
T='/home/user/build/data/text'
v=[l.strip() for l in open('/tmp/dl/vref.txt')]
def corp(p):
    t=open(p).read().split('\n');return {r:t[i] for i,r in enumerate(v) if i<len(t)}
G=corp('/tmp/dl3/grc-grcbrent.txt');W=corp('/tmp/dl3/eng-engwebu.txt')
K=json.load(open('/tmp/src/en/KJVA.json'))
B={x['name']:{c['chapter']:{vv['verse']:vv['text'] for vv in c['verses']} for c in x['chapters']} for x in K['books']}
GM=' [Greek supplied from Brenton\'s Septuagint (1851, public domain, eBible grcbrent); the Swete source text lacks it]'
def ins(d,after,items):
    out={}
    for k,val in d.items():
        out[k]=val
        if k==after:
            for kk,vv in items: out[kk]=vv
    return out
# Wisdom 3
d=json.load(open(f'{T}/Wis.json'))
d['3.4']=[G['WIS 3:4']+' [Greek of 3:4 supplied from Brenton\'s Septuagint (1851, public domain); the Swete source text had joined 3:4a to 3:17b]',d['3.4'][1]]
d=ins(d,'3.4',[(f'3.{n}',[G[f'WIS 3:{n}']+GM,B['Wisdom'][3][n]]) for n in range(5,18)])
json.dump(d,open(f'{T}/Wis.json','w'),ensure_ascii=False,separators=(',',':'))
# Bel
d=json.load(open(f'{T}/Bel.json'))
d['1.36']=[G['BEL 1:36']+' [Greek completed from Brenton\'s Septuagint (1851, public domain); the Swete source text breaks off mid-verse]',d['1.36'][1]]
d=ins(d,'1.36',[(f'1.{n}',[G[f'BEL 1:{n}']+GM,B['Bel and the Dragon'][1][n]]) for n in range(37,43)])
json.dump(d,open(f'{T}/Bel.json','w'),ensure_ascii=False,separators=(',',':'))
# Psalm 151
d=json.load(open(f'{T}/Ps151.json'))
WM=' [World English Bible Updated (public domain); Brenton\'s English could not be obtained in this environment]'
for k in d:
    n=int(k.split('.')[1])
    e=W[f'PS2 1:{n}']+WM
    if k=='1.6': e='[The superscription is not translated in this source.] '+e
    d[k][1]=e
json.dump(d,open(f'{T}/Ps151.json','w'),ensure_ascii=False,separators=(',',':'))
print('ok')
