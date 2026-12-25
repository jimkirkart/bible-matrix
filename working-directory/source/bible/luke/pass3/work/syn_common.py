import json
_P={p['pid']:p for p in json.load(open('/home/user/analysts/luke-scratch/passages.json',encoding='utf-8'))}
LOG="appended to the unit's synopsis log; the Pass 2 version is kept unchanged in the matrix"
def S(pid,text,concepts=(),**kw):
    p=_P[pid]
    d={"unit":pid,"level":"passage","range":p['range'],"version":"Pass 3, version 1",
       "appends_to":{"version":"Pass 2","synopsis":p['p2']},"synopsis":text,
       "concepts":["Luke.P3.CO.%04d"%c for c in concepts],"log":LOG}
    d.update(kw); return d
def U(unit,level,rng,prev,text,concepts=(),**kw):
    d={"unit":unit,"level":level,"range":rng,"version":"Pass 3, version 1",
       "appends_to":{"version":"Pass 2","synopsis":prev},"synopsis":text,
       "concepts":["Luke.P3.CO.%04d"%c for c in concepts],"log":LOG}
    d.update(kw); return d
_UN=json.load(open('/home/user/analysts/luke-scratch/units.json',encoding='utf-8'))
def SEC(sid,text,concepts=()):
    s=_UN['sec'][sid]; return U(sid,"section",s['range'],s['p2'],text,concepts)
def CH(n,text,concepts=()):
    return U("Luke.ch%d"%n,"chapter","%d"%n,_UN['ch'][str(n)],text,concepts)
def BOOK(text,concepts=()):
    d=U("Luke","book","1.1-24.53",_UN['book'],text,concepts); d["appends_to"]["in_the_whole"]=_UN['whole']; return d
