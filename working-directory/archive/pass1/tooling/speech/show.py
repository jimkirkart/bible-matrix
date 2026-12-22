import json,sys
C={'god':'G','christ':'J','prophet':'P','apostle':'A','human':'H','collective':'C','other_being':'O'}
for arg in sys.argv[1:]:
    b,ks=arg.split(':');T=json.load(open(f'/home/user/build/data/text/{b}.json'));S=json.load(open(f'/tmp/sq/out/{b}.json'))
    for k in ks.split(','):
        s=T[k][1];o='';p=0
        for a,z,t in S.get(k,[]): o+=s[p:a]+'<'+C[t]+'>'+s[a:z]+'</>';p=z
        print(b,k,o+s[p:])
