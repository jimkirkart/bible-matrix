import json,glob,os,sys
B='/mnt/project-files/matrix/kinds/'; now=sys.argv[1]; outd=sys.argv[2]
items=[];done=0
for bf in sorted(glob.glob(B+'batches/k*.json')):
    b=json.load(open(bf)); o={}
    p=B+'out/'+b['batch']+'.json'
    if os.path.exists(p):
        try: o=json.load(open(p)).get('claims',{})
        except Exception: o={}
    for i in b['ids']:
        r=o.get(i); st='pending'; res=''
        if r: done+=1; st='resolved'; res=f"{r.get('kind')}{' (also '+', '.join(r['also'])+')' if r.get('also') else ''}; marker: {r.get('marker','')}"
        items.append({"id":i,"book":i.split('.')[0],"ref":i,"target":b['batch'],"text":"Kind of claim to be assigned from the original text","status":st,"resolution":res,"link":"https://claude.ai/artifact/5sGz7d3ECLxMHxnxtHDL5d#e-"+i.replace('.','-')})
json.dump({"workstream":"claim-kinds","updated":now,"unit":"claims","statuses":["pending","in progress","resolved","left uncertain, reason stated"],"note":"Each claim's kind (the speech act the text performs) is assigned by analysts reading the original, claim by claim.","items":items},open(outd+'/items/claim-kinds.json','w'),ensure_ascii=False)
json.dump({"done":done,"total":len(items),"status":"in progress" if done<len(items) else "complete","updated":now,"next":"Apply the kinds, add the filter, publish.","in_progress":f"14 kind analysts reading every claim in the original; {done} of {len(items)} assigned."},open(outd+'/progress/claim-kinds.json','w'))
print(done,len(items))
