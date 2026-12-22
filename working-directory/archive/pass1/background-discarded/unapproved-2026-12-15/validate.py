import json,sys,re
b=sys.argv[1];D='/mnt/project-files/matrix/background/'
src=json.load(open(D+f'batches/{b}.json'));out=json.load(open(D+f'out/{b}.json'))
P=[]
if len(out)!=len(src): P.append(f'count {len(out)} != {len(src)}')
V=re.compile(r'corroborat|\bconfirm|\bsilent\b|complicat|contradict|\bprove|\bproof|historicity|\breliab|plausib|not corroboration',re.I)
for s,o in zip(src,out):
  if (o.get('pid'),o.get('idx'))!=(s['pid'],s['idx']): P.append(f"order/id mismatch at {s['pid']} {s['idx']}");continue
  if o.get('action') not in ('keep','reword','withdraw'): P.append(f"{s['pid']} {s['idx']}: bad action")
  for k in ('note','similar','differs','the_text_itself','reason'):
    if not isinstance(o.get(k),str): P.append(f"{s['pid']} {s['idx']}: field {k} missing")
  if o.get('action')=='keep' and any(o.get(k)!=s[k] for k in ('note','similar','differs','the_text_itself')): P.append(f"{s['pid']} {s['idx']}: keep but fields changed")
  if o.get('action')!='withdraw':
    if not o.get('note','').strip(): P.append(f"{s['pid']} {s['idx']}: empty note")
    t=' '.join(o.get(k,'') for k in ('note','similar','differs','the_text_itself'))
    if V.search(t): P.append(f"{s['pid']} {s['idx']}: verdict wording remains: {V.search(t)[0]} (if truly not a verdict on the text, rephrase anyway)")
print('\n'.join(P[:60]) if P else 'OK')
