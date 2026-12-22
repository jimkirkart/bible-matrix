# Map FCBH/Glyssen character ids (via Clear speaker-quotations) to the matrix's eight speaker types.
# None = not a speaker (scripture citations, sayings, books): left in the default text colour.
import csv,re
GOD={'God','Holy Spirit, the'}
CHRIST={'Jesus','Jesus (child)'}
NONE_RE=re.compile(r'^(scripture|saying\b|Book of the Wars|narrator)',re.I)
OTHER_RE=re.compile(r"angel|archangel|Gabriel|Michael|seraph|living creature|holy one|Satan|serpent|evil spirit|demon|man in linen|man like bronze|man with measuring line|man's voice from the Ulai|^voice |commander of Yahweh's army|donkey|eagle|horseman|elders, one of the|Wisdom|Zion|Jerusalem \(personified\)|^sea$|^altar$|^beam$|^ear$|^eye$|^foot$|^head$|molded thing|thing formed from clay|rules of the world|^Edom$",re.I)
PROPHETS=re.compile(r"^(Moses|Samuel|Samuel \(dead\)|Daniel|Balaam|Elijah|Elisha|Elisha \(old\)|John the Baptist|Isaiah|Jeremiah|Ezekiel|Amos|Habakkuk|Haggai|Jonah|Nathan|Deborah|Agabus the prophet|Ahijah the prophet|Eliezer the prophet.*|Gad the prophet.*|Hanani the seer|Hananiah, false prophet|Huldah, prophetess|Jahaziel|Jehu, son of Hanani|Micaiah, son of Imlah|Oded, prophet|Azariah, son of Oded|Shemaiah, prophet|Shemaiah the Nehelamite|Zechariah the prophet.*|Zedekiah, son of Kenaanah.*|prophet.*|old prophet in Bethel|man of God.*|company of the prophets.*)$")
APOSTLES={'Paul','Peter (Simon)','James','John','Andrew','Thomas','Philip the apostle','Nathanael','Judas, apostle (not Judas Iscariot)','Judas Iscariot','Barnabas','Matthew'}
def load_max(path):
    m={}
    for r in csv.reader(open(path),delimiter='\t'):
        m[r[0]]=r[1].strip()
    return m
def classify(cid,maxsp):
    if NONE_RE.search(cid):return None
    if cid in GOD:return 'god'
    if cid in CHRIST:return 'christ'
    if OTHER_RE.search(cid):return 'other_being'
    if cid in APOSTLES:return 'apostle'
    if PROPHETS.match(cid):return 'prophet'
    ms=maxsp.get(cid,'1')
    if ms not in ('1',''):return 'collective'
    return 'human'
