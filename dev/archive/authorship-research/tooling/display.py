import json,re
P='/mnt/project-files/matrix/books-research/'
idx=json.load(open('/mnt/project-files/matrix/v2/data/index.json'))
TN={1:'scripture',2:'material evidence',3:'first-century writers',4:'early Christian writers to c. AD 300',5:'early versions and Jewish tradition',6:'modern critical scholarship',7:'apologetics',8:'modern religious writings'}
def yr(y): return 'not established' if y is None else (f"{-y} BC" if y<0 else f"AD {y}")
def rng(l):
    a,b=l.get('from'),l.get('to')
    if a is None and b is None: return 'not established'
    if a==b: return 'c. '+yr(a)
    if a is None: return 'by '+yr(b)+' (earlier limit not established)'
    if b is None: return 'from '+yr(a)+' (later limit not established)'
    if a<0 and b<0: return f"{-a}–{-b} BC"
    if a>0 and b>0: return f"AD {a}–{b}"
    return f"{yr(a)} – {yr(b)}"
def short(s,n=260):
    s=(s or '').strip(); return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+' …'
for c in idx['corpora']:
  for b in c['books']:
    f=P+b+'.json'; d=json.load(open(f)); notes=[]
    def add(attach,text,link=None,ver=None):
        notes.append({"n":len(notes)+1,"attach":attach,"text":text,"link":link,"verified":ver})
    for w in d.get('witnesses',[]):
        t=w.get('tier'); add('author',f"{w['witness']} ({w.get('date','date not given')}). Source type: {TN.get(t,str(t))}. {short(w.get('states'))} Evidence: {w.get('direct_or_inference','')}.",w.get('link'),w.get('verified'))
    for s in d.get('scholarship',[]):
        add('author',f"Scholarly position: {short(s.get('position'),200)} Held by: {short(s.get('holders'),150)}. Basis: {short(s.get('basis'),200)}",s.get('link'),s.get('verified'))
    for k in d.get('certainty',[]):
        add('certainty',f"{k['claim']}: confidence {k['confidence']}; {k['direct_or_inference']}; supported by {k['tiers']}.")
    tl=d['timeline']
    for lane,name in (('then','events'),('written','composition'),('read','first reception')):
        add('date',f"Dates of {name}: {tl[lane].get('basis','')}" + " Positions: "+"; ".join(f"{p['label']} ({rng(p)}; {p.get('tiers','')})" for p in tl[lane].get('positions',[])))
    add('audience',f"Basis for the first audience: {d['original_audience'].get('basis','')}")
    disp={"author":d['author']['summary'],"audience":d['original_audience']['summary'],"purpose":d['purpose_then']['summary'],"function":d['function_in_corpus']['summary'],
          "dates":f"Events: {rng(tl['then'])}. Written: {rng(tl['written'])}. First received: {rng(tl['read'])}.","notes":notes}
    d['display']=disp
    bj=d['books_json']
    bj['certainty']=re.sub(r'\b[Tt]iers? \d(-\d)?(, ?\d)*','',bj.get('certainty','')).strip(' ;,')
    bj['notes']=notes; bj['dates']=disp['dates']
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
print('ok')
