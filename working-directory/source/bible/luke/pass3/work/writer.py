# Appends records to the deliverables after checking every quoted Greek span against the edition.
import json, sys, runpy
sys.path.insert(0,'/home/user/analysts/luke-scratch')
import lk
OUT=lk.BASE+'pass3/'
SCR='/home/user/analysts/luke-scratch/'
def spans(obj):
    if isinstance(obj,dict):
        if 'ref' in obj and 'greek' in obj and isinstance(obj['ref'],str) and '.' in obj['ref'] and not obj['ref'].startswith(('Gen','Exod','Lev','Num','Deut','Isa','Ps','Mal')):
            yield obj['ref'],obj['greek']
        for v in obj.values(): yield from spans(v)
    elif isinstance(obj,list):
        for v in obj: yield from spans(v)
def main(path):
    d=runpy.run_path(path)
    bad=[]
    for name in ('STRUCT','EXPR','SUBJ','COCC','LINKS','SENSES','SYN','CORR'):
        for rec in d.get(name,[]):
            for r,g in spans(rec):
                if r.count('.')==1 and r.replace('.','').isdigit() and not lk.check(r,g): bad.append((name,r,g))
    if bad:
        for b in bad: print('SPAN NOT FOUND',b)
        if '--force' not in sys.argv: sys.exit(1)
    files={'STRUCT':OUT+'structure.jsonl','EXPR':OUT+'expressions.jsonl','SUBJ':OUT+'subjects.jsonl','COCC':OUT+'work/concept-occ.jsonl','LINKS':OUT+'links.jsonl','SENSES':OUT+'word-senses.jsonl','SYN':OUT+'synopses.jsonl','CORR':OUT+'corrections.jsonl'}
    for name,f in files.items():
        recs=d.get(name,[])
        pref={'STRUCT':'ST','EXPR':'EX','SUBJ':'SU','COCC':'CC','LINKS':'LK','SENSES':'WS','SYN':'SY','CORR':'CR'}[name]
        try: n=sum(1 for _ in open(f,encoding='utf-8'))
        except FileNotFoundError: n=0
        for rec in recs:
            if 'id' not in rec:
                n+=1; rec_id='Luke.P3.%s.%04d'%(pref,n)
                rec2={'id':rec_id}; rec2.update(rec); rec.clear(); rec.update(rec2)
            if name!='COCC':
                rec.setdefault('analyst','Claude Opus 5.5'); rec.setdefault('date','2026-12-25')
        if recs:
            with open(f,'a',encoding='utf-8') as fh:
                for rec in recs: fh.write(json.dumps(rec,ensure_ascii=False)+'\n')
            print(name,len(recs),'->',f)
if __name__=='__main__': main(sys.argv[1])
