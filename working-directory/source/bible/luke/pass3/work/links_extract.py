import re,json
P='/home/user/analysts/luke/working-directory/source/bible/luke/pass3/prep/matrix.md'
L=[];cur=None
for line in open(P,encoding='utf-8'):
    line=line.rstrip('\n')
    m=re.match(r'^- \*\*(Luke\.[^>]+>L\d+)\*\* → (\S+)(?: \(([^)]*)\))? · (.*)$',line)
    if m:
        cur={"id":m.group(1),"to":m.group(2),"to_passage":m.group(3),"type":m.group(4),"note":"","argument":""};L.append(cur);continue
    m=re.match(r'^  - (Note|Argument): (.*)$',line)
    if m and cur: cur[m.group(1).lower()]=m.group(2); continue
    if line.startswith('### ') or line.startswith('- ←'): cur=None
json.dump(L,open('links.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
import collections
print(len(L)); print(collections.Counter(l['type'] for l in L).most_common())
print(collections.Counter(l['to'].split('.')[0] for l in L).most_common())
