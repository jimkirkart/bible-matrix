"""Location only: print a review sheet of links for Luke chapters a..b, with both ends' text."""
import json,sys,re
sys.path.insert(0,'.'); import lk, far, lxx
LXXMAP={'Gen':('.Gen.','Gen'),'Exod':('Exod','Exod'),'Lev':('Lev','Lev'),'Num':('Num','Num'),'Deut':('Deut','Deut'),'Ruth':('Ruth','Ruth'),
'1Sam':('1Sam','1Sam/K'),'2Sam':('2Sam','2Sam/K'),'1Kgs':('1Kings','1/3Kgs'),'2Kgs':('2Kings','2/4Kgs'),'1Chr':('1Chron','1Chr'),'2Chr':('2Chron','2Chr'),
'Ps':('Psalms','Ps'),'Prov':('Proverbs','Prov'),'Job':('Job','Job'),'Isa':('Isaiah','Isa'),'Jer':('.Jer','Jer'),'Ezek':('Ezek','Ezek'),'Dan':('DanielOG','Dan'),'DanTh':('DanielTh','DanTh'),
'Hos':('Hosea','Hos'),'Amos':('Amos','Amos'),'Mic':('Micah','Mic'),'Joel':('Joel','Joel'),'Jonah':('Jonah','Jonah'),'Hab':('Habakkuk','Hab'),'Zech':('Zech','Zech'),'Mal':('Malachi','Mal'),
'Sir':('Sirach','Sir'),'4Macc':('4Macc','4Mac'),'Ezra':('2Esdras','2Esdr')}
_C={}
def lxxv(ab,ref):
    if ab not in LXXMAP: return None
    key,hd=LXXMAP[ab]
    if key not in _C: _C[key]=lxx.load(key)
    c,v=ref.split('.')
    return ' '.join(_C[key].get(f"{hd} {c}:{v}",[])) or None
def short(s,n): return s if len(s)<=n else s[:n]+'…'
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); skip=set(json.load(open('/home/user/analysts/luke/working-directory/source/bible/luke/pass3/work/holds.json'))['done'])
    only=sys.argv[3] if len(sys.argv)>3 else None
    L=json.load(open('links.json',encoding='utf-8')); S={s['id']:s for s in json.load(open('spancheck.json',encoding='utf-8'))}
    for l in L:
        ch=int(l['id'].split('.')[1])
        if not (a<=ch<=b) or l['id'] in skip: continue
        tb=l['to'].split('.')[0]
        if only=='syn' and tb not in ('Matt','Mark'): continue
        if only=='int' and tb!='Luke': continue
        if only=='ot' and tb in ('Matt','Mark','Luke','John','Acts'): continue
        s=S[l['id']]
        print('##',l['id'],'→',l['to'],'['+l['type']+']',s.get('fcheck',s.get('status')))
        print('  N:',short(l['note'],260)); print('  A:',short(l['argument'],260))
        if 'far' in s:
            fab,fref,fsp,pre=s['far']
            if pre and fab in LXXMAP: print('  LXX:',short(lxxv(fab,fref) or '<none>',260))
            elif fab in far.M:
                V,G,U=far.load(fab); print('  FAR:',short(far.norm(V.get(fref,'<none>')),220))
                if fab not in ('Matt','Mark','Luke','John','Acts','1Pet','1Thess') and G.get(fref): print('   =',short(G[fref],200))
        else:
            fab=l['to'].split('.')[0]; fref=l['to'].split('.',1)[1]
            if fab in far.M:
                V,G,U=far.load(fab); print('  TO:',short(far.norm(V.get(fref,'<none>')),220))
                if G.get(fref): print('   =',short(G[fref],200))
