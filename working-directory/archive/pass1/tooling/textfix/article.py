import re
VOC=r"(?:Thou|thou|Speak|Help|Save|Hear|Bless|face|truth|Yet|Israel|Oh)"
def fix_article(t):
    out=[];i=0
    for m in re.finditer(r"LORD",t):
        s=m.start();pre=t[:s];post=t[m.end():]
        out.append(t[i:s]);i=s
        pw=re.search(r"(\S*)\s*$",pre).group(1)
        if pw.lstrip("'`\"") in ('O','The','the','THE'):continue
        if pw=='my' : # Ruth 2:13: printed "my lord" (Boaz); digital edition mis-substituted
            out.append('lord');i=m.end();continue
        if re.search(VOC+r",\s*$",pre) and re.match(r"[,;!]",post):continue
        ps=pre.rstrip()
        if (ps=='' or ps[-1] in ".:;!?'`\"" or ps.endswith('--')) and re.match(r"[,!]",post) and not re.match(r",\s*(the |He |before |in the whirlwind)",post):continue
        cap= ps=='' or ps[-1] in ".?!:'`\"" or ps.endswith('--\'')
        out.append('The ' if cap else 'the ')
    out.append(t[i:]);return ''.join(out)
if __name__=='__main__':
    for s in ["And LORD spoke unto Moses","in the day that LORD God made","said: 'O LORD, the God","'The LORD add","for Thou, LORD, makest me","Speak, LORD; for","is LORD'S passover","favour in thy sight, my LORD; for","LORD is my strength","called, LORD is our righteousness","G-d, God, LORD, hath spoken","the Lord, LORD of hosts","Thou hope of Israel, LORD! All","God of Israel, LORD of hosts"]:
        print(fix_article(s))
