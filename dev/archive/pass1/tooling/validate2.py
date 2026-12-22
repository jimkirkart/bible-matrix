import json,sys,re,unicodedata as U
out,txt,mk=sys.argv[1:4]
KEYS=["id","ref","end","heb","gloss","claim","speaker","addressee","evaluations","subject","topics","keyTerms","form","setting","purposes","priority","links","divergence","metaCandidate","ambiguity","flag"]
SUBJ={"god_nature","god_purposes","humanity","the_text","history_geography","law","reality"}
SP={"narrator","god","jesus","prophet","apostle","human","collective","other_being"}
PC={"purpose","result","causal","negative_purpose","exceptive","content","condition","epexegetical"}
N=lambda s:U.normalize('NFC',s or '')
probs=[]
try: E=json.load(open(out))
except Exception as e: print("INVALID JSON:",e); sys.exit(1)
rows=[l.rstrip('\n').split('\t') for l in open(txt)]
verses=[r[0] for r in rows]; T={r[0]:N(re.sub(r'\{[PS]\}','',r[1])) for r in rows}
idx={v:i for i,v in enumerate(verses)}
cov=[0]*len(verses); ids=set()
for e in E:
    k=set(e.keys())
    if k!=set(KEYS): probs.append(f"{e.get('id')}: keys missing {set(KEYS)-k} extra {k-set(KEYS)}")
    if e.get('id') in ids: probs.append(f"duplicate id {e.get('id')}")
    ids.add(e.get('id'))
    r,en=e.get('ref'),e.get('end')
    if r not in idx or en not in idx: probs.append(f"{e.get('id')}: ref/end not in unit ({r},{en})"); continue
    if idx[en]<idx[r]: probs.append(f"{e['id']}: end before ref"); continue
    for i in range(idx[r],idx[en]+1): cov[i]=1
    span=' '.join(T[verses[i]] for i in range(idx[r],idx[en]+1))
    for p in [p.strip() for p in re.split(r'…|\.\.\.',N(e.get('heb'))) if p.strip()]:
        if p not in span: probs.append(f"{e['id']}: heb excerpt not verbatim in its range: {p[:40]}")
    if not isinstance(e.get('subject'),list) or not e['subject'] or not set(e['subject'])<=SUBJ: probs.append(f"{e['id']}: bad subject")
    if not isinstance(e.get('topics'),list) or not 1<=len(e['topics'])<=5: probs.append(f"{e['id']}: topics must be 1-5 tags")
    if not isinstance(e.get('keyTerms'),list): probs.append(f"{e['id']}: keyTerms not list")
    sp=e.get('speaker') or {}
    if sp.get('type') not in SP or 'mediator' not in sp: probs.append(f"{e['id']}: bad speaker {sp}")
    for f in ('links','evaluations','purposes'):
        if not isinstance(e.get(f),list): probs.append(f"{e['id']}: {f} not list")
    for p in e.get('purposes') or []:
        if p.get('class') not in PC: probs.append(f"{e['id']}: bad purpose class {p.get('class')}")
    pr=e.get('priority')
    if pr and pr.get('kind') not in ('ranking','gradation'): probs.append(f"{e['id']}: priority.kind")
miss=[verses[i] for i,c in enumerate(cov) if not c]
if miss: probs.append(f"uncovered verses ({len(miss)}): {', '.join(miss[:60])}")
M=json.load(open(mk))
def covering(ref):
    i=idx.get(ref); return [e for e in E if e.get('ref') in idx and e.get('end') in idx and idx[e['ref']]<=i<=idx[e['end']]]
for p in M.get('purpose_markers',[]):
    if not any(e.get('purposes') for e in covering(p['ref'])): probs.append(f"marker {p['marker']} at {p['ref']}: no covering entry with purposes filled")
for p in M.get('self_id',[]):
    if not covering(p['ref']): probs.append(f"self-identification at {p['ref']}: not covered")
print("OK" if not probs else "PROBLEMS ("+str(len(probs))+"):\n"+"\n".join(probs[:80])); print(len(E),"entries;",sum(1 for e in E if e.get('flag')),"flags")
