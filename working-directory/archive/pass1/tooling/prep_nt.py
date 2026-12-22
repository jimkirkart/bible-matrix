import sys,glob,os,json,collections
src,out=sys.argv[1:3]
names={'61-Mt':'Matt','62-Mk':'Mark','63-Lk':'Luke','64-Jn':'John','65-Ac':'Acts','66-Ro':'Rom','67-1Co':'1Cor','68-2Co':'2Cor','69-Ga':'Gal','70-Eph':'Eph','71-Php':'Phil','72-Col':'Col','73-1Th':'1Thess','74-2Th':'2Thess','75-1Ti':'1Tim','76-2Ti':'2Tim','77-Tit':'Titus','78-Phm':'Phlm','79-Heb':'Heb','80-Jas':'Jas','81-1Pe':'1Pet','82-2Pe':'2Pet','83-1Jn':'1John','84-2Jn':'2John','85-3Jn':'3John','86-Jud':'Jude','87-Re':'Rev'}
for f in sorted(glob.glob(src+'/*.txt')):
    k=os.path.basename(f)[:-4]; b=names[k]
    V=collections.OrderedDict();L=collections.defaultdict(list)
    for line in open(f):
        p=line.split()
        ref=f'{b}.{int(p[0][2:4])}.{int(p[0][4:6])}'
        V.setdefault(ref,[]).append(p[3]); L[ref].append(p[6])
    pc=[];si=[]
    for r,ls in L.items():
        for i,l in enumerate(ls):
            if l in('ἵνα','ὅπως'): pc.append({'ref':r,'marker':'hina' if l=='ἵνα' else 'hopos'})
            if l=='ἐγώ' and i+1<len(ls) and ls[i+1]=='εἰμί': si.append({'ref':r,'formula':'ego eimi'})
    open(f'{out}/{b}.txt','w').write(''.join(f'{r}\t{" ".join(w)}\n' for r,w in V.items()))
    json.dump({'purpose_markers':pc,'self_id':si},open(f'{out}/{b}.markers.json','w'),ensure_ascii=False)
    print(b,len(V),len(pc),len(si),end='; ')
