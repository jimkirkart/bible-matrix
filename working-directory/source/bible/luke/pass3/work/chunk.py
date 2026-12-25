"""Run writer on a chunk, then record its holds and done ids in holds.json, and copy the chunk to work/."""
import sys,json,runpy,subprocess,shutil
p=sys.argv[1]; W='/home/user/analysts/luke/working-directory/source/bible/luke/pass3/work/'
d=runpy.run_path(p)
hj=json.load(open(W+'holds.json'))
ids=[r['link'] for r in d.get('LINKS',[])]+d.get('HOLD',[])+d.get('HOLD_UND',[])
dup=[i for i in ids if i in set(hj['done'])]
if dup: print('ALREADY DONE',dup); sys.exit(1)
r=subprocess.run(['python3','/home/user/analysts/luke-scratch/writer.py',p]+sys.argv[2:])
if r.returncode: sys.exit(1)
hj['holds']+=d.get('HOLD',[]); hj['holds_direction_undetermined']+=d.get('HOLD_UND',[]); hj['done']+=ids
hj.setdefault('hold_notes',{}).update(d.get('HOLD_NOTES',{}))
json.dump(hj,open(W+'holds.json','w'),ensure_ascii=False,indent=0)
shutil.copy(p,W); print('done',len(ids),'total done',len(hj['done']))
