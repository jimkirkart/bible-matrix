import sys,json; sys.path.insert(0,'/home/user/analysts/luke-scratch')
from lk_common import *
L={l['id']:l for l in json.load(open('/home/user/analysts/luke-scratch/links.json',encoding='utf-8'))}
S={s['id']:s for s in json.load(open('/home/user/analysts/luke-scratch/spancheck.json',encoding='utf-8'))}
done=set(json.load(open('/home/user/analysts/luke/working-directory/source/bible/luke/pass3/work/holds.json'))['done'])
SYNIDS=[i for i,l in L.items() if i not in done and l['to'].split('.')[0] in ('Matt','Mark')]
X={'Luke.9.12b>L7'}
O={'Luke.7.29a>L0','Luke.7.36b>L1','Luke.10.25a>L3','Luke.10.25a>L4','Luke.11.42a>L2','Luke.12.49a>L1','Luke.13.22b>L4','Luke.14.1a>L3','Luke.14.15b>L1','Luke.17.5a>L1','Luke.19.11b>L2','Luke.19.11b>L3','Luke.20.37b>L4','Luke.11.14b>L2'}
E={'Luke.4.16b>L1','Luke.4.22a>L0','Luke.4.22a>L1','Luke.5.1b>L1','Luke.5.1b>L2','Luke.11.14b>L1','Luke.11.14b>L3','Luke.11.14b>L4','Luke.11.14b>L5','Luke.11.14b>L6','Luke.11.21a>L1','Luke.11.21a>L2','Luke.11.24a>L0','Luke.11.29b>L4','Luke.11.29b>L6'}
T={'Luke.6.20a>L0','Luke.6.20a>L1','Luke.6.27b>L0','Luke.6.27b>L1','Luke.6.27b>L2','Luke.6.37a>L0','Luke.6.41a>L0','Luke.6.43a>L0','Luke.6.46a>L0','Luke.6.46a>L1'}
SX={'Luke.6.37a>L1','Luke.6.39a>L0','Luke.6.39a>L1','Luke.6.43a>L1','Luke.9.57a>L0','Luke.9.59a>L0','Luke.22.24a>L1'}
def travel(i):
    c,v=i.split('.')[1],i.split('.')[2]; c=int(c); v=int(''.join(ch for ch in v.split('>')[0] if ch.isdigit()))
    return (c==9 and v>=51) or (10<=c<=17) or (c==18 and v<15)
NAME={'Matt':'Matthew','Mark':'Mark'}
def ends(i):
    s=S[i]; lu=s['luke']; fa=s['far']
    return N(lu[1],lu[2]), F(f"{fa[0]}.{fa[1]}",fa[2],"SBLGNT")
LINKS=[];HOLD_UND=[]
for i in SYNIDS:
    l=L[i]; fb=NAME[l['to'].split('.')[0]]
    if i in X:
        n,f=ends(i)
        LINKS.append(R(i,"removed",n,f,"none","Luke 9.10–17 is the feeding of the five thousand with twelve baskets (κλασμάτων κόφινοι δώδεκα, 9.17). Matthew 15.32–38 is the feeding of the four thousand with seven baskets (ἑπτὰ σπυρίδας). These are different events, and Pass 2's own argument says so ('not a parallel. Rejected').","Removed: the link joins two different events, and Pass 2 itself rejected it in its argument but left the link in the matrix.",direction=UND)); continue
    if i in O:
        n,f=ends(i)
        LINKS.append(R(i,"corrected",n,f,"shared image or structure (observation)",f"Luke and {fb} share a related saying, image or scene, but not the same saying and not the same event. Pass 2's own argument: \"{l['argument'][:300].strip()}\"","Type corrected from 'parallel account', which claims the same event or saying; Pass 2's argument itself treats it as a likeness only.",direction=UND)); continue
    if i in E:
        n,f=ends(i)
        LINKS.append(R(i,"corrected",n,f,"parallel account (whether the same event is not determined from the texts)",f"The two books narrate a scene with the same persons, words and sequence, but place it differently; neither text says whether it is one event. Pass 2's argument: \"{l['argument'][:300].strip()}\"","Type qualified: 'parallel account' asserts one event, which the texts do not settle. No claim is made either way.",direction=UND)); continue
    if i in T:
        n,f=ends(i)
        LINKS.append(R(i,"corrected",n,f,"parallel saying (whether the same occasion is not determined from the texts)",f"The same teaching in nearly the same words. Matthew sets it in the sermon on a mountain (Matt 5.1 ἀνέβη εἰς τὸ ὄρος), Luke in the sermon on a level place (Luke 6.17 ἔστη ἐπὶ τόπου πεδινοῦ). Neither text says whether these are one occasion.","Type qualified: 'parallel account' asserts the same occasion, which the texts do not settle.",direction=UND)); continue
    if i in SX or travel(i):
        n,f=ends(i)
        LINKS.append(R(i,"corrected",n,f,"parallel saying (another setting)",f"The same saying in close wording. {fb} sets it at {l['to']} in another setting from Luke's. The shared words are recorded; the same occasion is not shown, so no claim is made that it is one event.","Type corrected from 'parallel account', which claims the same event: the settings differ.",direction=UND)); continue
    HOLD_UND.append(i)
print(len(SYNIDS),len(LINKS),len(HOLD_UND),file=sys.stderr)
