import json,re,sys
P='/mnt/project-files/matrix/books-research/'
idx=json.load(open('/mnt/project-files/matrix/v2/data/index.json'))
TN={1:'scripture',2:'material evidence',3:'first-century writers',4:'early Christian writers to c. AD 300',5:'early versions and Jewish tradition',6:'modern critical scholarship',7:'apologetics',8:'modern religious writings'}
def esc(s): return (s or '').replace('[','(').replace(']',')').replace('|','/').replace('\n',' ').strip()
def lk(t,l): return f"[{esc(t)}]({l})" if l else esc(t)
def short(s,n):
    s=esc(s); return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+' …'
out={}
for c in idx['corpora']:
    md=[f"## {c['name']}: book records\n"]
    for b in c['books']:
        d=json.load(open(P+b+'.json')); fn=[]; k=0
        def note(t):
            nonlocal_k=len(fn)+1; fn.append(f"[^{b}{nonlocal_k}]: {t}"); return f"[^{b}{nonlocal_k}]"
        wn=[]
        for w in d.get('witnesses',[])[:8]:
            vv=str(w.get('verified') or ''); v='' if vv=='fetched' else (' (Link opened: '+esc(vv[8:])+'.)' if vv.startswith('fetched;') else (' Link not yet opened.' if w.get('link') else ' No link located yet.'))
            wn.append(note(f"{lk(w['witness'],w.get('link'))} ({esc(w.get('date',''))}; {TN.get(w.get('tier'),'')}): {short(w.get('states'),220)}{v}"))
        for s in d.get('scholarship',[])[:4]:
            wn.append(note(f"{lk('Scholarly position',s.get('link'))}: {short(s.get('position'),160)} ({short(s.get('holders'),100)})."))
        cert="; ".join(f"{esc(x['claim'])}: {esc(x['confidence'])}, {esc(x['direct_or_inference']).lower()}, from {esc(x['tiers'])}" for x in d.get('certainty',[])[:5])
        cn=note("Certainty by claim: "+cert+".") if cert else ''
        tl=d['timeline']
        dn=note("Basis of the dates. Events: "+short(tl['then'].get('basis'),300)+" Composition: "+short(tl['written'].get('basis'),300)+" First reception: "+short(tl['read'].get('basis'),200))
        an=note("Basis: "+short(d['original_audience'].get('basis'),250))
        name=d.get('name',b)
        md.append(f"### {esc(name)}\n")
        md.append(f"**Author.** {esc(d['author']['summary'])}{''.join(wn)}\n")
        md.append(f"**Dates.** {esc(d['display']['dates'])}{dn}\n")
        md.append(f"**First audience.** {esc(d['original_audience']['summary'])}{an}\n")
        md.append(f"**Purpose in its own setting.** {esc(d['purpose_then']['summary'])}\n")
        md.append(f"**Function within the whole.** {esc(d['function_in_corpus']['summary'])}\n")
        md.append(f"**Certainty.** {esc(d['books_json'].get('certainty',''))}{cn}\n")
        un=d.get('unresolved',[])
        if un: md.append(f"**Open questions ({len(un)}).** "+"; ".join(short(u,160) for u in un[:3])+(" (and others in the record)." if len(un)>3 else ".")+"\n")
        md.append("\n".join(fn)+"\n")
    out[c['key']]="\n".join(md)
json.dump(out,open('/home/user/auth/docmd.json','w'),ensure_ascii=False)
for k,v in out.items(): print(k,len(v))
