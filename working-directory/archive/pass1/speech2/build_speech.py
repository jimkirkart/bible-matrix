# Builds data/speech/<Book>.json from the speaker analysts' outputs (speech2/out/<Book>.json).
# Each quote's exact substring is located in the verse's English (searching forward from the previous match).
# Output per verse: [[start,end,class,speaker]]. Report of unlocated quotes and uncertain counts.
import json,glob,os,sys,collections
OUT,TXT,DST=sys.argv[1],sys.argv[2],sys.argv[3]
CL={'god','jesus','prophet','apostle','human','collective','other_being','collective_spirit'}
rep={'missing':[],'badclass':[],'overlap':[],'books':{}}
for f in sorted(glob.glob(OUT+'/*.json')):
    d=json.load(open(f)); b=d['book'] if d.get('book') else os.path.basename(f)[:-5]
    b=os.path.basename(f)[:-5]
    T=json.load(open(f'{TXT}/{b}.json')); res={}; cnt=collections.Counter(); unc=0
    miss=[k for k in T if k not in d['verses']]
    for k,v in d['verses'].items():
        if k not in T: continue
        en=T[k][1] if T[k][1] is not None else (T[k][0] or ''); spans=[]; pos=0
        for q in v.get('quotes',[]):
            t=q['text']; c=q['class']; c='jesus' if c=='christ' else c
            if c not in CL: rep['badclass'].append([b,k,c]); continue
            i=en.find(t,pos)
            if i<0: i=en.find(t)
            if i<0: rep['missing'].append([b,k,t[:60]]); continue
            spans.append([i,i+len(t),c,q.get('speaker','')]); pos=i+len(t); cnt[c]+=1
        spans.sort()
        clean=[]
        for s in spans:
            if clean and s[0]<clean[-1][1]: rep['overlap'].append([b,k]); continue
            clean.append(s)
        if clean: res[k]=clean
        unc+=len(v.get('uncertain',[]))
    json.dump(res,open(f'{DST}/{b}.json','w'),ensure_ascii=False,separators=(',',':'))
    rep['books'][b]={'complete':d.get('complete'),'verses_missing':len(miss),'quotes':dict(cnt),'uncertain':unc}
json.dump(rep,open('/tmp/sp2/report.json','w'),indent=1)
print(len(rep['books']),'books; missing quotes',len(rep['missing']),'badclass',len(rep['badclass']),'overlaps',len(rep['overlap']))
print('incomplete',[b for b,x in rep['books'].items() if not x['complete'] or x['verses_missing']])
tot=collections.Counter();u=0
for x in rep['books'].values(): tot.update(x['quotes']); u+=x['uncertain']
print(sum(tot.values()),dict(tot),'uncertain',u)
