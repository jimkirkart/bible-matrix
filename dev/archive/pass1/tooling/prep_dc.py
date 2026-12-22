# Prepare Deuterocanon / extended-canon texts: Greek from Swete (OGL/First1KGreek via nathans/lxx-swete, CC BY-SA),
# English-only for 2 Esdras (KJVA), 1 Enoch and Jubilees (R. H. Charles, via scrollmapper deuterocanonical).
import collections,json,re,unicodedata
S='/tmp/src/swete';W='/tmp/work/text'
def load(f):
    vs=collections.OrderedDict()
    for l in open(f'{S}/{f}.txt',encoding='utf-8'):
        k,_,w=l.rstrip('\n').partition(' ');vs.setdefault(k,[]).append(w)
    out=collections.OrderedDict()
    for k,ws in vs.items():
        _,c,v=k.split('.');t=' '.join(ws);t=re.sub(r'^[⁰-₟¹²³⁴-⁹₀-₉]+','',t).strip()
        out[(c,v)]=unicodedata.normalize('NFC',t)
    return out
books=[]
def emit(code,pairs):
    lines=[];pm=[];sid=[]
    for (c,v),t in pairs:
        k=f'{code}.{c}.{v}';lines.append(f'{k}\t{t}\n')
        ws=[re.sub(r'[^\w]','',w).lower() for w in t.split()]
        for w in ws:
            if w in('ἵνα','ινα'): pm.append({'ref':k,'marker':'hina'})
            if w in('ὅπως','οπως'): pm.append({'ref':k,'marker':'hopos'})
        for i in range(len(ws)-1):
            if ws[i]=='ἐγώ' and ws[i+1] in('εἰμι','εἰμί'): sid.append({'ref':k,'marker':'ego_eimi'})
    open(f'{W}/{code}.txt','w').writelines(lines)
    json.dump({'purpose_markers':pm,'self_id':sid},open(f'{W}/{code}.markers.json','w'),ensure_ascii=False)
    books.append((code,len(lines)));return lines
def simple(code,f,fix=None):
    d=load(f);pairs=[]
    for (c,v),t in d.items():
        if fix: c,v=fix(c,v)
        pairs.append(((c,v),t))
    emit(code,pairs)
simple('Tob','21.Tobias');simple('Jdt','20.Judith')
simple('EsthGk','19.Esther',lambda c,v:('0',v) if c=='prologue' else (c,v))
simple('Wis','33.Sapientia_Salomonis',lambda c,v:(str(int(c)-1),v) if int(c)>=16 else (c,v))
simple('Sir','34.Ecclesiasticus',lambda c,v:('0','1') if c=='0' else (c,v))
simple('Bar','50.Baruch');simple('EpJer','52.Epistula_Jeremiae',lambda c,v:('1',v))
d=load('57.Daniel_Theodotionis_versio');emit('PrAzar',[(k,t) for k,t in d.items() if k[0]=='3' and 24<=int(k[1])<=90])
simple('Sus','55.Susanna_Theodotionis_versio');simple('Bel','59.Bel_et_Draco_Theodotionis_versio')
simple('1Macc','23.Machabaeorum_i');simple('2Macc','24.Machabaeorum_ii');simple('3Macc','25.Machabaeorum_iii');simple('4Macc','26.Machabaeorum_iv')
simple('1Esd','17.Esdras_A')
d=load('27.Psalmi');emit('Ps151',[(('1',v),t) for (c,v),t in d.items() if c=='151'])
d=load('28.Odae');print('odae keys',[k for k in d if k[0] in('12',)][:20], list(d)[-25:-10])
emit('PrMan',[(('1',v),t) for (c,v),t in d.items() if c=='8' and v!='20'])
# English-only books
def md(path,code):
    s=open(path,encoding='utf-8').read();parts=re.split(r'\*\*\[(\d+):(\d+)\]\*\*',s);pairs=[]
    for i in range(1,len(parts),3):
        t=re.sub(r'\s+',' ',parts[i+2]).strip();pairs.append(((parts[i],parts[i+1]),t))
    seen=set();pairs=[p for p in pairs if not (p[0] in seen or seen.add(p[0]))]
    emit(code,pairs);return pairs
md('/tmp/src/ext/1-enoch.md','1En');md('/tmp/src/ext/book-of-jubilees.md','Jub')
K=json.load(open('/tmp/src/en/KJVA.json'));kb={b['name']:b for b in K['books']}
emit('2Esd',[((str(c['chapter']),str(v['verse'])),v['text'].strip()) for c in kb['II Esdras']['chapters'] for v in c['verses']])
print(books, sum(n for _,n in books))
