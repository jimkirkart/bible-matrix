import json,re,sys
sys.path.insert(0,'/tmp/fix');from article import fix_article
EB=json.load(open('/tmp/fix/ebeng.json'))
J=json.load(open('/tmp/src/en/JPS.json'));jb={b['name']:b for b in J['books']}
JN=['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','I Samuel','II Samuel','I Kings','II Kings','Isaiah','Jeremiah','Ezekiel','Hosea','Joel','Amos','Obadiah','Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi','Psalms','Job','Proverbs','Ruth','Song of Solomon','Ecclesiastes','Lamentations','Esther','Daniel','Ezra','Nehemiah','I Chronicles','II Chronicles']
def restore(t):return t.replace('HaShem','LORD').replace('G-d','God').replace('L-rd','Lord')
def n(s):s=re.sub(r'\b[Tt]he LORD','LORD',s);return re.sub(r'[^a-z]','',s.lower())
def ctx(s):return [m.group(1) for m in re.finditer(r"(\S+)\s+LORD",s)]
DEFECT={('Exod',20),('Deut',5),('Lev',6),('1Sam',20),('1Kgs',22),('Mal',3),('Ps',64),('Ps',70),('Ps',81),('1Chr',12)}
OUT={};LOG={'eb':0,'heur':0,'override':[],'none':[]}
for code,nm in zip(EB,JN):
    SM={f"{c['chapter']}.{v['verse']}":restore(v['text'].strip()) for c in jb[nm]['chapters'] for v in c['verses']}
    O={}
    for k,e in EB[code].items():
        s=SM.get(k,'');c=int(k.split('.')[0])
        if (code,c) in DEFECT: O[k]=None;continue  # filled separately
        if e and s and n(e)==n(s):
            h=fix_article(s)
            if ctx(h)!=ctx(e) and re.search(r"\b(?:And|and|in|of|unto|to|said|the|before)\s+LORD",e):
                LOG['override'].append((code,k,e[:120],h[:120]))
            O[k]=(fix_article(s) if f'{code}.{k}' in ('Judg.1.2','Jer.51.7') else e);LOG['eb']+=1
        elif s:
            O[k]=fix_article(s);LOG['heur']+=1
        else: O[k]=e;LOG['none'].append(f'{code}.{k}') if not e else None
    OUT[code]=O
json.dump(OUT,open('/tmp/fix/ot_eng.json','w'),ensure_ascii=False)
print(LOG['eb'],LOG['heur'],LOG['none'][:20]);[print(x) for x in LOG['override']]
