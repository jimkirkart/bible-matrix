import json,sys,datetime
st=sys.argv[1] if len(sys.argv)>1 else None
now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
idx=json.load(open('/mnt/project-files/matrix/v2/data/index.json'))
it=json.load(open('/mnt/project-files/status/items/authorship.json'))
over=json.load(open('/home/user/auth/item_status.json')) if __import__('os').path.exists('/home/user/auth/item_status.json') else {}
items=[]
for c in idx['corpora']:
  for b in c['books']:
    d=json.load(open(f'/mnt/project-files/matrix/books-research/{b}.json'))
    tl=d['timeline']
    f=lambda l:f"{tl[l]['from']}..{tl[l]['to']}"
    s,res=over.get(b,("drafted, awaiting skeptical check",f"Record at /mnt/project-files/matrix/books-research/{b}.json"))
    items.append({"id":b,"book":b,"ref":b,"target":c['name'],"text":f"Author: {d['author']['summary']}. Audience: {d['original_audience']['summary']}. Transpired {f('then')}; Authored {f('written')}; Read {f('read')} (years, negative = BC).","status":s,"resolution":res,"link":"https://claude.ai/artifact/1WDaYb7L33KVxbTk2UwbHd"})
done=sum(1 for i in items if i['status'] in ('checked','complete'))
it.update({"updated":now,"items":items,"note":"One item per book of the expanded canon (86). 'Drafted' = Pass-1 record written; 'checked' = skeptical check returned and corrections applied."})
json.dump(it,open('/home/user/board/items_authorship.json','w'),ensure_ascii=False)
pr={"done":done,"total":len(items),"status":"in progress","updated":now,"next":sys.argv[2] if len(sys.argv)>2 else "","in_progress":sys.argv[1]}
json.dump(pr,open('/home/user/board/progress_authorship.json','w'),ensure_ascii=False)
print(done,len(items))
