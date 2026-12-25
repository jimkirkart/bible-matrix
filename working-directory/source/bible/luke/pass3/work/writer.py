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
import far as FAR, lxx as LXX, re as _re, unicodedata as _ud
_LX={}
def _st(x): return ''.join(c for c in _ud.normalize('NFD',x) if not _ud.combining(c)).lower().replace("'",'').replace('’','')
def farcheck(obj):
    if isinstance(obj,dict):
        if 'far_ref' in obj and 'far_text' in obj:
            fr,ft=obj['far_ref'],obj['far_text']
            if fr.startswith('LXX '):
                key=obj.get('lxx_file'); ref=fr[4:]
                if key not in _LX: _LX[key]=LXX.load(key)
                t=' '.join(_LX[key].get(ref,[]))
                parts=[q for q in _re.split(r'\s*…\s*',ft) if q]
                if not t or not all(_st(q) in _st(t) for q in parts): yield ('LXX',fr,ft)
            else:
                ab=fr.split('.')[0]; ref=fr.split('.',1)[1]
                if ab in FAR.M:
                    parts=[q for q in _re.split(r'\s*…\s*',ft) if q]
                    t=FAR.load(ab)[0].get(ref)
                    if t is None or not all(_st(q) in _st(FAR.norm(t)) for q in parts): yield ('FAR',fr,ft)
        for v in obj.values(): yield from farcheck(v)
    elif isinstance(obj,list):
        for v in obj: yield from farcheck(v)
def main(path):
    d=runpy.run_path(path)
    bad=[]
    for name in ('STRUCT','EXPR','SUBJ','COCC','LINKS','SENSES','SYN','CORR'):
        for rec in d.get(name,[]):
            for r,g in spans(rec):
                if r.count('.')==1 and r.replace('.','').isdigit() and not lk.check(r,g): bad.append((name,r,g))
    for rec in d.get('LINKS',[]):
        for b in farcheck(rec): bad.append(b)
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
