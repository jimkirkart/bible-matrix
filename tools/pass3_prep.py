"""Pass 3 preparation: compact inputs for the book analysts.

Location only. This script arranges text and records that already exist; it makes
no judgement of meaning. For each of the 66 books it writes, under
working-directory/source/bible/<book>/pass3/prep/:
  plain.md   every verse in the original and a word-for-word English line, with
             no markers of the matrix, for the first reading of the book;
  text.md    the same, with the Pass 2 passage markers;
  matrix.md  for each passage: identifier, range, speaker, addressee, claim,
             Pass 2 synopsis, and every link with its other end, type, note and
             argument; inbound links; the book, chapter and section synopses.
Sources: site/data/*.js and site/data/text (the matrix); word-for-word English from
Clear-Bible/macula-greek (SBLGNT, CC BY 4.0) and STEPBible TAHOT (CC BY 4.0), read
from the project source library.
Usage: python3 -I tools/pass3_prep.py <repo> <library> [<book code> ...]
With book codes (for example Matt Mark), only those books are prepared.
"""
import json, os, re, sys, subprocess, collections
REPO, LIB, ONLY = sys.argv[1], sys.argv[2], set(sys.argv[3:])
FOLDER = {"Gen":"genesis","Exod":"exodus","Lev":"leviticus","Num":"numbers","Deut":"deuteronomy","Josh":"joshua","Judg":"judges","Ruth":"ruth","1Sam":"1-samuel","2Sam":"2-samuel","1Kgs":"1-kings","2Kgs":"2-kings","1Chr":"1-chronicles","2Chr":"2-chronicles","Ezra":"ezra","Neh":"nehemiah","Esth":"esther","Job":"job","Ps":"psalms","Prov":"proverbs","Eccl":"ecclesiastes","Song":"song-of-songs","Isa":"isaiah","Jer":"jeremiah","Lam":"lamentations","Ezek":"ezekiel","Dan":"daniel","Hos":"hosea","Joel":"joel","Amos":"amos","Obad":"obadiah","Jonah":"jonah","Mic":"micah","Nah":"nahum","Hab":"habakkuk","Zeph":"zephaniah","Hag":"haggai","Zech":"zechariah","Mal":"malachi",
"Matt":"matthew","Mark":"mark","Luke":"luke","John":"john","Acts":"acts","Rom":"romans","1Cor":"1-corinthians","2Cor":"2-corinthians","Gal":"galatians","Eph":"ephesians","Phil":"philippians","Col":"colossians","1Thess":"1-thessalonians","2Thess":"2-thessalonians","1Tim":"1-timothy","2Tim":"2-timothy","Titus":"titus","Phlm":"philemon","Heb":"hebrews","Jas":"james","1Pet":"1-peter","2Pet":"2-peter","1John":"1-john","2John":"2-john","3John":"3-john","Jude":"jude","Rev":"revelation"}
MAC = dict(zip("Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev".split(),
 "MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV".split()))
TAH = dict(zip("Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal".split(),
 "Gen Exo Lev Num Deu Jos Jdg Rut 1Sa 2Sa 1Ki 2Ki 1Ch 2Ch Ezr Neh Est Job Psa Pro Ecc Sng Isa Jer Lam Ezk Dan Hos Jol Amo Oba Jon Mic Nam Hab Zep Hag Zec Mal".split()))
def show(path):
    return subprocess.run(["git","-C",REPO,"show","HEAD:"+path],capture_output=True,text=True,check=True).stdout
def load(path):
    s=show(path); s=s[s.index("=")+1:].rstrip().rstrip(";"); return json.loads(json.loads(s))
ENTRIES=[]
for c in ["torah","fp","lp","wr","nt"]: ENTRIES+=load(f"site/data/{c}.js")
SYN=load("site/data/p2syn.js")
bybook=collections.defaultdict(list)
for e in ENTRIES:
    b=e["id"].split(".")[0]
    if b in FOLDER: bybook[b].append(e)
# word-for-word English
GL=collections.defaultdict(list)
with open(f"{LIB}/github.com/Clear-Bible/macula-greek.clone/SBLGNT/tsv/macula-greek-SBLGNT.tsv",encoding="utf-8") as f:
    hdr=f.readline().rstrip("\n").split("\t"); ir,ig,il=hdr.index("ref"),hdr.index("gloss"),hdr.index("lemma")
    rows=[line.rstrip("\n").split("\t") for line in f]
# Where macula leaves a word's gloss empty (chiefly words that carry a variant marker), the gloss
# most often given to the same lemma elsewhere in the New Testament is used, marked with "~".
LEMMA=collections.defaultdict(collections.Counter)
for p in rows:
    if p[ig]: LEMMA[p[il]][p[ig]]+=1
for p in rows:
    m=re.match(r"(\S+) (\d+):(\d+)!",p[ir]); g=p[ig]
    if not g and LEMMA[p[il]]: g="~"+LEMMA[p[il]].most_common(1)[0][0]
    GL[(m[1],f"{m[2]}.{m[3]}")].append(g or "—")
