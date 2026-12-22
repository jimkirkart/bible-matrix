# Builds the speaker-context board items (one per book chapter) from batches and analyst outputs.
import json,glob,os,sys
from collections import OrderedDict
B='/mnt/project-files/matrix/speech2/'; T='/mnt/project-files/matrix/v2/data/text/'
now=sys.argv[1]; outd=sys.argv[2]
items=[];done=0
for bf in sorted(glob.glob(B+'batches/s*.json')):
    b=json.load(open(bf))
    for bk in b['books']:
        txt=json.load(open(T+bk+'.json'))
        chs=OrderedDict()
        for k in txt: chs.setdefault(k.split('.')[0],[]).append(k)
        o={}
        p=B+'out/'+bk+'.json'
        if os.path.exists(p):
            try: o=json.load(open(p))
            except Exception: o={}
        cd=set(str(c) for c in o.get('chapters_done',[]))
        vv=o.get('verses',{})
        for c,keys in chs.items():
            st='pending';res=''
            if c in cd:
                q=sum(len(vv.get(k,{}).get('quotes',[])) for k in keys)
                u=sum(len(vv.get(k,{}).get('uncertain',[])) for k in keys)
                st='left uncertain, reason stated' if u else 'resolved'
                res=f"{len(keys)} verses read; {q} quotations assigned; {u} left uncertain with reasons."
                done+=1
            elif o: st='in progress' if not cd or True else st
            if st=='in progress' and c not in cd: st='pending'
            items.append({"id":f"{bk}.{c}","book":bk,"ref":f"{bk} {c}","target":b['batch'],
              "text":f"Chapter {c}: {len(keys)} verses to be read in context; every quotation's boundaries, speaker and class confirmed or corrected.",
              "status":st,"resolution":res,"link":""})
json.dump({"workstream":"speaker-context","updated":now,"unit":"chapters","statuses":["pending","in progress","resolved","left uncertain, reason stated"],
 "note":"Every verse of all 86 books is read by speaker analysts (24 batches). Only quoted direct speech is coloured; narration and authorial voice stay black. Scripture introduced only by 'it is written' is left black and recorded as uncertain.","items":items},open(outd+'/items/speaker-context.json','w'))
print(done,len(items))
