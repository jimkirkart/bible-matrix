import json,glob,os,sys
B='/mnt/project-files/matrix/evidence2/'; now=sys.argv[1]; outd=sys.argv[2]
items=[];done=0
for bf in sorted(glob.glob(B+'batches/e*.json')):
    b=json.load(open(bf)); o={}
    p=B+'out/'+b['batch']+'.json'
    if os.path.exists(p):
        try: o={(x['id'],x['idx']):x for x in json.load(open(p))['pairs']}
        except Exception: o={}
    for q in b['pairs']:
        m=q['meta']; r=o.get((q['id'],q['idx']))
        st='pending';res=''
        if r:
            done+=1
            st={'remove':'removed','cultural_parallel':'reclassified as cultural parallel'}.get(r['relation'],'reviewed' if not r.get('changed') else 'revised')
            res=f"{m.get('relation')} → {r['relation']}. {r.get('reason','')}"
        items.append({"id":f"{q['id']}#{q['idx']}","book":q['id'].split('.')[0],"ref":q['id'],"target":m.get('name',m.get('key')),
          "text":f"{m.get('relation')}: {m.get('note','')[:300]}","status":st,"resolution":res,
          "link":"https://claude.ai/artifact/5sGz7d3ECLxMHxnxtHDL5d#e-"+q['id'].replace('.','-')})
json.dump({"workstream":"evidence","updated":now,"unit":"evidence pairs (Torah)","statuses":["pending","reviewed","revised","reclassified as cultural parallel","removed"],
 "note":"Every Torah evidence pair is re-read under the owner's rule: corroborates/complicates/silent only for historical and material claims; ancient Near Eastern myths and religious texts are contemporary cultural parallels, shown in footnotes.","items":items},open(outd+'/items/evidence.json','w'),ensure_ascii=False)
json.dump({"done":done,"total":len(items),"status":"in progress","updated":now,"next":"Apply the reclassifications, move evidence to footnotes, then assess the later corpora under the same rule.","in_progress":f"Four evidence analysts re-reviewing all {len(items)} Torah pairs entry by entry; {done} reviewed."},open(outd+'/progress/evidence.json','w'))
print(done,len(items))