tdir=f"{LIB}/github.com/STEPBible/STEPBible-Data.clone/Translators Amalgamated OT+NT"
for fn in sorted(os.listdir(tdir)):
    if not fn.startswith("TAHOT"): continue
    for line in open(os.path.join(tdir,fn),encoding="utf-8"):
        m=re.match(r"(\w+)\.(\d+)\.(\d+)(?:\((\d+)\.(\d+)\))?#\d+=",line)
        if not m: continue
        p=line.split("\t"); c,v=(m[4],m[5]) if m[4] else (m[2],m[3])
        GL[(m[1],f"{c}.{int(v)}")].append(p[3].strip() or "—")
def vkey(r): c,v=r.split("."); return (int(c),int(v))
def fmt_link(i,pid,l):
    s=f"- **{pid}>L{i}** → {l.get('ref')}"
    if l.get("to"): s+=f" ({', '.join(l['to'])})"
    s+=f" · {l.get('type')}"
    if l.get("note"): s+=f"\n  - Note: {l['note']}"
    if l.get("argument"): s+=f"\n  - Argument: {l['argument']}"
    return s
for b,folder in FOLDER.items():
    if ONLY and b not in ONLY: continue
    es=sorted(bybook[b],key=lambda e:(vkey(".".join(e["ref"].split(".")[1:3])),e["id"]))
    text=load(f"site/data/text/{b}.js"); out=f"{REPO}/working-directory/source/bible/{folder}/pass3/prep"; os.makedirs(out,exist_ok=True)
    start={}
    for e in es: start.setdefault(".".join(e["ref"].split(".")[1:3]),[]).append(e)
    code=MAC.get(b) or TAH[b]
    T=[f"# {b}: compact text\n",f"Original text with a word-for-word English line ({'Clear-Bible macula-greek glosses, CC BY 4.0; a gloss marked ~ is the commonest gloss of the same lemma elsewhere, used where macula gives none' if b in MAC else 'STEPBible TAHOT glosses, CC BY 4.0'}) and the Pass 2 passage markers (▶). Verse numbers are those of the matrix ({'SBLGNT' if b in MAC else 'Masoretic numbering'}). Prepared by tools/pass3_prep.py, for location only.\n"]
    for r in sorted(text,key=lambda r:vkey(r) if re.fullmatch(r"\d+\.\d+",r) else (999,0)):
        for e in start.get(r,[]): T.append(f"\n▶ {e['id']} ({'.'.join(e['ref'].split('.')[1:])}–{'.'.join(e['end'].split('.')[1:])})")
        g=GL.get((code,r)); T.append(f"{r} {text[r][0]}")
        if g: T.append("   = "+" | ".join(g))
    open(f"{out}/text.md","w").write("\n".join(T)+"\n")
    P=[f"# {b}: plain text\n",T[1].replace(" and the Pass 2 passage markers (▶)","").replace("Original text with","Original text, without the markers of the matrix, with")]
    P+=[l for l in T[2:] if not l.startswith("\n▶ ")]
    open(f"{out}/plain.md","w").write("\n".join(P)+"\n")
    s=SYN.get(b,{}); M=[f"# {b}: compact matrix view\n","Prepared by tools/pass3_prep.py, for location only. Every field below is suspect and under review. Link identifiers have the form <passage>>L<n>.\n",
       f"## Book\n\n- Synopsis (Pass 2): {s.get('book','')}\n- In the whole (Pass 2): {s.get('bookInWhole','')}\n","## Chapters\n"]
    for c,t in (s.get("chapters") or {}).items(): M.append(f"- {c}: {t}")
    M.append("\n## Sections (Pass 2)\n")
    for x in s.get("sections") or []: M.append(f"- **{x.get('id')}** {x.get('range')} (parent {x.get('parent')}): {x.get('synopsis')}")
    if s.get("structures"): M.append("\n## Structures (Pass 2)\n\n"+json.dumps(s["structures"],ensure_ascii=False,indent=1))
    M.append("\n## Passages\n")
    for e in es:
        p2=e.get("p2") or {}; sp=e.get("speaker") or {}
        if not isinstance(sp,dict): sp={"type":sp}
        M.append(f"### {e['id']} · {'.'.join(e['ref'].split('.')[1:])}–{'.'.join(e['end'].split('.')[1:])}")
        M.append(f"- Speaker: {sp.get('type')}{' ('+sp['name']+')' if sp.get('name') else ''} · Addressee: {e.get('addressee')}")
        M.append(f"- Claim: {e.get('claim')}")
        if p2.get("synopsis"): M.append(f"- Synopsis (Pass 2): {p2['synopsis']}")
        for i,l in enumerate(e.get("links") or []): M.append(fmt_link(i,e["id"],l))
        for l in e.get("inbound") or []: M.append(f"- ← from {l.get('from')} · {l.get('type')}: {l.get('note','')}")
        M.append("")
    open(f"{out}/matrix.md","w").write("\n".join(M)+"\n")
    print(b,len(es),os.path.getsize(f"{out}/text.md"),os.path.getsize(f"{out}/matrix.md"))
