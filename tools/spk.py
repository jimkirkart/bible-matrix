"""Speaker ribbon summary: passages per speaker type, per book and chapter (narrator left uncoloured on the page).
Reads the published corpus files; writes data/spk.json (and the offline data/spk.js wrapper when asked)."""
import json,sys,os
src=sys.argv[1];out={}
for c in ('torah','fp','lp','wr','nt','dc'):
    p=os.path.join(src,'data',c+'.json')
    if not os.path.exists(p):continue
    for e in json.load(open(p)):
        b,ch=e['ref'].split('.')[:2];sp=e.get('speaker');t=(sp.get('type') if isinstance(sp,dict) else sp) or 'narrator'
        if t=='christ':t='jesus'
        d=out.setdefault(b,{}).setdefault(ch,{});d[t]=d.get(t,0)+1
s=json.dumps(out,separators=(',',':'))
open(os.path.join(src,'data','spk.json'),'w').write(s)
if len(sys.argv)>2:open(os.path.join(sys.argv[2],'data','spk.js'),'w').write('window.__D["data/spk.json"]='+json.dumps(s)+';')
print(len(out),'books',len(s),'bytes')
