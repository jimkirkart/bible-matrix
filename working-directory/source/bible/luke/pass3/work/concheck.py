import sys,json,unicodedata,re; sys.path.insert(0,'.'); import lk
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',lk.norm(s).lower()) if not unicodedata.combining(c))
roots={"CO01":["αφεσ","αφες","αφιημ","αφεθ","αφησ","αφιεν"],"CO02":["επισκεπ","επισκοπ"],"CO03":["σωσ","σωζ","σωτηρ","σεσωκ","σωθ"],
"CO04":["βασιλεια","βασιλειαν","βασιλειας","βασιλεια"],"CO05":["μετανο","επιστρεψ","επιστρεφ"],"CO09":["πνευμα"],"CO10":["πιστ"],
"CO11":["απολωλ","απωλεσ"],"CO14":["σημερον"],"CO15":["εθν"],"CO18":["προσευχ","δεησ","δεομ","εδεηθ"],"CO19":["χαρ","αγαλλ","ευφραιν","ευφραν"],
"CO20":["δοξαζ","αινε","αινο","ευλογ"],"CO22":["μαρτυ","αυτοπτ"],"CO23":["ελεο","ελεησ","σπλαγχν","οικτιρ"],"CO24":["αμαρτωλ"],"CO25":["πτωχ"],
"CO26":["σαταν","διαβολ","δαιμον","βεελζεβουλ"],"CO29":["ειρην"],"CO31":["λυτρ"],"CO32":["αναστασ","εγειρ","ηγερθ","αναστη"],"CO33":["φοβ"],
"CO34":["διακον"],"CO37":["λατρευ"],"CO38":["υποκρι"],"CO40":["εξουσι"],"CO08":["δει ","εδει"]}
occ={}
for l in open(sys.argv[1],encoding='utf-8'):
    r=json.loads(l); occ.setdefault(r['c'],set()).add(r['ref'])
for c,rs in roots.items():
    miss=[]
    for ref,t in lk.V.items():
        s=' '+strip(t)+' '
        if any(x in s for x in rs) and ref not in occ.get(c,set()): miss.append(ref)
    print(c,len(miss),' '.join(miss))
