import sys;sys.path.insert(0,'/home/user/analysts/luke-scratch');import review as r,lxx
C={}
for a in sys.argv[1:]:
    k,ref=a.split(' ',1); key,hd=r.LXXMAP[k]
    if key not in C: C[key]=lxx.load(key)
    print(a,'::',' '.join(C[key].get(hd+' '+ref,[])) or 'NONE')
