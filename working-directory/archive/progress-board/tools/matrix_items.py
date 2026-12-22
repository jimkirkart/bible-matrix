"""Regenerate the matrix thread's item and progress files for the progress board.
Usage: python3 -I matrix_items.py <data_dir> <out_dir> <iso_time>"""
import json,glob,sys,re
D,O,NOW=sys.argv[1:4]
C=['torah','fp','lp','wr','nt','dc']
E={e['id']:e for c in C for e in json.load(open(f'{D}/{c}.json'))}
SI='/mnt/project-files/status/items'
def L(i): return 'https://claude.ai/artifact/5sGz7d3ECLxMHxnxtHDL5d#e-'+i.replace('.','-')
OPS={}
for f in glob.glob('/mnt/project-files/audit/fixes/*.ops.json'):
    for op in json.load(open(f))['ops']: OPS.setdefault(op.get('id'),[]).append(op)
def save(w,items,statuses,unit,note,done_st,inprog,nxt,status):
    json.dump({'workstream':w,'updated':NOW,'unit':unit,'statuses':statuses,'note':note,'items':items},open(f'{O}/items/{w}.json','w'),ensure_ascii=False)
    done=sum(1 for x in items if x['status'] in done_st)
    json.dump({'done':done,'total':len(items),'status':status if done<len(items) else 'complete','updated':NOW,'next':nxt,'in_progress':inprog},open(f'{O}/progress/{w}.json','w'),ensure_ascii=False)
    return done,len(items)
# fix-minors
d=json.load(open(f'{SI}/fix-minors.json'))
for it in d['items']:
    e=E.get(it['ref']);logs=[c for c in (e or {}).get('corrections',[]) if c['source']=='Independent audit, minor finding']
    nc=[o for o in OPS.get(it['ref'],[]) if o['op']=='nochange']
    if logs: it['status']='corrected';it['resolution']=' | '.join(c['change']+' Reason: '+c['reason'] for c in logs)[:4000]
    elif nc: it['status']='no change needed';it['resolution']=' | '.join(o['reason'] for o in nc)[:2000]
r1=save('fix-minors',d['items'],d['statuses'],d['unit'],d['note'],{'corrected','no change needed'},'All ten analyst batches returned; their corrections are applied and published.','Remaining work moves to the follow-on workstreams.','in progress')
# doubtful links
d=json.load(open(f'{SI}/doubtful-links.json'))
for it in d['items']:
    i,t=it['ref'],it['target'];ops=[o for o in OPS.get(i,[]) if o.get('ref')==t]
    e=E.get(i);cur=[l for l in (e or {}).get('links',[]) if l['ref']==t]
    kinds={o['op'] for o in ops}
    if 'rmlink' in kinds: it['status']='removed'
    elif 'retarget' in kinds: it['status']='moved'
    elif 'renote' in kinds or 'retype' in kinds: it['status']='kept with argument' if cur else 'corrected'
    elif ops and all(o['op']=='nochange' for o in ops): it['status']='removed' if not cur else 'kept with argument'
    elif not cur: it['status']='removed or moved'
    logs=[c for c in (e or {}).get('corrections',[]) if t.replace('.',' ',1).replace('.',':') in c['change']]
    it['resolution']=' | '.join(c['change']+' Reason: '+c['reason'] for c in logs)[:3000] or ' | '.join(o['reason'] for o in ops)[:2000]
r2=save('doubtful-links',d['items'],d['statuses'],d['unit'],d['note'],{'corrected','moved','removed','removed or moved','kept with argument'},'All 330 links reviewed by the analysts; corrections applied and published.','None; each link now carries the wording of both passages or has been moved or removed.','in progress')
print(r1,r2)
