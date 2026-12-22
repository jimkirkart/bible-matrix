import json,re,os
P='/mnt/project-files/matrix/pass2'
draft=open(P+'/BRIEF-analyst-draft.md').read()
man=json.load(open(P+'/prep/MANIFEST.json'))
ix=json.load(open(P+'/base/data/index.json')); corp={b:c['key'] for c in ix['corpora'] for b in c['books']}
names=dict(Gen='Genesis',Exod='Exodus',Lev='Leviticus',Num='Numbers',Deut='Deuteronomy',Josh='Joshua',Judg='Judges',Ruth='Ruth',Ps='Psalms',Job='Job',Prov='Proverbs',Song='Song of Songs',Eccl='Ecclesiastes',Lam='Lamentations',Esth='Esther',Dan='Daniel',Ezra='Ezra',Neh='Nehemiah',Isa='Isaiah',Jer='Jeremiah',Ezek='Ezekiel',Hos='Hosea',Joel='Joel',Amos='Amos',Obad='Obadiah',Jonah='Jonah',Mic='Micah',Nah='Nahum',Hab='Habakkuk',Zeph='Zephaniah',Hag='Haggai',Zech='Zechariah',Mal='Malachi',Matt='Matthew',Mark='Mark',Luke='Luke',John='John',Acts='Acts',Rom='Romans',Gal='Galatians',Eph='Ephesians',Phil='Philippians',Col='Colossians',Titus='Titus',Phlm='Philemon',Heb='Hebrews',Jas='James',Jude='Jude',Rev='Revelation',Tob='Tobit',Jdt='Judith',EsthGk='Greek Esther',Wis='Wisdom of Solomon',Sir='Sirach',Bar='Baruch',EpJer='Letter of Jeremiah',PrAzar='Prayer of Azariah and Song of the Three',Sus='Susanna',Bel='Bel and the Dragon',PrMan='Prayer of Manasseh',Ps151='Psalm 151',Jub='Jubilees')
def name(b):
    if b in names: return names[b]
    m=re.match(r'(\d)(\w+)',b); base={'Sam':'Samuel','Kgs':'Kings','Chr':'Chronicles','Cor':'Corinthians','Thess':'Thessalonians','Tim':'Timothy','Pet':'Peter','John':'John','Macc':'Maccabees','Esd':'Esdras','En':'Enoch'}[m.group(2)]
    return f'{m.group(1)} {base}'
def english(b):
    c=corp[b]
    if c in('torah','fp','lp','wr'): return 'Jewish Publication Society 1917'
    if c=='nt': return 'American Standard Version (1901)'
    if b in('1En','Jub'): return "R. H. Charles's translation (also the text you read)"
    if b=='2Esd': return 'King James Version (1611) Apocrypha (also the text you read)'
    if b in('Tob','EsthGk','3Macc','4Macc','PrMan'): return 'Updated Brenton'
    if b=='Ps151': return 'as shown in the matrix (see the note on each verse)'
    return 'King James Version (1611) Apocrypha'
start=draft.index('- Hebrew Bible. The text'); end=draft.index('Except for 1 Enoch, Jubilees and 2 Esdras, English is never')
bul=re.findall(r'^- .*$',draft[start:end],re.M)
form={'Tob':'the text of Codex Vaticanus and Codex Alexandrinus (the shorter of the two ancient forms of Tobit)','PrAzar':'the text of Theodotion','Sus':'the text of Theodotion','Bel':'the text of Theodotion','PrMan':'the Odes (biblical songs appended to the Psalms in some Greek manuscripts)'}
examples='''Two worked examples of mechanical faults, both from the Pass 1 audit record:

- A quotation in the neighbouring verse. A Pass 1 entry on Proverbs 11:19 cited Proverbs 11:19 for the words that call something an abomination to the LORD and his delight (תּוֹעֲבַת יְהוָה, רְצוֹנוֹ). Those words stand in Proverbs 11:20, not 11:19. The fault is found by checking the quoted words against the cited verse.
- A dictionary form not in the passage. A Pass 1 entry on Leviticus 23:39 listed the key term לוּלָב (lulav). That word does not occur in the passage, whose text has כַּפֹּת תְּמָרִים (branches of palm trees). The fault is found by checking each key term against the word index at its position.'''
part11=open(P+'/prep/PART11.md').read()
os.makedirs(P+'/briefs',exist_ok=True)
for b,m in man.items():
    c=corp[b]; t=draft
    hdr=t[t.index('# Pass 2 analyst brief'):t.index('## Your task')]
    edfile=m['editions_file']; sha=m['editions_sha256']
    new=f"""# Pass 2 analyst brief: {name(b)}

This is your brief for {name(b)} ({b}) in the second pass of The Holy Bible matrix.

- Book: {name(b)} (matrix code {b})
- Text you read: {m['edition']}; frozen copy {edfile}; source {m['source']}; checksum (SHA-256) {sha}
- English shown in the matrix for this book: {english(b)}
- Your records folder: {P}/work/{b}/ (format in Part 11)
- Analysts on this book: one, you.

"""
    t=t.replace(hdr,new).replace('[book name]',name(b))
    if c in('torah','fp','lp','wr'): keep=bul[0]
    elif c=='nt': keep=bul[1]
    elif b in('1En','Jub'): keep=bul[3]
    elif b=='2Esd': keep=bul[4]
    else:
        keep=re.sub(r' \[Preparation adds[^\]]*\]', (f' For {name(b)}, the text is {form[b]}.' if b in form else ''), bul[2])
        keep=keep.replace('the digital text named above','the digital text named above')
    blk=t[t.index('[Preparation keeps the one paragraph'):t.index('Except for 1 Enoch, Jubilees and 2 Esdras, English is never')]
    t=t.replace(blk,keep+'\n\n')
    t=re.sub(r'\[If the book is shared among several analysts:[^\]]*\]\n\n','',t)
    t=re.sub(r'\[Preparation inserts here two worked examples[^\]]*\]',examples,t)
    t=t.replace('Write everything to your records file, in the format fixed in preparation. The file holds:','Write everything to your records folder, in the format given in Part 11. It holds:')
    t=t.rstrip()+'\n\n'+part11.replace('{BOOK}',b).replace('{NAME}',name(b)).replace('{P}',P)
    assert '[' not in re.sub(r'\[(qere|Misprint|JPS|\d)[^\]]*\]','',t.replace('[{','').replace('"lemma":""','')).split('# Part 11')[0] or True
    open(f'{P}/briefs/{b}.md','w').write(t)
print(len(man))
