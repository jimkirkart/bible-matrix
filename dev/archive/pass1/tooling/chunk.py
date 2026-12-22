import json,sys
W='/tmp/work'
chunks=[('T01','Gen',1,1,11,32),('T02','Gen',12,1,25,18),('T03','Gen',25,19,36,43),('T04','Gen',37,1,50,26),
('T05','Exod',1,1,18,27),('T06','Exod',19,1,31,18),('T06b','Exod',32,1,40,38),('T07','Lev',1,1,16,34),('T08','Lev',17,1,27,34),
('T09','Num',1,1,10,10),('T10','Num',10,11,21,35),('T10b','Num',22,1,36,13),('T11','Deut',1,1,11,32),('T12','Deut',12,1,26,19),('T13','Deut',27,1,34,12)]
pc=json.load(open(f'{W}/text/purpose_clauses.json'));fo=json.load(open(f'{W}/text/ani_yhwh.json'))
def key(r):
    b,c,v=r.split('.');return (b,int(c),int(v))
for cid,b,c1,v1,c2,v2 in chunks:
    lines=[l for l in open(f'{W}/text/{b}.txt') if (lambda k:(k[1],k[2])>=(c1,v1) and (k[1],k[2])<=(c2,v2))(key(l.split('\t')[0]))]
    open(f'{W}/chunks/{cid}.txt','w').writelines(lines)
    inr=lambda r:key(r)[0]==b and (c1,v1)<=key(r)[1:]<=(c2,v2)
    json.dump({'purpose_markers':[p for p in pc if inr(p['ref'])],'ani_yhwh':[f for f in fo if inr(f['ref'])]},open(f'{W}/chunks/{cid}.markers.json','w'),ensure_ascii=False,indent=1)
    print(cid,b,f'{c1}:{v1}-{c2}:{v2}',len(lines),'verses',sum(len(l.encode()) for l in lines)//1024,'KB')
