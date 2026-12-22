import sys,json,re; sys.path.insert(0,'.')
from ent import NL, REJ, DATE
from rv import ck
D='/mnt/project-files/matrix/pass2/work/Deut/'
ADD={
'Deut.5.7a':[NL("Num.14.17a","repetition","shared words","Deut.5.9","פֹּקֵד עֲוֺן אָבוֹת עַל־בָּנִים","Num.14.18","פֹּקֵד עֲוֺן אָבוֹת עַל־בָּנִים עַל־שִׁלֵּשִׁים","The visiting formula with third and fourth generation (Exod 20:5; 34:7; Num 14:18; Deut 5:9), as recorded for Exod 34:7; Moses there pleads it back to YHWH. Script candidate (shared words), read and accepted.")],
'Deut.4.3a':[NL("Hos.9.10a","allusion","shared words","Deut.4.3","בְּבַעַל פְּעוֹר","Hos.9.10","הֵמָּה בָּאוּ בַעַל־פְּעוֹר","Hosea recalls the Baal-peor apostasy, as Deut 4:3 does; the event is told in Num 25 and Hosea's wording does not single out Deut. Script candidate; observation, as for Ps 106:28.","observation")],
'Deut.28.20a':[NL("Hag.2.15a","allusion","shared words","Deut.28.22","וּבַשִּׁדָּפוֹן וּבַיֵּרָקוֹן","Hag.2.17","הִכֵּיתִי אֶתְכֶם בַּשִּׁדָּפוֹן וּבַיֵּרָקוֹן","Same verb נכה with the blight pair, as 28:22 'יַכְּכָה יְהוָה … וּבַשִּׁדָּפוֹן וּבַיֵּרָקוֹן'; Haggai, like Amos 4:9, reads the blight as the covenant curse. Script candidate; observation (same judgement as Amos 4:9).","observation")],
'Deut.34.10a':[NL("Ps.135.8a","allusion","shared words","Deut.34.11","הָאֹתוֹת וְהַמּוֹפְתִים אֲשֶׁר שְׁלָחוֹ יְהוָה","Ps.135.9","שָׁלַח אֹתוֹת וּמֹפְתִים בְּתוֹכֵכִי מִצְרָיִם בְּפַרְעֹה וּבְכָל־עֲבָדָיו","Signs and wonders 'sent' (שלח) in Egypt against Pharaoh and all his servants: the combination of 34:11 'שְׁלָחוֹ … לְפַרְעֹה וּלְכָל־עֲבָדָיו'. Ps 135 draws on Deut elsewhere (135:14 quotes 32:36). Script candidate (parallel account), read: allusion.")],
'Deut.14.3a':[NL("Lev.11.1a","parallel account","parallel account","Deut.14.6","מַפְרֶסֶת פַּרְסָה וְשֹׁסַעַת שֶׁסַע שְׁתֵּי פְרָסוֹת מַעֲלַת גֵּרָה","Lev.11.3","מַפְרֶסֶת פַּרְסָה וְשֹׁסַעַת שֶׁסַע פְּרָסֹת מַעֲלַת גֵּרָה","The clean-animal criterion and the excepted animals (camel, hare, rock badger, pig) in nearly the same words; Deut adds 'שְׁתֵּי' and the list of permitted wild animals (14:4-5). Script candidate, accepted.")],
'Deut.29.1b':[NL("Neh.9.19a","allusion","parallel account","Deut.29.4","אַרְבָּעִים שָׁנָה בַּמִּדְבָּר לֹא־בָלוּ שַׂלְמֹתֵיכֶם","Neh.9.21","וְאַרְבָּעִים שָׁנָה כִּלְכַּלְתָּם בַּמִּדְבָּר לֹא חָסֵרוּ שַׂלְמֹתֵיהֶם לֹא בָלוּ","Forty years in the wilderness, garments not worn out: the prayer joins 29:4 with 2:7 ('לֹא חָסַרְתָּ') and 8:4 (feet not swollen). Script candidate, accepted.")],
'Deut.28.69a':[NL("Exod.34.27a","back-reference","parallel account","Deut.28.69","מִלְּבַד הַבְּרִית אֲשֶׁר־כָּרַת אִתָּם בְּחֹרֵב","Exod.34.27","כָּרַתִּי אִתְּךָ בְּרִית וְאֶת־יִשְׂרָאֵל","28:69 sets the Moab covenant beside the covenant made at Horeb, which Exodus narrates (24:8; 34:27). Deut 5:2 states it too. Script candidate; observation (Exod 24:8 serves as well).","observation")],
'Deut.29.21a':[NL("1Kgs.8.20a","repetition","parallel account","Deut.29.24","אֲשֶׁר כָּרַת עִמָּם בְּהוֹצִיאוֹ אֹתָם מֵאֶרֶץ מִצְרָיִם","1Kgs.8.21","אֲשֶׁר כָּרַת עִם־אֲבֹתֵינוּ בְּהוֹצִיאוֹ אֹתָם מֵאֶרֶץ מִצְרָיִם","The same relative clause on the covenant made when YHWH brought the fathers out of Egypt; Solomon places that covenant in the ark. Script candidate, accepted as repetition of a clause.")],
'Deut.4.44b':[NL("Josh.9.9a","repetition","parallel account","Deut.4.47","שְׁנֵי מַלְכֵי הָאֱמֹרִי אֲשֶׁר בְּעֵבֶר הַיַּרְדֵּן","Josh.9.10","לִשְׁנֵי מַלְכֵי הָאֱמֹרִי אֲשֶׁר בְּעֵבֶר הַיַּרְדֵּן","The phrase for Sihon and Og (Deut 3:8; 4:47; Josh 2:10; 9:10) in the Gibeonites' report. Script candidate; observation (the phrase is shared by several reports).","observation")],
'Deut.3.12b':[NL("Josh.12.1a","parallel account","parallel account","Deut.3.17","וְעַד יָם הָעֲרָבָה יָם הַמֶּלַח תַּחַת אַשְׁדֹּת הַפִּסְגָּה","Josh.12.3","תַּחַת אַשְׁדּוֹת הַפִּסְגָּה","The Arabah boundary to the Sea of the Arabah, the Salt Sea, under the slopes of Pisgah: Josh 12:1-6 retells the Transjordan territory in Deut's terms. Script candidate, accepted.")],
'Deut.4.37a':[NL("Josh.23.9a","back-reference","parallel account","Deut.4.38","לְהוֹרִישׁ גּוֹיִם גְּדֹלִים וַעֲצֻמִים מִמְּךָ מִפָּנֶיךָ","Josh.23.9","וַיּוֹרֶשׁ יְהוָה מִפְּנֵיכֶם גּוֹיִם גְּדֹלִים וַעֲצוּמִים","Joshua reports done what Deut promises: dispossessing great and strong nations before Israel (Deut 4:38; 9:1; 11:23 — closest to 11:23). Script candidate; observation, since 11:23 serves as well.","observation")],
}
out=[];n=0;seen=set()
for l in open(D+'entries.jsonl'):
  e=json.loads(l)
  if e['id'] in ADD:
    seen.add(e['id'])
    for nl in ADD[e['id']]:
      if not ck(nl['refs']['here'],nl['quotes']['here']) or not ck(nl['refs']['there'],nl['quotes']['there']): raise SystemExit('quote '+nl['to'])
      if any(x['to']==nl['to'] for x in e['newLinks']): continue
      e['newLinks'].append(nl); n+=1
      r=e['reconciliation']['links']
      m=re.search(r'(\d+) added',r['reason'])
      if m: r['reason']=r['reason'].replace(m.group(0),'%d added'%(int(m.group(1))+1),1)
      else: r['reason']+=' 1 added from the script candidates.'
      if r['outcome']=='confirmed': r['outcome']='supplemented'
      ev=e['intent']['withinWhole']['evidence']
      ev=ev.replace('Relations held: none.','Relations held: '+nl['to']+'.') if 'Relations held: none.' in ev else ev.rstrip('.')+', '+nl['to']+'.'
      e['intent']['withinWhole']['evidence']=ev
  out.append(json.dumps(e,ensure_ascii=False))
