import json
P='/mnt/project-files/matrix/books-research/'
josh=json.load(open(P+'Josh.json'))
pick=lambda k:[w for w in josh['witnesses'] if k in w['witness']][0]
MEL,ORI,J861=pick('Melito'),pick('Origen'),pick('8.61')
TN={'1':'scripture','2':'material evidence','3':'first-century writers','4':'early Christian writers to c. AD 300','5':'early versions and Jewish tradition','6':'modern critical scholarship'}
BG=lambda q:"https://www.biblegateway.com/passage/?search="+q.replace(' ','+').replace(':','%3A')+"&version=NASB"
AUD={
"Gen":("Not stated by the book. As part of the Torah, the written law is addressed to all Israel (Deut 31:9-13); 'to this day' notes (Gen 32:32, 35:20) presuppose hearers in the land.","inference (Deut 31:9-13; Gen 32:32 (MT 32:33), 35:20)","The book states no purpose for itself. As part of the Torah, the law's stated purpose applies: 'that they may hear and learn to fear the LORD' (Deut 31:12-13).","Not stated in the book; as part of the Torah addressed to all Israel (Deut 31:9-13)."),
"Exod":("The people at Sinai, to whom Moses read the book of the covenant (Exod 24:3-7); the written whole is addressed to Israel by Deut 31:9-13 (inference for Exodus as part of it).","direct (Exod 24:3-7); inference for the whole book","The book's own statements: the book of the covenant read and accepted (Exod 24:3-8); a memorial written against Amalek (17:14). No purpose clause for the whole book.","The people at Sinai, to whom the book of the covenant was read (Exod 24:3-7)."),
"Lev":("The children of Israel at Sinai (Lev 1:2; 27:34, 'for the children of Israel in mount Sinai').","direct (Lev 1:2; 27:34)","Stated by the book: the commandments the LORD commanded Moses for the children of Israel (27:34); holiness (11:44-45; 19:2). No purpose clause for the written book.","The children of Israel at Sinai (Lev 1:2; 27:34)."),
"Num":("The children of Israel in the wilderness and in the plains of Moab (Num 36:13).","direct (Num 36:13)","Stated by the book: the itinerary written by Moses at the LORD's command (33:2); the commandments given in the plains of Moab (36:13). No purpose clause for the whole book.","The children of Israel in the wilderness and the plains of Moab (Num 36:13)."),
"Deut":("All Israel in the plains of Moab in the fortieth year (Deut 1:1-5); the written law is to be read every seventh year to all Israel, including children and sojourners (31:9-13).","direct (Deut 1:1-5; 31:9-13)","'That they may hear, and that they may learn, and fear the LORD your God, and observe to do all the words of this law' (Deut 31:12-13); a witness against Israel (31:26).","All Israel in Moab in the fortieth year (Deut 1:1-5; 31:9-13).")}
YRS="years reckoned by the analyst from 1 Kgs 6:1 (480 years) with Solomon's fourth year c. 966 BC; Josephus, Antiquities 8.61, gives 592 years instead"
for b,(aud,basis,purp,bj) in AUD.items():
    f=P+b+'.json'; d=json.load(open(f)); C=[]
    def log(field,change,reason,src): C.append({"date":"2026-12-11","source":src,"field":field,"change":change,"reason":reason})
    for it in d['internal_testimony']:
        if it['ref'] in ('Deut 34:5-12','Gen 12:6','Gen 36:31'):
            it['bearing']='notes written from a standpoint after Moses (cited for post-Mosaic notes or later composition)'
    log('internal_testimony','Bearing of Deut 34:5-12, Gen 12:6, 36:31 corrected.','These verses do not say Moses wrote anything.','auditor (minor)')
    bb=[w for w in d['witnesses'] if 'Baba Bathra' in w['witness']][0]
    bb['states']="Baraita (14b): 'Moses wrote his own book and the portion of Balaam and Job. Joshua wrote the book which bears his name and [the last] eight verses of the Pentateuch.' The Gemara (15a) attaches the latter to R. Judah (or R. Nehemiah) and records R. Simeon's dissent: Moses wrote them 'with tears' at God's dictation."
    bb['link']='https://halakhah.com/bababathra/bababathra_14.html'; bb['date']='baraita, compiled c. AD 500 (14b-15a)'
    log('witnesses (Baba Bathra)','Baraita statement on Deut 34 added; 15a dissent attributed.','The baraita states it without qualification; the dispute is in the Gemara.','auditor (minor)')
    if not any('Melito' in w['witness'] for w in d['witnesses']):
        d['witnesses']+= [MEL,ORI,J861]
        log('witnesses','Melito (EH 4.26), Origen (EH 6.25) and Josephus Ant. 8.61 added, as fetched by the Former Prophets analyst.','Missing early Christian lists; Josephus conflicts with 1 Kgs 6:1.','auditor (minor/major)')
    d['conflicts']=[c.replace('Tiers 3-5','First-century writers, early Christian writers and Jewish tradition').replace('tier 6 (critical)','modern critical scholarship') for c in d['conflicts']]
    if not any('592' in c for c in d['conflicts']):
        d['conflicts'].append("1 Kgs 6:1 counts 480 years from the exodus to Solomon's fourth year; Josephus, Antiquities 8.61, counts 592. Any absolute date for the Mosaic period depends on which is followed. Recorded, not harmonized.")
    d['original_audience']={"summary":bj,"detail":aud,"basis":basis}
    d['purpose_then']={"summary":purp.split(';')[0][:160],"detail":purp}
    d['function_in_corpus']['summary']=d['function_in_corpus']['summary'].replace('Mal 4:4','Mal 4:4 (MT 3:22)')
    log('original_audience; purpose_then','Book-specific text replaces wording copied from Genesis.','The fields described Genesis, not this book.','auditor (major)')
    W=d['timeline']['written']; R=d['timeline']['read']
    lo={'Gen':-1446,'Exod':-1446,'Lev':-1445,'Num':-1445,'Deut':-1406}[b]
    W['positions']=[
      {"label":"Moses in the wilderness (attribution: Philo, Josephus, Baba Bathra; "+YRS+")","from":lo,"to":-1406,"tiers":"first-century writers; early versions and Jewish tradition (attribution); scripture, by analyst's reckoning (years)"},
      {"label":"Moses, on a 13th-century exodus (years: modern critical scholarship's dating of the exodus)","from":-1290 if b!='Deut' else -1210,"to":-1210,"tiers":"modern critical scholarship"},
      {"label":"Final form in the Persian period (critical position; holders not yet named in this record)","from":-539,"to":-400,"tiers":"modern critical scholarship"}]
    W['basis']="Envelope of the recorded positions. Latest bound: Qumran Torah manuscripts (dates to be cited) and the Greek translation of the Pentateuch, dated to the 3rd century BC by the Letter of Aristeas tradition and by scholarship (source to be added)."+(" Deuteronomy places the speeches and the writing of 'this law' in the fortieth year (Deut 1:3; 31:9, 24)." if b=='Deut' else "")
    R['positions']=[
      {"label":"Israel at Sinai and Moab (Deut 31:9-13); "+YRS,"from":lo,"to":-1406,"tiers":"scripture, by analyst's reckoning"},
      {"label":"Israel at Sinai and Moab, 13th-century reckoning","from":-1290 if b!='Deut' else -1210,"to":-1210,"tiers":"modern critical scholarship"},
      {"label":"First readers of the Persian-period final form; on this position Ezra's public reading (Neh 8:1-8) may be the first reception of the complete Torah","from":-539,"to":-400,"tiers":"scripture; modern critical scholarship"}]
    R['basis']="Mirrors the composition positions (first reception by the audience the text names)."
    for L in (W,R):
        fs=[p['from'] for p in L['positions']]; ts=[p['to'] for p in L['positions']]
        L['from']=None if None in fs else min(fs); L['to']=None if None in ts else max(ts)
    T=d['timeline']['then']
    for p in T['positions']:
        p['tiers']={'1 (inference)':"scripture, by analyst's reckoning",'6':'modern critical scholarship','not dated':'not dated'}.get(p['tiers'],p['tiers'])
    if b=='Exod':
        T['positions'][1]={"label":"13th-century setting (Moses' birth eighty years before the exodus, Exod 7:7)","from":-1370,"to":-1250,"tiers":"modern critical scholarship"}
        T['from']=-1526
    if b=='Gen': T['basis']+=" The lane is open at its start because the primeval history is undated."
    log('timeline','Mosaic years labelled as the analyst\'s reckoning, not attributed to ancient witnesses; read lane mirrors composition; lower bounds set per book; envelopes recomputed.','Philo, Josephus and Baba Bathra give no years; corpus-wide dating rule.','auditor (major)')
    for c in d['certainty']:
        c['tiers']=", ".join(TN.get(x.strip(),x.strip()) for x in c['tiers'].split(','))
    d['books_json']={"author":"Moses, according to later scripture and ancient tradition; the book itself names no author","certainty":"Ancient attribution well attested; the date of the final form is disputed","basis":"Later scripture calls the five books 'the law of Moses' (Josh 8:31; Neh 8:1; Mark 12:26). Philo and Josephus name Moses as writer of all five; Baba Bathra 14b assigns Deut 34:5-12 to Joshua, with a dissent in 15a; modern critical scholarship dates the final form centuries later.","audience":bj,"status":"Studied (Pass 1, checked): see the authorship and audience document"}
    log('books_json','Rewritten in plain prose without tier numbers.','jim: tiers to be explained in annotations, not in the main text.','jim, 2026-12-11')
    d.setdefault('corrections',[]).extend(C)
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
print('ok')
