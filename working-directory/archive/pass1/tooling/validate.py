import json,sys
out,txt,mk=sys.argv[1:4]
KEYS=["id","ref","end","heb","gloss","claim","speaker","addressee","speakerEval","subject","form","setting","purpose","priority","links","divergence","metaCandidate","flag"]
SUBJ={"god_nature","god_purposes","humanity","the_text","history_geography","law","reality"}
SP={"narrator","god","prophet","human","other_being"}
probs=[]
try: E=json.load(open(out))
except Exception as e: print("INVALID JSON:",e); sys.exit(1)
verses=[l.split('\t')[0] for l in open(txt)]
idx={v:i for i,v in enumerate(verses)}
cov=[0]*len(verses); ids=set()
for e in E:
    k=set(e.keys())
    if k!=set(KEYS): probs.append(f"{e.get('id')}: keys missing {set(KEYS)-k} extra {k-set(KEYS)}")
    if e.get('id') in ids: probs.append(f"duplicate id {e.get('id')}")
    ids.add(e.get('id'))
    r,en=e.get('ref'),e.get('end')
    if r not in idx or en not in idx: probs.append(f"{e.get('id')}: ref/end not in chunk ({r},{en})"); continue
    if idx[en]<idx[r]: probs.append(f"{e['id']}: end before ref")
    for i in range(idx[r],idx[en]+1): cov[i]=1
    if not isinstance(e.get('subject'),list) or not set(e['subject'])<=SUBJ or not e['subject']: probs.append(f"{e['id']}: bad subject {e.get('subject')}")
    sp=e.get('speaker') or {}
    if sp.get('type') not in SP: probs.append(f"{e['id']}: bad speaker type {sp}")
    if not isinstance(e.get('links'),list): probs.append(f"{e['id']}: links not list")
    p=e.get('purpose')
    if p and p.get('class') not in ('purpose','result','causal','negative_purpose'): probs.append(f"{e['id']}: bad purpose class")
miss=[verses[i] for i,c in enumerate(cov) if not c]
if miss: probs.append(f"uncovered verses ({len(miss)}): {', '.join(miss[:60])}")
M=json.load(open(mk))
def covered_with(ref,field):
    i=idx.get(ref)
    for e in E:
        if e.get('ref') in idx and e.get('end') in idx and idx[e['ref']]<=i<=idx[e['end']]:
            if field is None or e.get(field): return True
    return False
for p in M['purpose_markers']:
    if not covered_with(p['ref'],'purpose'): probs.append(f"purpose marker {p['marker']} at {p['ref']} has no entry with 'purpose' filled covering it")
for p in M['ani_yhwh']:
    if not any(e.get('ref') in idx and idx[e['ref']]<=idx[p['ref']]<=idx[e['end']] and 'god_nature' in (e.get('subject') or []) for e in E): probs.append(f"ani YHWH at {p['ref']}: no covering entry with subject god_nature")
print("OK" if not probs else "PROBLEMS:\n"+"\n".join(probs)); print(len(E),"entries;",sum(1 for e in E if e.get('flag')),"flags")
