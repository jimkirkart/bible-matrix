import sys,re,json,xml.etree.ElementTree as ET
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
src,outdir=sys.argv[1],sys.argv[2]
books=['Gen','Exod','Lev','Num','Deut']
acc=re.compile('[֑-ֽ֯׀׃]')  # cantillation, meteg, paseq, sof pasuq
purpose={'4616':'lemaan','5668':'baavur','1115':'lebilti'}
pc=[];formula=[]
for b in books:
    root=ET.parse(f'{src}/{b}.xml').getroot()
    lines=[]
    for v in root.iter(NS+'verse'):
        vid=v.get('osisID'); toks=[];lem=[]
        for el in v:
            if el.tag==NS+'w':
                t=acc.sub('',''.join(el.itertext())).replace('/','')
                toks.append(t); lem.append(el.get('lemma',''))
            elif el.tag==NS+'seg':
                ty=el.get('type')
                if ty=='x-maqqef': toks[-1]+='־' if toks else ''
                elif ty=='x-pe': toks.append('{P}')
                elif ty=='x-samekh': toks.append('{S}')
        txt=' '.join(toks).replace('־ ','־')
        lines.append(f'{vid}\t{txt}')
        for i,l in enumerate(lem):
            nums=re.findall(r'\d+',l)
            for n in nums:
                if n in purpose: pc.append({'ref':vid,'marker':purpose[n],'heb':txt})
            if '589' in nums or '595' in nums:
                if i+1<len(lem) and '3068' in re.findall(r'\d+',lem[i+1]): formula.append({'ref':vid,'formula':'ani/anokhi YHWH','heb':txt})
    open(f'{outdir}/{b}.txt','w').write('\n'.join(lines)+'\n')
json.dump(pc,open(f'{outdir}/purpose_clauses.json','w'),ensure_ascii=False,indent=0)
json.dump(formula,open(f'{outdir}/ani_yhwh.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(Counter((p['ref'].split('.')[0],p['marker']) for p in pc)); print(Counter(f['ref'].split('.')[0] for f in formula))
