import json,re
T='/home/user/build/data/text'
cache={}
def ld(b):
    if b not in cache: cache[b]=json.load(open(f'{T}/{b}.json'))
    return cache[b]
LOG=[]
def se(b,k,new,why):
    d=ld(b);assert k in d,(b,k);old=d[k][1];d[k][1]=new;LOG.append((b,k,old,new,why))
def addv(b,after,k,g,e,why):
    d=ld(b);assert k not in d;items=list(d.items());i=[x[0] for x in items].index(after)
    items.insert(i+1,(k,[g,e]));cache[b]=dict(items);LOG.append((b,k,None,e,why))
S={}
for l in open('/mnt/project-files/matrix/src/lxxup.tsv'):
    a,t=l.rstrip('\n').split('\t',1);S[a]=t
K=json.load(open('/tmp/src/en/KJVA.json'))
KB={x['name']:{c['chapter']:{v['verse']:v['text'] for v in c['verses']} for c in x['chapters']} for x in K['books']}
def ub(code,c,v): return S[f'{code} {c}:{v}']
def kj(n,c,v): return KB[n][c][v]
AL='Realigned by content to the Greek verse beside it (independent audit, display finding).'
NOUB='[No corresponding verse in the Updated Brenton English]'
# Tobit 7 (Updated Brenton numbering equals the Greek here)
for v in range(1,6): se('Tob',f'7.{v}',ub('TOB',7,v),AL)
se('Tob','7.17',kj('Tobit',7,18)+' [KJV 7:18; this verse is absent from the Updated Brenton file]','The English of Greek 7.17 exists in the KJV Apocrypha (7:18) but not in the Updated Brenton file; the KJV wording is substituted and marked.')
# Prayer of Manasseh
for v in range(1,9): se('PrMan',f'1.{v}',ub('MAN',1,v),AL)
# 3 Maccabees
se('3Macc','1.29',ub('3MA',1,29),AL)
addv('3Macc','1.29','2.1','[Greek 2:1 is not present in the Swete source text used here]',ub('3MA',2,1),'English 2:1 had been displayed against Greek 1.29; it now stands on its own line.')
for v in (12,13,14): se('3Macc',f'3.{v}',ub('3MA',3,v),AL)
se('3Macc','6.41',ub('3MA',6,41),AL)
for v in (1,2,3): se('3Macc',f'7.{v}',ub('3MA',7,v),AL)
# 4 Maccabees
se('4Macc','7.24',NOUB,AL); se('4Macc','8.1',NOUB,AL)
se('4Macc','8.2',ub('4MA',8,1)+' [English 8:1]',AL); se('4Macc','8.3',ub('4MA',8,2)+' [English 8:2]',AL)
for v in range(15,20): se('4Macc',f'12.{v}',ub('4MA',12,v),AL)
se('4Macc','12.20',NOUB,AL)
for v in (10,11,12): se('4Macc',f'17.{v}',ub('4MA',17,v),AL)
e7=ub('4MA',18,7);cut=e7.index('I was a pure virgin')
se('4Macc','18.5',ub('4MA',18,5),AL)
se('4Macc','18.6',ub('4MA',18,6)+' '+e7[:cut].strip()+' [English 18:6, 18:7a]',AL)
se('4Macc','18.7',e7[cut:]+' [English 18:7b]',AL)
se('4Macc','18.8',ub('4MA',18,8),AL)
# 1 Esdras (KJV)
k13,k14=kj('I Esdras',8,13),kj('I Esdras',8,14)
c=k14.index('and that silver and gold')
se('1Esd','8.13',k13+' '+k14[:c].strip()+' [KJV 8:13, 8:14a]',AL)
se('1Esd','8.14',k14[c:]+' [KJV 8:14b]',AL)
se('1Esd','8.15',kj('I Esdras',8,15),AL)
k18=kj('I Esdras',8,18);c=k18.index('thou shalt give it')
se('1Esd','8.17',kj('I Esdras',8,17)+' '+k18[:c].strip()+' [KJV 8:17, 8:18a]',AL)
se('1Esd','8.18',k18[c:]+' [KJV 8:18b]',AL)
se('1Esd','8.19',kj('I Esdras',8,19)+' [KJV 8:19]',AL)
k80=kj('I Esdras',8,80);c=k80.index('but he made us')
se('1Esd','8.76',kj('I Esdras',8,79)+' '+k80[:c].strip()+' [KJV 8:79, 8:80a]',AL)
se('1Esd','8.77',k80[c:]+' [KJV 8:80b]',AL)
se('1Esd','8.78',kj('I Esdras',8,81)+' [KJV 8:81]',AL)
# Sirach 1:7 = KJV 1:8
se('Sir','1.7',kj('Sirach',1,8)+' [KJV 1:8; KJV 1:7 has no counterpart in this Greek text]',AL)
# Greek lines that carry two conventional verses: show both English verses
M='The Greek line carries two conventional verses; the English of the second had been omitted.'
se('Jdt','3.1',kj('Judith',3,1)+' '+kj('Judith',3,2)+' [KJV 3:1, 3:2]',M)
se('1Macc','1.25',kj('I Maccabees',1,25)+' '+kj('I Maccabees',1,26)+' [KJV 1:25, 1:26]',M)
se('1Macc','4.7',kj('I Maccabees',4,7)+' '+kj('I Maccabees',4,8)+' [KJV 4:7, 4:8]',M)
se('1Macc','9.24',kj('I Maccabees',9,24)+' '+kj('I Maccabees',9,25)+' [KJV 9:24, 9:25]',M)
se('2Macc','7.35',kj('II Maccabees',7,35)+' '+kj('II Maccabees',7,36)+' [KJV 7:35, 7:36]',M)
# Corrupted words in the digital KJV restored from the printed KJV
R='[KJV wording restored; the digital source text reads "{}"]'
se('Wis','5.14',kj('Wisdom',5,14).replace('hope of the Godly','hope of the ungodly')+' '+R.format('Godly'),'The digital KJV reads "Godly", reversing ἀσεβοῦς; the KJV reads "ungodly" (eBible KJV).')
se('Sir','11.17',kj('Sirach',11,17).replace('with the ungodly','with the godly')+' '+R.format('ungodly'),'The digital KJV reads "ungodly", reversing εὐσεβέσιν; the KJV reads "godly".')
se('Sir','5.1','Set not thy heart upon thy goods; and say not, I have enough for my life. '+R.format('Set thy heart'),'The digital KJV omits "not", reversing μὴ ἔπεχε; the 1611 KJV reads "Set not thy heart vpon thy goods".')
se('Jdt','6.9',kj('Judith',6,9).replace('that they shall be taken','that they shall not be taken')+' '+R.format('they shall be taken'),'The digital KJV omits "not", reversing οὐ λημφθήσονται.')
se('Sir','11.13','And lifted up his head from misery; so that many that saw it marvelled at him. '+R.format('so that many that saw from him is peace over all the'),'The digital KJV line is garbled after "that saw".')
se('1Macc','10.72','Ask and learn who I am, and the rest that take our part, and they shall tell thee that thy foot is not able to stand before our face; for thy fathers have been twice put to flight in their own land. '+R.format('thy foot is not able to to flight'),'The digital KJV dropped the words between "able to" and "flight" (1611: "is not able to stand ...").')
d=ld('PrAzar');old=d['3.77'][1]
se('PrAzar','3.77',old.replace('O ye mountains, bless','O ye fountains, bless').replace('[KJV Song of the Three v. 55]','[KJV Song of the Three v. 55; KJV wording restored; the digital source text reads "mountains"]'),'The digital KJV reads "mountains" (duplicating v. 53); the KJV reads "fountains" for αἱ πηγαί.')
for b,d in cache.items(): json.dump(d,open(f'{T}/{b}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(LOG,open('/tmp/fix4/textlog.json','w'),ensure_ascii=False,indent=1)
print(len(LOG))
