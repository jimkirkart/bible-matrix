import re,json,collections,difflib
BK={'Gen':'GEN','Exod':'EXO','Lev':'LEV','Num':'NUM','Deut':'DEU','Josh':'JOS','Judg':'JDG','1Sam':'1SA','2Sam':'2SA','1Kgs':'1KI','2Kgs':'2KI','Isa':'ISA','Jer':'JER','Ezek':'EZK','Hos':'HOS','Joel':'JOL','Amos':'AMO','Obad':'OBA','Jonah':'JON','Mic':'MIC','Nah':'NAM','Hab':'HAB','Zeph':'ZEP','Hag':'HAG','Zech':'ZEC','Mal':'MAL','Ps':'PSA','Job':'JOB','Prov':'PRO','Ruth':'RUT','Song':'SNG','Eccl':'ECC','Lam':'LAM','Esth':'EST','Dan':'DAN','Ezra':'EZR','Neh':'NEH','1Chr':'1CH','2Chr':'2CH'}
slots=collections.defaultdict(list)  # (book,ch)->[(v,text)]
for line in open('/tmp/dl/jps.tsv',encoding='utf-8'):
    ref,_,t=line.rstrip('\n').partition('\t')
    b,cv=ref.split(' ');c,v=cv.split(':');slots[(b,int(c))].append((int(v),t.strip()))
MK=re.compile(r"\((\d+)-(\d+)\)\s*")
def segs(b,c):
    out=[]
    for v,t in slots[(b,c)]:
        if not t:continue
        parts=MK.split(t)  # [pre, c,v, text, c,v, text...]
        if parts[0].strip(): out.append(parts[0].strip())
        for i in range(1,len(parts),3):
            s=parts[i+2].strip()
            if s: out.append(s)
    return out
def wlc(code):
    d=collections.OrderedDict()
    for line in open(f'/tmp/work/text/{code}.txt',encoding='utf-8'):
        if '\t' in line:
            k=line.split('\t',1)[0];_,c,v=k.split('.');d.setdefault(int(c),[]).append(v)
    return d
def labelled(b):
    L=collections.OrderedDict()  # (c,v)->[texts]
    SL={}
    for (bb,c),arr in slots.items():
        if bb!=b:continue
        for v,t in arr:
            if not t:continue
            parts=MK.split(t)
            if parts[0].strip(): L.setdefault((c,v),[]).append(parts[0].strip())
            for i in range(1,len(parts),3):
                s=parts[i+2].strip()
                if s: L.setdefault((int(parts[i]),int(parts[i+1])),[]).append(s)
            SL[(c,v)]=t
    return L,SL
def build(code):
    b=BK[code];L,SL=labelled(b);W=wlc(code);E={};miss=[];multi=[]
    for c,vs in W.items():
        if (code,c) in (('Exod',20),('Deut',5)):
            for v in vs:
                t=SL.get((c,int(v)),'');E[f'{c}.{v}']=MK.sub('',t).strip() or None
            continue
        for v in vs:
            x=L.get((c,int(v)))
            if not x: miss.append(f'{code}.{c}.{v}');E[f'{c}.{v}']=None;continue
            if len(x)>1: multi.append((f'{code}.{c}.{v}',x))
            E[f'{c}.{v}']=' '.join(x)
    return E,miss,multi