assert seen==set(ADD), set(ADD)-seen
open(D+'entries.jsonl','w').write('\n'.join(out)+'\n')
print('added',n)
R=[('Deut.28.64a','Isa.34.11a','candidates (shared words)',"'הִרְגִּיעַ' and 'מָנוֹחַ' are common words; Isa 34:14 says the night-creature finds rest in ruined Edom; no tie to 28:65's exile without rest."),
('Deut.29.21a','Gen.10.15a','candidates (shared words)',"Admah and Zeboiim stand beside Sodom and Gomorrah in a boundary list; 29:22 concerns the overthrow (Gen 19), which Gen 10:19 does not tell. Names only; Hos 11:8 is held separately."),
('Deut.29.21a','Gen.14.1a','candidates (shared words)',"The four city-kings in a war list; no overthrow; names only."),
('Deut.29.21a','Gen.14.8a','candidates (shared words)',"As Gen 14:2: the four kings in battle array; names only."),
('Deut.23.4a','Gen.24.10a','candidates (shared words)',"'אֲרַם נַהֲרַיִם' as a place name only; Balaam's origin is told in Num 22:5."),
('Deut.23.4a','Judg.3.7a','candidates (shared words)',"Place name only (Cushan-rishathaim's kingdom)."),
('Deut.23.4a','Ps.60.2a','candidates (shared words)',"Place name only (Psalm heading)."),
('Deut.23.4a','1Chr.19.6a','candidates (shared words)',"Place name only; Ammon hires from Aram-naharaim, a coincidence of 'שׂכר' and name, with no reference to Balaam."),
('Deut.9.22a','Num.33.16a','candidates (shared words)',"Kibroth-hattaavah as an itinerary station; the provocation is told in Num 11:34, which is held."),
('Deut.3.23b','Josh.13.15a','candidates (shared words)',"Beth-peor in Reuben's allotment list; place name only."),
('Deut.4.44b','Josh.13.15a','candidates (shared words)',"As above: place name only."),
('Deut.34.5a','Josh.13.15a','candidates (shared words)',"As above: place name only."),
('Deut.28.20a','1Kgs.8.37a','candidates (shared words)',"'שִׁדָּפוֹן יֵרָקוֹן' is a stock pair in a list of disasters (as 2 Chr 6:28, withdrawn); no tie to 28:22."),
('Deut.1.22a','Josh.3.12a','candidates (parallel account)',"Choosing twelve men, one per tribe, is a procedure used for different events (spies; Jordan stones); no relation of meaning."),
('Deut.1.22a','Josh.4.1a','candidates (parallel account)',"As Josh 3:12: same procedure, different event."),
('Deut.20.16a','Judg.3.5a','candidates (parallel account)',"The six-nation list is stock (withdrawn as stock elsewhere); Judges lists the peoples Israel lived among without wording from 20:17 beyond the list."),
('Deut.11.8a','Jer.11.1a','candidates (parallel account)',"The sworn land 'זָבַת חָלָב וּדְבָשׁ' is stock; Jer 11 is held at Deut.27.26a for the curse and Amen."),
('Deut.11.8a','Jer.32.20a','candidates (parallel account)',"Stock sworn-land phrase; no tie to 11:9."),
('Deut.1.1b','Josh.9.9a','candidates (parallel account)',"1:4 shares Sihon, Og and Ashtaroth with Josh 9:10 but not the phrase 'שְׁנֵי מַלְכֵי הָאֱמֹרִי'; the link is recorded at 4:47 (Deut.4.44b) instead.")]
for a,b,s,rs in R: REJ(a,b,s,rs)
