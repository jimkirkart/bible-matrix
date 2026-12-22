import json,re,copy,collections
D='/home/user/build/data';C=['torah','fp','lp','wr','nt','dc']
DATA={c:json.load(open(f'{D}/{c}.json')) for c in C}
E={e['id']:e for c in C for e in DATA[c]}
G=json.load(open(f'{D}/graph.json'))
DATE='2026-12-11';AUD='Independent audit, major finding'
def pv(r):
    b,c,v=r.split('.')[:3];return b,int(c),int(re.match(r'\d+',v).group())
def cover(ref):
    b,c,v=pv(ref);x=c*1000+v;out=[]
    for e in E.values():
        if e['book']!=b:continue
        _,c1,v1=pv(e['ref']);_,c2,v2=pv(e.get('end') or e['ref'])
        if c1*1000+v1<=x<=c2*1000+v2: out.append(e['id'])
    return out
def log(i,change,reason):
    E[i].setdefault('corrections',[]).append({'date':DATE,'source':AUD,'change':change,'reason':reason})
def link(i,ref):
    L=[l for l in E[i]['links'] if l['ref']==ref];assert len(L)==1,(i,ref,[l['ref'] for l in E[i]['links']]);return L[0]
def unhook(i,l):
    for t in l.get('to',[]):
        if t in E: E[t]['inbound']=[x for x in E[t].get('inbound',[]) if not (x.get('from')==i and x.get('type')==l['type'])]
        G['edges']=[ed for ed in G['edges'] if not (ed[0]==i and ed[1]==t)]
def hook(i,l):
    for t in l['to']:
        E[t].setdefault('inbound',[]).append({'from':i,'type':l['type'],'note':l['note']});G['edges'].append([i,t,l['type']])
def rmlink(i,ref,reason):
    l=link(i,ref);unhook(i,l);E[i]['links'].remove(l)
    log(i,f"Removed the {l['type']} link to {ref.replace('.',' ',1).replace('.',':')} (note was: \"{l['note']}\").",reason)
def renote(i,ref,note,reason):
    l=link(i,ref);old=l['note'];l['note']=note
    for t in l.get('to',[]):
        for x in E[t].get('inbound',[]):
            if x.get('from')==i: x['note']=note
    log(i,f"Corrected the wording quoted in the link to {ref.replace('.',' ',1).replace('.',':')} (was: \"{old}\"; now: \"{note}\").",reason)
def retarget(i,ref,new,note,reason):
    l=link(i,ref);old=dict(l);unhook(i,l);l['ref']=new;l['note']=note;l['to']=cover(new);assert l['to'],new;hook(i,l)
    log(i,f"Moved the {l['type']} link from {ref.replace('.',' ',1).replace('.',':')} to {new.replace('.',' ',1).replace('.',':')}, where the quoted wording stands (note was: \"{old['note']}\"; now: \"{note}\").",reason)
def setf(i,f,val,change,reason):
    E[i][f]=val;log(i,change,reason)
def addeval(i,ev,reason):
    E[i].setdefault('evaluations',[]).append(ev);log(i,f"Added the evaluation of {ev['of']} by {ev['evaluator']} ({ev['ref'].replace('.',' ',1).replace('.',':')}): {ev['note']}",reason)
def rmprio(i,reason):
    p=E[i].get('priority');assert p,i;E[i]['priority']=None
    log(i,f"Removed the priority statement recorded as a ranking (\"{p.get('heb')}\": {p.get('note')}).",reason)
def rmeval(i,of,reason):
    ev=[x for x in E[i].get('evaluations',[]) if x['of']==of];assert len(ev)==1,(i,of)
    E[i]['evaluations'].remove(ev[0]);log(i,f"Removed the evaluation of {of} attributed to the {ev[0]['evaluator']} (\"{ev[0]['note']}\").",reason)
def setclaim(i,new,reason):
    old=E[i]['claim'];E[i]['claim']=new;log(i,f"Corrected the claim (was: \"{old}\").",reason)
def setgloss(i,new,reason):
    old=E[i]['gloss'];E[i]['gloss']=new;log(i,f"Corrected the literal translation (was: \"{old}\").",reason)
def setdiv(i,new,reason):
    old=E[i].get('divergence');E[i]['divergence']=new;log(i,f"Corrected the textual divergence note (was: \"{old}\").",reason)
def setamb(i,new,reason):
    old=E[i].get('ambiguity');E[i]['ambiguity']=(old+' ' if old else '')+new;log(i,f"Added to the ambiguity note: \"{new}\"",reason)
def save():
    for c in C: json.dump(DATA[c],open(f'{D}/{c}.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump(G,open(f'{D}/graph.json','w'),ensure_ascii=False,separators=(',',':'))
