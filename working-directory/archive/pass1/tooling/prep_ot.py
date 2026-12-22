import sys,re,json,xml.etree.ElementTree as ET
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
src,outdir=sys.argv[1],sys.argv[2]; books=sys.argv[3].split(',')
acc=re.compile('[֑-ֽ֯׀׃]')
purpose={'4616':'lemaan','5668':'baavur','1115':'lebilti'}
for b in books:
    root=ET.parse(f'{src}/{b}.xml').getroot(); lines=[];pc=[];fo=[]
    for v in root.iter(NS+'verse'):
        vid=v.get('osisID'); toks=[];lem=[]
        for el in v:
            if el.tag==NS+'w':
                toks.append(acc.sub('',''.join(el.itertext())).replace('/','')); lem.append(el.get('lemma',''))
            elif el.tag==NS+'seg':
                ty=el.get('type')
                if ty=='x-maqqef' and toks: toks[-1]+='־'
                elif ty=='x-pe': toks.append('{P}')
                elif ty=='x-samekh': toks.append('{S}')
        txt=' '.join(toks).replace('־ ','־'); lines.append(f'{vid}\t{txt}')
        for i,l in enumerate(lem):
            nums=re.findall(r'\d+',l)
            for n in nums:
                if n in purpose: pc.append({'ref':vid,'marker':purpose[n]})
            if ('589' in nums or '595' in nums) and i+1<len(lem) and '3068' in re.findall(r'\d+',lem[i+1]): fo.append({'ref':vid,'formula':'ani/anokhi YHWH'})
    open(f'{outdir}/{b}.txt','w').write('\n'.join(lines)+'\n')
    json.dump({'purpose_markers':pc,'self_id':fo},open(f'{outdir}/{b}.markers.json','w'),ensure_ascii=False)
    print(b,len(lines),len(pc),len(fo))
