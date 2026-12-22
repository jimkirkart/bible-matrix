import sys,json,os
W='/tmp/work'; prefix=sys.argv[1]; books=sys.argv[2].split(','); target=int(sys.argv[3])*1024
chunks=[];cur=[];size=0;curm={'purpose_markers':[],'self_id':[]}
def flush():
    global cur,size,curm
    if not cur: return
    cid=f'{prefix}{len(chunks)+1:02d}'
    open(f'{W}/chunks/{cid}.txt','w').writelines(cur)
    refs=set(l.split('\t')[0] for l in cur)
    m={k:[x for x in v if x['ref'] in refs] for k,v in curm.items()}
    json.dump(m,open(f'{W}/chunks/{cid}.markers.json','w'),ensure_ascii=False)
    chunks.append((cid,cur[0].split('\t')[0],cur[-1].split('\t')[0],len(cur),size//1024))
    cur=[];size=0
for b in books:
    lines=open(f'{W}/text/{b}.txt').readlines(); mk=json.load(open(f'{W}/text/{b}.markers.json'))
    for k in curm: curm[k]+=mk.get(k,[])
    bych={}
    for l in lines: bych.setdefault(l.split('\t')[0].split('.')[1],[]).append(l)
    for ch,ls in bych.items():
        s=sum(len(l.encode()) for l in ls)
        if size and size+s>target: flush()
        cur+=ls;size+=s
    # book boundary: flush if chunk is reasonably big, else keep grouping small books
    if size>target*0.6: flush()
flush()
for c in chunks: print(*c)
json.dump(chunks,open(f'{W}/chunks/{prefix}.plan.json','w'))
