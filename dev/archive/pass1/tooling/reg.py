import json
W='Wikipedia (last-resort reference): '
R=[]
def a(key,name,tier,date,what,urls):
    R.append({"key":key,"name":name,"tier":tier,"date":date,"what":what,"urls":[{"url":u,"label":l} for u,l in urls]})
a("laws_hammurabi","Laws (Code) of Hammurabi",2,"c. 1755-1750 BCE",
 "Old Babylonian law collection of Hammurabi of Babylon, inscribed with prologue and epilogue on a basalt stele found at Susa (Louvre Sb 8). It contains some 282 provisions on property, family, injury, commerce and slavery.",
 [("https://www.louvre.fr/en/the-code-of-hammurabi","Louvre Museum: The Code of Hammurabi (stele Sb 8)"),
  ("https://avalon.law.yale.edu/ancient/hamcode.asp","Avalon Project (Yale Law School): English translation (L. W. King)"),
  ("https://cdli.ox.ac.uk/wiki/codex_hammurapi","CDLI wiki: Codex Hammurapi")])
a("laws_eshnunna","Laws of Eshnunna",2,"c. 1800 BCE",
 "Old Babylonian law collection from the kingdom of Eshnunna, preserved on two tablets from Tell Harmal (Shaduppum). It regulates prices, wages, deposits, injury and the goring ox.",
 [("https://www.britannica.com/topic/Laws-of-Eshnunna","Encyclopaedia Britannica: Laws of Eshnunna"),
  ("https://sites.dlib.nyu.edu/viewer/books/brill_awdl000033","R. Yaron, The Laws of Eshnunna (Brill, open-access, NYU Ancient World Digital Library)"),
  ("https://en.wikipedia.org/wiki/Laws_of_Eshnunna",W+"Laws of Eshnunna")])
a("hittite_laws","Hittite Laws",2,"c. 1650-1500 BCE (Old Hittite, with later copies)",
 "Collection of some 200 legal provisions from Hattusa in two tablet series. It treats homicide, injury, theft, land tenure, marriage and sexual offences, often by fixed compensation.",
 [("https://sourcebooks.web.fordham.edu/ancient/1650nesilim.asp","Fordham Internet Ancient History Sourcebook: The Code of the Nesilim (Hittite Laws)"),
  ("https://www.worldhistory.org/image/9172/the-hittite-laws-tablet-from-hattusa/","World History Encyclopedia: The Hittite Laws tablet from Hattusa"),
  ("https://smaw.de.dariah.eu/CHiL","Corpus of Hittite Laws (CHiL), Torri, Carnevale and Warbinek")])
a("middle_assyrian_laws","Middle Assyrian Laws",2,"c. 1076 BCE copies of 14th-century BCE originals",
 "Series of law tablets from Assur (tablet A concerns women, marriage, levirate, sexual offences and penalties). They are among the most detailed ancient Near Eastern legal texts on family law.",
 [("https://oracc.museum.upenn.edu/tcma/assur/P281779/html","ORACC TCMA: KAV 1 (Middle Assyrian Laws A)"),
  ("https://cdli.ox.ac.uk/wiki/middle_assyrian_laws_a","CDLI wiki: Middle Assyrian Laws A")])
a("laws_lipit_ishtar","Laws of Lipit-Ishtar",2,"c. 1930 BCE",
 "Sumerian law collection of Lipit-Ishtar of Isin with prologue and epilogue. Provisions concern inheritance, marriage, slaves, hired animals and property.",
 [("https://cdli.earth/P464355","CDLI: RIME 4.01.05.add10 (Laws of Lipit-Ishtar) composite"),
  ("https://cojs.org/lipit-ishtar_law_code-_c-_1850_bce/","Center for Online Judaic Studies: Lipit-Ishtar Law Code")])
a("laws_ur_nammu","Laws of Ur-Namma (Ur-Nammu)",2,"c. 2100 BCE",
 "Oldest known law collection, in Sumerian, attributed to Ur-Namma or Shulgi of the Third Dynasty of Ur. It prescribes monetary compensation for injuries and regulates marriage and slavery.",
 [("https://cdli.ox.ac.uk/wiki/laws_ur_nammu","CDLI wiki: Laws of Ur-Nammu"),
  ("https://www.worldhistory.org/Code_of_Ur-Nammu/","World History Encyclopedia: Code of Ur-Nammu")])
a("ammisaduqa_edict","Edict of Ammi-saduqa and Old Babylonian misharum edicts",2,"c. 1646 BCE",
 "Royal decree of the Babylonian king Ammi-saduqa cancelling certain debts and releasing debt-servants (misharum / andurarum). It is the best-preserved example of Old Babylonian release edicts.",
 [("https://keibi.uni-tuebingen.de/Record/KEI00087746?lng=en","Bibliographic record (Tübingen): F. R. Kraus et al., The Edict of Ammiṣaduqa: A New Text")])
a("hittite_treaties","Hittite and Syrian Late Bronze Age treaties (including Alalakh)",2,"c. 1500-1200 BCE",
 "Vassal and parity treaties of the Hittite kings (e.g. Suppiluliuma I with Shattiwaza) and earlier Syrian treaties from Alalakh. They contain historical prologues, stipulations, deposition and public-reading clauses, divine witness lists and blessings and curses.",
 [("https://deepblue.lib.umich.edu/handle/2027.42/77482?show=full","University of Michigan Deep Blue: Hittite Treaties and the Development of the Cuneiform Treaty Tradition (G. Beckman)"),
  ("https://rosetta.bham.ac.uk/wp-content/uploads/2024/02/Pallavidini_Treaties-of-Suppiluliuma_Rosetta19.pdf","Rosetta (University of Birmingham): M. Pallavidini, The Treaties of Suppiluliuma"),
  ("https://www.worldhistory.org/image/9563/treaty-concerning-fugitive-slaves/","World History Encyclopedia: Treaty concerning fugitive slaves (Idrimi of Alalakh and Pilliya)")])
a("esarhaddon_succession_treaty","Esarhaddon's Succession Treaty (Vassal Treaties of Esarhaddon, SAA 2 6)",2,"672 BCE",
 "Neo-Assyrian loyalty oath (adê) imposed by Esarhaddon on vassals and officials to secure Ashurbanipal's succession, known from tablets at Nimrud, Assur and Tell Tayinat. Its curse sections closely parallel Deuteronomy 13 and 28.",
 [("https://oracc.museum.upenn.edu/nimrud/livesofobjects/successiontreaties/","ORACC Nimrud project: The Succession Treaties of Esarhaddon"),
  ("https://oracc.museum.upenn.edu/saao/saa02/","ORACC SAAo: State Archives of Assyria 2, Neo-Assyrian Treaties and Loyalty Oaths"),
  ("https://cdli.ox.ac.uk/wiki/succession_treaty_essarhadon","CDLI wiki: Succession Treaty of Esarhaddon")])
a("sefire_treaties","Sefire treaty stelae",2,"mid-8th century BCE",
 "Old Aramaic treaty inscriptions between Bar-Ga'yah of KTK and Mati'el of Arpad, found at Sefire near Aleppo. They contain divine witness lists (including heaven and earth) and extensive curses.",
 [("https://keibi.uni-tuebingen.de/Record/KEI00120268","Bibliographic record (Tübingen): The Aramaic Suzerainty Treaty from Sefire in the Museum of Beirut"),
  ("https://en.wikipedia.org/wiki/Sefire_steles",W+"Sefire steles")])
a("ugaritic_texts","Ugaritic texts (KTU / Ras Shamra tablets)",2,"c. 1400-1185 BCE",
 "Alphabetic cuneiform texts from Ugarit (Ras Shamra), including the Baal Cycle, Aqhat and Kirta epics, ritual and offering texts, and legal documents. They are the principal witness to Late Bronze Age Canaanite religion and language.",
 [("https://cdli.ox.ac.uk/wiki/the_ugaritic_baal_myth","CDLI wiki: The Ugaritic Baal myth"),
  ("https://www.worldhistory.org/image/9403/baal-cycle-tablets/","World History Encyclopedia: Baal Cycle tablets"),
  ("https://en.wikipedia.org/wiki/Ugaritic_texts",W+"Ugaritic texts")])
a("mari_texts","Mari royal archives (Tell Hariri)",2,"c. 1800-1760 BCE",
 "Some 20,000 Old Babylonian tablets from the palace of Mari on the Euphrates, mainly letters and administrative texts of Zimri-Lim's reign. They document pastoral tribes, treaty rites, census, prophecy and the toponyms of Upper Mesopotamia.",
 [("https://archeologie.culture.gouv.fr/mari/en/archives-texts","French Ministry of Culture, Mari: Archives and texts"),
  ("https://archeologie.culture.gouv.fr/mari/en/studying-texts-mari","French Ministry of Culture, Mari: Studying the texts of Mari")])
a("nuzi_texts","Nuzi tablets (Yorgan Tepe)",2,"c. 15th-14th century BCE",
 "Several thousand Akkadian legal and administrative tablets from the Hurrian town of Nuzi near Kirkuk. They include adoption, marriage, inheritance and service contracts often compared with patriarchal customs.",
 [("https://www.britannica.com/place/Nuzu","Encyclopaedia Britannica: Nuzu (Nuzi)"),
  ("https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/nuzi","Encyclopedia.com (Encyclopaedia Judaica): Nuzi"),
  ("https://en.wikipedia.org/wiki/Nuzi_texts",W+"Nuzi texts")])
a("emar_texts","Emar tablets (Tell Meskene)",2,"c. 14th-12th century BCE",
 "Akkadian archives from the Late Bronze Age Syrian city of Emar on the middle Euphrates, including ritual texts, wills and inheritance documents. They illustrate household gods, daughter inheritance and West Semitic cult practice.",
 [("https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/emar","Encyclopedia.com: Emar"),
  ("https://en.wikipedia.org/wiki/Emar",W+"Emar")])
a("amarna_letters","Amarna letters",2,"c. 1360-1332 BCE",
 "Diplomatic correspondence in Akkadian cuneiform found at el-Amarna, between the Egyptian court and Near Eastern powers and Canaanite city-state rulers. They attest Canaanite toponyms, prostration formulae, corvée and the 'apiru.",
 [("https://www.worldhistory.org/Amarna_Letters/","World History Encyclopedia: Amarna Letters"),
  ("https://humanities.tau.ac.il/node/4280","Tel Aviv University, Faculty of Humanities: The Amarna Letters, introduction"),
  ("https://en.wikipedia.org/wiki/Amarna_letters",W+"Amarna letters")])
a("merneptah_stele","Merneptah Stele (Israel Stele)",2,"c. 1208 BCE",
 "Granite victory stele of Pharaoh Merneptah from Thebes (Cairo, Egyptian Museum JE 31408). Its closing hymn contains the earliest extra-biblical mention of 'Israel', written with the determinative for a people.",
 [("https://cojs.org/stelae_and_reliefs_of_pharaoh_merneptah-_c-_1207_bce/","Center for Online Judaic Studies: Stelae and Reliefs of Pharaoh Merneptah"),
  ("https://www.worldhistory.org/image/9384/stele-of-merenptah/","World History Encyclopedia: Stele of Merenptah"),
  ("https://en.wikipedia.org/wiki/Merneptah_Stele",W+"Merneptah Stele")])
a("mesha_stele","Mesha Stele (Moabite Stone)",2,"c. 840 BCE",
 "Basalt royal inscription of Mesha king of Moab from Dhiban (Louvre AO 5066). It records Mesha's revolt against Israel, mentions YHWH, Chemosh, the men of Gad, herem of Nebo and numerous Transjordanian toponyms.",
 [("https://collections.louvre.fr/en/ark:/53355/cl010120339","Louvre collections: Stèle de Mesha (AO 5066)"),
  ("https://www.worldhistory.org/Moabite_Stone_%5BMesha_Stele%5D/","World History Encyclopedia: Moabite Stone (Mesha Stele)")])
a("deir_alla_inscription","Deir 'Alla plaster inscription (Balaam text)",2,"c. 800 BCE",
 "Ink inscription on wall plaster from Tell Deir 'Alla in the Jordan Valley, describing a night vision of 'Balaam son of Beor, seer of the gods'. It names deities including Shagar and Ashtar.",
 [("https://www.livius.org/sources/content/deir-alla-inscription/","Livius.org: Deir 'Alla Inscription"),
  ("https://www.worldhistory.org/image/10089/the-balam-text-from-deir-alla/","World History Encyclopedia: The Balaam text from Deir 'Alla"),
  ("https://en.wikipedia.org/wiki/Deir_Alla_inscription",W+"Deir Alla inscription")])
a("ketef_hinnom_amulets","Ketef Hinnom silver amulets",2,"late 7th-6th century BCE",
 "Two rolled silver amulets from a burial cave at Ketef Hinnom, Jerusalem (Israel Museum), inscribed with a text close to the Priestly Blessing of Numbers 6:24-26. They are the earliest known artefacts bearing a text paralleling the Torah.",
 [("https://artsandculture.google.com/asset/priestly-benediction-on-amulets/WgGs7fls-QiYdw","Israel Museum via Google Arts & Culture: Priestly benediction on amulets"),
  ("https://cojs.org/silver_scroll_amulets_from_ketef_hinnom-_c-_600_bce/","Center for Online Judaic Studies: Silver Scroll Amulets from Ketef Hinnom")])
a("kuntillet_ajrud","Kuntillet 'Ajrud and Khirbet el-Qom inscriptions",2,"c. 800 BCE (Kuntillet 'Ajrud); 8th century BCE (Khirbet el-Qom)",
 "Hebrew and Phoenician-script inscriptions from the way-station at Kuntillet 'Ajrud in northern Sinai invoking 'YHWH of Samaria/Teman and his asherah', and the related tomb inscription of Uriyahu at Khirbet el-Qom near Hebron.",
 [("https://en.wikipedia.org/wiki/Kuntillet_Ajrud_inscriptions",W+"Kuntillet Ajrud inscriptions"),
  ("https://en.wikipedia.org/wiki/Khirbet_el-Qom",W+"Khirbet el-Qom")])
a("tel_arad","Tel Arad (Iron Age fortress, sanctuary and ostraca)",2,"Early Bronze city; Iron Age fortress c. 10th-6th century BCE",
 "Site in the northern Negev with an Iron Age Judahite fortress containing a sanctuary with standing stone(s) and two incense altars (reconstructed in the Israel Museum) and Hebrew ostraca. No Late Bronze occupation has been found.",
 [("https://artsandculture.google.com/asset/reconstruction-of-the-holy-of-holies-from-the-sanctuary-at-arad-unknown/ggHeEKLjSSn8kw","Israel Museum via Google Arts & Culture: Reconstruction of the Holy of Holies from the sanctuary at Arad"),
  ("https://en.wikipedia.org/wiki/Tel_Arad",W+"Tel Arad")])
a("timna","Timna Valley copper mines and Hathor shrine",2,"c. 14th-10th century BCE (New Kingdom and early Iron Age)",
 "Copper-mining district north of Eilat with an Egyptian Hathor shrine later reused (with Midianite/Qurayyah pottery and a copper serpent figurine). Camel bones from the smelting sites also bear on camel domestication.",
 [("https://embassies.gov.il/MFA/IsraelExperience/history/Pages/Archaeological%20Sites%20in%20Israel%20-%20Timna-%20Valley%20of.aspx","Israel Ministry of Foreign Affairs: Timna, Valley of the Ancient Copper Mines"),
  ("https://www.jewishvirtuallibrary.org/timna","Jewish Virtual Library: Archaeology in Israel, Timna"),
  ("https://image-database.nes.lsa.umich.edu/items/show/68","University of Michigan Near Eastern Studies image database: Timna, Temple of Hathor")])
a("faynan","Faynan (Feinan / biblical Punon) copper district",2,"Iron Age smelting c. 12th-9th century BCE",
 "Copper ore district in the Wadi Arabah (southern Jordan), including Khirbat en-Nahas, whose radiocarbon-dated Iron Age smelting bears on early Edomite polity and on the station Punon.",
 [("https://pmc.ncbi.nlm.nih.gov/articles/PMC2575442/","Levy et al. 2008, PNAS: High-precision radiocarbon dating and historical biblical archaeology in southern Jordan"),
  ("https://levlab.ucsd.edu/resources/ELRAP-Publications/Edom-and-Copper.pdf","UC San Diego Levantine Archaeology Laboratory: Edom and Copper (PDF)"),
  ("https://en.wikipedia.org/wiki/Khirbat_en-Nahas",W+"Khirbat en-Nahas")])
a("proto_sinaitic","Serabit el-Khadim and Proto-Sinaitic inscriptions",2,"c. 1900-1500 BCE",
 "Egyptian turquoise-mining temple of Hathor in south-west Sinai, with early alphabetic (Proto-Sinaitic) inscriptions left by Semitic workers, e.g. on the sandstone sphinx British Museum EA 41748.",
 [("https://www.britishmuseum.org/collection/object/Y_EA41748","British Museum collection: Sandstone sphinx with Proto-Sinaitic inscription, EA 41748"),
  ("https://en.wikipedia.org/wiki/Serabit_el-Khadim_proto-Sinaitic_inscriptions",W+"Serabit el-Khadim proto-Sinaitic inscriptions")])
a("tell_el_daba_avaris","Tell el-Dab'a (Avaris), Hyksos capital",2,"c. 1900-1530 BCE (Middle Bronze occupation)",
 "Site in the eastern Nile Delta with extensive Middle Bronze Age Levantine (Asiatic) settlement, culminating in the Hyksos capital Avaris. Excavated by the Austrian Archaeological Institute under M. Bietak.",
 [("https://www.oeaw.ac.at/en/oeai/institute/branches/cairo/excavations-projects/tell-el-dab%CA%BFa","Austrian Archaeological Institute (ÖAW): Tell el-Dabʿa excavation project"),
  ("https://en.wikipedia.org/wiki/Tell_el-Dab%27a",W+"Tell el-Dab'a")])
a("pi_ramesses","Pi-Ramesses (Qantir)",2,"c. 1290-1100 BCE",
 "Delta residence city founded by Ramesses II at Qantir, adjacent to Tell el-Dab'a. It is commonly equated with biblical Raamses and bears on the date of the exodus tradition.",
 [("https://www.britannica.com/place/Per-Ramessu","Encyclopaedia Britannica: Per Ramessu"),
  ("https://en.wikipedia.org/wiki/Pi-Ramesses",W+"Pi-Ramesses")])
a("pithom_wadi_tumilat","Pithom and the Wadi Tumilat (Tell el-Maskhuta, Tell er-Retaba, Tjeku)",2,"New Kingdom to Saite period",
 "Sites in the Wadi Tumilat on Egypt's eastern frontier proposed for biblical Pithom and Succoth (Egyptian Tjeku); the region is also commonly identified with Goshen.",
 [("https://en.wikipedia.org/wiki/Tell_el-Maschuta",W+"Tell el-Maschuta"),
  ("https://en.wikipedia.org/wiki/Wadi_Tumilat",W+"Wadi Tumilat"),
  ("https://en.wikipedia.org/wiki/Pithom",W+"Pithom")])
a("kadesh_barnea","Kadesh-barnea ('Ein el-Qudeirat / Tell el-Qudeirat)",2,"fortresses c. 10th-6th century BCE",
 "Oasis site in north-east Sinai commonly identified with Kadesh-barnea; R. Cohen's excavations found a sequence of Iron Age fortresses but no Late Bronze remains.",
 [("https://library.biblicalarchaeology.org/article/kadesh-barnea-in-the-bible-and-on-the-ground/","Biblical Archaeology Society Library: Kadesh-Barnea, In the Bible and on the Ground"),
  ("https://ebooks.mpdl.mpg.de/ebooks/Record/EB002198009","Max Planck Digital Library record: Excavations at Kadesh Barnea (Tell el-Qudeirat) 1976-1982"),
  ("https://en.wikipedia.org/wiki/Tell_el-Qudeirat",W+"Tell el-Qudeirat")])
a("tell_el_kheleifeh","Tell el-Kheleifeh (proposed Ezion-geber)",2,"c. 8th-4th century BCE",
 "Small fortified site at the head of the Gulf of Aqaba excavated by N. Glueck and identified by him with Ezion-geber; G. Pratico's reappraisal dates its occupation to the Iron Age II and later.",
 [("https://library.biblicalarchaeology.org/where-is-ezion-geber-a-reappraisal-of-the-site-archaeologist-nelson-glueck-identified-as-king-solomons-red-sea-port/","Biblical Archaeology Society Library: Where is Ezion-geber? A reappraisal (G. Pratico)"),
  ("https://en.wikipedia.org/wiki/Tell_el-Kheleifeh",W+"Tell el-Kheleifeh")])
a("gilgamesh_xi","Epic of Gilgamesh, Tablet XI (Flood Tablet)",2,"Standard Babylonian version; Nineveh copy 7th century BCE",
 "Eleventh tablet of the Standard Babylonian Gilgamesh epic, in which Utnapishtim recounts the flood: boat construction and pitch, the storm, the landing on Mount Nimush, the release of birds and the sacrifice whose odour the gods smell.",
 [("https://www.britishmuseum.org/collection/object/W_K-3375","British Museum collection: Flood Tablet, K.3375"),
  ("https://artsandculture.google.com/asset/the-flood-tablet-relating-part-of-the-epic-of-gilgamesh/wQGL1dmyVmXRYA","British Museum via Google Arts & Culture: The Flood Tablet"),
  ("https://cdli.ox.ac.uk/wiki/the_flood_tablet","CDLI wiki: The Flood Tablet")])
a("atrahasis","Atrahasis Epic and related flood texts (Ziusudra; Ark Tablet)",2,"Old Babylonian version c. 1650 BCE; later copies",
 "Akkadian epic of human creation and the flood, with the hero Atrahasis; related to the Sumerian Ziusudra flood story and the Old Babylonian 'Ark Tablet'.",
 [("https://www.britishmuseum.org/collection/object/W_DT-42","British Museum collection: Flood Tablet DT.42 (Neo-Assyrian copy of Atrahasis)"),
  ("https://seal.huji.ac.il/node/27127","SEAL (Sources of Early Akkadian Literature): Atraḫasis SB Flood (Nineveh)"),
  ("https://en.wikipedia.org/wiki/Atra-Hasis",W+"Atra-Hasis")])
a("enuma_elish","Enuma Elish (Babylonian Epic of Creation)",2,"late 2nd millennium BCE (composition); 1st-millennium copies",
 "Babylonian cosmogony in seven tablets in which Marduk defeats Tiamat, splits her body to form sky and earth, sets the celestial bodies and the calendar, and is enthroned.",
 [("https://worldhistory.org/article/225","World History Encyclopedia: Enuma Elish, The Babylonian Epic of Creation, full text"),
  ("https://en.wikipedia.org/wiki/En%C5%ABma_Eli%C5%A1",W+"Enūma Eliš")])
a("sumerian_king_list","Sumerian King List (and Berossus' antediluvian kings)",2,"c. 1800 BCE (Weld-Blundell Prism); Berossus c. 280 BCE",
 "Sumerian list of kings beginning with antediluvian rulers of fabulous reign-lengths (including Enmeduranki of Sippar) before the flood; later echoed by Berossus' ten antediluvian kings.",
 [("https://ashmolean.org/node/178641","Ashmolean Museum: Sumerian King List prism, AN1923.444"),
  ("https://cdli.ox.ac.uk/wiki/the_sumerian_king_list_skl","CDLI wiki: The Sumerian King List"),
  ("https://www.worldhistory.org/image/21529/the-weld-blundell-prism-version-of-sumerian-king-l/","World History Encyclopedia: The Weld-Blundell Prism")])
a("sargon_birth_legend","Sargon of Akkad Birth Legend",2,"Neo-Assyrian copies, 7th century BCE",
 "Akkadian pseudo-autobiography in which Sargon of Akkad is set by his mother in a reed basket sealed with bitumen and cast on the river, later rescued and raised; compared with Exodus 2.",
 [("https://sourcebooks.web.fordham.edu/ancient/2300sargon1.asp","Fordham Internet Ancient History Sourcebook: The Legend of Sargon of Akkadê"),
  ("https://www.worldhistory.org/article/746/the-legend-of-sargon-of-akkad/","World History Encyclopedia: The Legend of Sargon of Akkad")])
a("sa_gig","Babylonian Diagnostic Handbook (SA.GIG / Sakikku)",2,"edited by Esagil-kin-apli, 11th century BCE",
 "Mesopotamian medical-diagnostic omen series in forty tablets, including descriptions of skin conditions compared with the diagnosis of sara'at in Leviticus 13.",
 [("https://discovery-pp.ucl.ac.uk/id/eprint/10050562/1/Geller_%5B9781501504914%20-%20Assyrian%20and%20Babylonian%20Scholarly%20Text%20Catalogues%5D%20A%20Babylonian%20Hippocrates.pdf","M. J. Geller, A Babylonian Hippocrates (UCL Discovery, PDF)"),
  ("https://en.wikipedia.org/wiki/Esagil-kin-apli",W+"Esagil-kin-apli")])
a("kudurru","Babylonian kudurru boundary stones",2,"c. 14th-7th century BCE",
 "Inscribed stone monuments recording land grants, carved with divine symbols and ending in curses on anyone who moves the boundary or alters the text.",
 [("https://www.britishmuseum.org/collection/object/W_1894-0115-517","British Museum collection: Kudurru of Adad-ibni, 1894,0115.517"),
  ("https://www.worldhistory.org/image/6975/boundary-stone-from-mesopotamia/","World History Encyclopedia: Boundary Stone from Mesopotamia")])
a("assyrian_royal_inscriptions","Neo-Assyrian royal inscriptions, annals and reliefs",2,"9th-7th century BCE",
 "Annals and display inscriptions of Assyrian kings (Shalmaneser III, Tiglath-pileser III, Sennacherib, Esarhaddon, Ashurbanipal) and palace reliefs (e.g. Lachish). They name Levantine and Arabian polities and document deportation, siege and punishment practices.",
 [("https://oracc.museum.upenn.edu/rinap/rinap5p1/","ORACC RINAP 5/1: Royal Inscriptions of Ashurbanipal"),
  ("https://isaw.nyu.edu/publications/awol-index/html/oracc.museum.upenn.edu/rinap.html","ISAW AWOL index: RINAP, Royal Inscriptions of the Neo-Assyrian Period")])
a("beni_hasan","Beni Hasan tomb painting of Khnumhotep II (Aamu procession)",2,"c. 1890 BCE (Year 6 of Senusret II)",
 "Wall painting in tomb BH 3 of the nomarch Khnumhotep II depicting a group of Asiatic (Aamu) men, women and donkeys led by Abisha entering Egypt with goods.",
 [("https://www.metmuseum.org/art/collection/search/544548","Metropolitan Museum of Art: Leaders of the Aamu of Shu (facsimile, tomb of Khnumhotep II)"),
  ("https://en.wikipedia.org/wiki/Khnumhotep_II",W+"Khnumhotep II")])
a("papyrus_brooklyn","Papyrus Brooklyn 35.1446",2,"c. 1809-1743 BCE",
 "Hieratic papyrus of the late Middle Kingdom, recording a Theban noblewoman's claim to 95 household servants, 45 with Asiatic (Northwest Semitic) names including Shiphrah, and referring to the 'great prison'.",
 [("https://brooklynmuseum.org/opencollection/objects/3369","Brooklyn Museum: Portion of a Historical Text (35.1446a-e)"),
  ("https://en.wikipedia.org/wiki/Papyrus_Brooklyn_35.1446",W+"Papyrus Brooklyn 35.1446")])
a("papyrus_anastasi_vi","Papyrus Anastasi VI and Ramesside model letters (Shasu of Edom)",2,"c. 1200 BCE (reign of Merneptah / Seti II)",
 "Late Egyptian school miscellany (British Museum EA 10245) including a frontier report that Shasu tribes of Edom were admitted past the fortress of Tjeku to the pools of Pithom; other Anastasi papyri concern brick quotas.",
 [("https://thesaurus-linguae-aegyptiae.de/object/IDY4E6RTAZBGDIYBZYM5OL2CC4","Thesaurus Linguae Aegyptiae: pAnastasi VI = pBM EA 10245"),
  ("https://intertextual.bible/book/papyrus-anastasi-vi","Intertextual.bible: Papyrus Anastasi VI")])
a("execration_texts","Egyptian Execration Texts",2,"c. 19th-18th century BCE",
 "Inscribed bowls and figurines naming foreign rulers and places to be ritually cursed, including early mentions of Levantine towns (e.g. Jerusalem, Shechem) and names compared with the Anakim and Shutu.",
 [("https://cojs.org/egyptian_curse_figurine-_c-1800_bce/","Center for Online Judaic Studies: Egyptian Curse Figurine"),
  ("https://image-database.nes.lsa.umich.edu/items/show/48","University of Michigan Near Eastern Studies image database: Saqqara Execration Text"),
  ("https://en.wikipedia.org/wiki/Execration_texts",W+"Execration texts")])
a("philistines_caphtor","Philistines, Caphtor and the Sea Peoples (incl. Medinet Habu reliefs)",2,"12th century BCE onward",
 "Evidence for Philistine settlement in Canaan of Aegean affinity, Egyptian Keftiu / Akkadian Kaptara (Crete), and the Medinet Habu reliefs and texts of Ramesses III depicting the Peleset; ancient DNA from Ashkelon.",
 [("https://pmc.ncbi.nlm.nih.gov/articles/PMC6609216/","Feldman et al. 2019, Science Advances: Ancient DNA sheds light on the genetic origins of early Iron Age Philistines"),
  ("https://isac.uchicago.edu/sites/default/files/uploads/shared/docs/oip8.pdf","ISAC (Oriental Institute), OIP 8: Medinet Habu I, Earlier Historical Records of Ramses III (PDF)"),
  ("https://www.biblicalarchaeology.org/daily/people-cultures-in-the-bible/illuminating-the-philistines-origins/","Biblical Archaeology Society: Illuminating the Philistines' Origins")])
a("kadesh_reliefs_ramesses","Kadesh (Qadesh) battle reliefs and inscriptions of Ramesses II",2,"c. 1274 BCE",
 "Poem, bulletin and reliefs of Ramesses II's battle against the Hittites at Qadesh, carved on several temples; they depict the Egyptian chariotry and the rectangular camp with the king's tent.",
 [("https://memphis.edu/hypostyle/tour_hall/ramesses_ii_scenes.php","University of Memphis, Karnak Great Hypostyle Hall Project: War scenes of Ramesses II"),
  ("https://en.wikipedia.org/wiki/Kadesh_inscriptions",W+"Kadesh inscriptions")])
a("rekhmire","Tomb of Rekhmire (TT 100) and the Duties of the Vizier",2,"c. 1479-1425 BCE",
 "Theban tomb of the vizier Rekhmire, containing the 'Duties of the Vizier' text and scenes of foreign tribute bearers and of brickmaking by foreign labourers.",
 [("https://www.metmuseum.org/art/collection/search/544648","Metropolitan Museum of Art: Brickmakers Getting Water from a Pool, Tomb of Rekhmire (facsimile)"),
  ("https://www.metmuseum.org/art/collection/search/544614","Metropolitan Museum of Art: Facsimile painting from the tomb of Rekhmire")])
a("tutankhamun","Tomb of Tutankhamun (trumpets, Anubis shrine, carrying-pole furniture)",2,"c. 1323 BCE",
 "Objects from the tomb of Tutankhamun (KV 62) cited as parallels: the silver and bronze trumpets and the Anubis shrine and other portable chests carried on poles.",
 [("https://tutankhamun.griffith.ox.ac.uk/object-records/175","Griffith Institute, Tutankhamun archive: object 175, silver trumpet (JE 62007)"),
  ("https://en.wikipedia.org/wiki/Tutankhamun%27s_trumpets",W+"Tutankhamun's trumpets"),
  ("https://en.wikipedia.org/wiki/Anubis_shrine",W+"Anubis shrine")])
a("famine_stela","Famine Stela (Sehel Island)",2,"Ptolemaic period (2nd century BCE), set in the reign of Djoser",
 "Rock-cut hieroglyphic inscription on Sehel Island near Aswan describing a seven-year famine caused by low Nile floods under Djoser and its relief through the god Khnum.",
 [("https://madainproject.com/famine_stela","Madain Project: Famine Stela"),
  ("https://en.wikipedia.org/wiki/Famine_Stela",W+"Famine Stela")])
a("egyptian_instructions","Egyptian wisdom instructions (Amenemope, Merikare, Ptahhotep, Eloquent Peasant)",2,"c. 2000-1000 BCE",
 "Egyptian didactic literature cited on boundary-stone removal and honest weights (Amenemope), attitudes to Asiatics (Merikare), the ideal lifespan of 110 years (Ptahhotep) and royal justice.",
 [("https://www.britishmuseum.org/collection/object/Y_EA10474-1","British Museum collection: Papyrus EA 10474 (Teaching of Amenemope)"),
  ("https://en.wikipedia.org/wiki/Instruction_of_Amenemope",W+"Instruction of Amenemope")])
a("egyptian_papyri_other","Other Egyptian papyri (dream book, Ipuwer, Leiden I 348, Westcar, d'Orbiney, Ebers, Wilbour)",2,"c. 1800-1150 BCE",
 "Group of Egyptian papyri cited for specific details: the Chester Beatty III dream book, the Admonitions of Ipuwer ('the river is blood'), Papyrus Leiden I 348 ('apiru hauling stone), Westcar wonder tales, the Tale of Two Brothers, medical Papyrus Ebers and the Wilbour land survey.",
 [("https://www.britishmuseum.org/collection/object/Y_EA10683-1","British Museum collection: Papyrus Chester Beatty III (dream book), EA 10683,1"),
  ("https://www.worldhistory.org/article/981/the-admonitions-of-ipuwer/","World History Encyclopedia: The Admonitions of Ipuwer"),
  ("https://en.wikipedia.org/wiki/Ipuwer_Papyrus",W+"Ipuwer Papyrus")])
a("egyptian_topographical_lists","Egyptian topographical lists (Thutmose III, Ramesses II, Shoshenq I)",2,"c. 1450-925 BCE",
 "Name-ring lists of conquered Levantine places carved at Karnak and elsewhere, including the Bubastite Portal list of Shoshenq I naming Arad, and Ramesside lists naming Transjordanian sites.",
 [("https://digitalkarnak.ucsc.edu/archive/Bubastite-Portal","Digital Karnak (UCSC): Bubastite Portal"),
  ("https://en.wikipedia.org/wiki/Bubastite_Portal",W+"Bubastite Portal")])
a("hurrians","Hurrians (Horites)",2,"c. 2300-1200 BCE",
 "Non-Semitic people of northern Mesopotamia, Syria and Anatolia (kingdom of Mitanni) also present in Late Bronze Canaan; often compared with the biblical Horites.",
 [("https://www.worldhistory.org/Hurrians/","World History Encyclopedia: Hurrians"),
  ("https://www.britannica.com/topic/Hurrian","Encyclopaedia Britannica: Hurrian")])
a("megiddo_ivories_ahiram","Megiddo ivories and Ahiram sarcophagus (cherub-throne iconography)",2,"c. 1300-1000 BCE",
 "Carved ivories from Late Bronze Megiddo (ISAC Chicago and Rockefeller Museum) and the sarcophagus of Ahiram of Byblos, both depicting a ruler on a throne flanked by winged sphinxes (cherubim).",
 [("https://isac.uchicago.edu/node/3214","ISAC (Oriental Institute), OIP 52: The Megiddo Ivories (G. Loud)"),
  ("https://library.biblicalarchaeology.org/department/world-wonders-the-megiddo-ivories/","Biblical Archaeology Society Library: World Wonders, The Megiddo Ivories"),
  ("https://en.wikipedia.org/wiki/Ahiram_sarcophagus",W+"Ahiram sarcophagus")])
a("hittite_rituals","Hittite rituals (elimination, purification and birth rituals)",2,"c. 15th-13th century BCE",
 "Hittite ritual texts such as those of Ashella and Uhhamuwa, which drive a plague away by sending animals to enemy land, and purification and birth rituals; compared with the Day of Atonement goat and Numbers 19.",
 [("https://www.hethport.uni-wuerzburg.de/CTH/index.php?lang=EN","Hethitologie-Portal Mainz: Catalog of Hittite Texts (CTH), rituals")])
a("elephantine_papyri","Elephantine papyri",2,"5th century BCE",
 "Aramaic documents of the Judean garrison at Elephantine in Upper Egypt, including the 'Passover Papyrus' (TAD A4.1) and marriage contracts with divorce clauses.",
 [("https://www.worldhistory.org/image/10468/the-passover-papyrus-from-elephantine/","World History Encyclopedia: The Passover Papyrus from Elephantine"),
  ("https://en.wikipedia.org/wiki/Elephantine_papyri_and_ostraca",W+"Elephantine papyri and ostraca")])
a("gezer_calendar","Gezer Calendar",2,"10th century BCE",
 "Small limestone tablet from Gezer (Istanbul Archaeology Museums) listing the agricultural months (ingathering, sowing, flax, barley, harvest, vintage, summer fruit), the earliest known such calendar in Hebrew or a related script.",
 [("https://www.livius.org/pictures/israel/gezer/the-gezer-calendar/","Livius.org: The Gezer Calendar"),
  ("https://www.biblicalarchaeology.org/daily/biblical-artifacts/inscriptions/the-gezer-calendar/","Biblical Archaeology Society: The Gezer Calendar"),
  ("https://en.wikipedia.org/wiki/Gezer_calendar",W+"Gezer calendar")])
a("mesad_hashavyahu","Mesad Hashavyahu (Yavneh-Yam) ostracon",2,"c. 630 BCE",
 "Hebrew ostracon in which a harvest labourer petitions an official for the return of his confiscated garment, paralleling Exodus 22 and Deuteronomy 24.",
 [("https://cojs.org/mezad_hashavyahu_ostracon-_c-_630_bce/","Center for Online Judaic Studies: Mezad Hashavyahu Ostracon"),
  ("https://en.wikipedia.org/wiki/Yavne-Yam_ostracon",W+"Yavne-Yam ostracon")])
a("tel_dan_stele","Tel Dan Stele ('House of David')",2,"9th century BCE",
 "Fragmentary Aramaic victory stele from Tel Dan (Israel Museum) referring to a king of Israel and the 'house of David' (bytdwd).",
 [("https://artsandculture.google.com/asset/house-of-david-inscribed-on-a-victory-stele-unknown/YAGtlBR_7SLNYg?hl=en","Israel Museum via Google Arts & Culture: 'House of David' inscribed on a victory stele"),
  ("https://en.wikipedia.org/wiki/Tel_Dan_stele",W+"Tel Dan stele")])
a("samaria_ostraca","Samaria ostraca",2,"early 8th century BCE",
 "Hebrew administrative ostraca from Samaria recording deliveries of wine and oil, with district and clan names (e.g. Shechem, Hepher, Noah, Hoglah, Milcah, Abiezer) matching Manassite clans in Numbers and Joshua.",
 [("https://en.wikipedia.org/wiki/Samaria_Ostraca",W+"Samaria Ostraca")])
a("judahite_weights","Inscribed Judahite weights (shekel, beqa', gerah, nesef)",2,"c. 8th-6th century BCE",
 "Dome-shaped stone weights of the Judahite system inscribed with denominations such as beqa' (half-shekel) and gerah numerals, used to evaluate the sanctuary shekel and related figures.",
 [("https://cojs.org/beqa-_weight-_7th-6th_century_bce/","Center for Online Judaic Studies: Beqa' Weight, 7th-6th century BCE"),
  ("https://www.biblicalarchaeology.org/daily/biblical-sites-places/temple-at-jerusalem/iron-age-weight-found-near-temple-mount/","Biblical Archaeology Society: Iron Age weight found near Temple Mount")])
a("tell_balata_shechem","Tell Balata (Shechem)",2,"Middle Bronze to Hellenistic periods",
 "Excavated mound of ancient Shechem near Nablus with Middle Bronze fortifications and temple, Late Bronze occupation and destruction layers; mentioned in Execration Texts and Amarna letters.",
 [("https://www.universiteitleiden.nl/en/research/research-projects/archaeology/tell-balata-archaeological-park","Leiden University: Tell Balata Archaeological Park project"),
  ("https://en.wikipedia.org/wiki/Tell_Balata",W+"Tell Balata")])
a("machpelah_haram","Cave of the Patriarchs / Haram el-Khalil (Hebron)",2,"Herodian enclosure, late 1st century BCE",
 "Monumental Herodian enclosure in Hebron over caves traditionally identified with the cave of Machpelah.",
 [("https://dig.corps-cmhl.huji.ac.il/rep_church_full/18051","Corpus of Crusader and Medieval Holy Land (HUJI): Hebron, Haram el-Khalil, Cave of the Patriarchs"),
  ("https://library.biblicalarchaeology.org/article/patriarchal-burial-site-explored-for-first-time-in-700-years/","Biblical Archaeology Society Library: Patriarchal Burial Site Explored for First Time in 700 Years")])
a("bab_edh_dhra","Bab edh-Dhra, Numeira and Tall el-Hammam (Dead Sea plain sites)",2,"Early Bronze Age (c. 3300-2300 BCE); Tall el-Hammam to Middle Bronze",
 "Early Bronze Age towns and cemeteries on the south-east Dead Sea plain with destruction or abandonment layers, often discussed in relation to the cities of the plain.",
 [("https://whitelevy.fas.harvard.edu/publications/babe-dh-dhra-excavations-town-site-1975-1981","Harvard White-Levy Program: Bâb edh-Dhrâʿ, Excavations at the Town Site (1975-1981)"),
  ("https://en.wikipedia.org/wiki/Bab_edh-Dhra",W+"Bab edh-Dhra")])
a("tell_hesban","Tell Hesban (Heshbon)",2,"Iron Age I onward; no Late Bronze remains",
 "Mound in Jordan identified with Heshbon, excavated by the Andrews University Heshbon Expedition, which found no Late Bronze occupation.",
 [("https://library.biblicalarchaeology.org/article/the-search-for-biblical-heshbon/","Biblical Archaeology Society Library: The Search for Biblical Heshbon"),
  ("https://andrews.elsevierpure.com/ws/portalfiles/portal/40001662/Hesban%2006_Tell%20Hesban%20and%20Vicinity%20in%20the%20Iron%20Age.pdf","Andrews University, Hesban 6: Tell Hesban and Vicinity in the Iron Age (PDF)")])
a("tel_beersheba","Tel Beersheba (Tel Be'er Sheva)",2,"Iron Age II (c. 10th-8th century BCE)",
 "Excavated Iron Age Judahite town in the northern Negev; dismantled ashlar blocks reassembled as a four-horned altar (Israel Museum).",
 [("https://artsandculture.google.com/asset/sacrificial-altar/pgFOHb6WHbDp4A","Israel Museum via Google Arts & Culture: Sacrificial altar (Tel Beersheba)"),
  ("https://embassies.gov.il/MFA/IsraelExperience/history/Pages/Archaeological%20Sites%20in%20Israel%20-%20Beersheba.aspx","Israel Ministry of Foreign Affairs: Archaeological Sites in Israel, Beersheba"),
  ("https://en.wikipedia.org/wiki/Tel_Be%27er_Sheva",W+"Tel Be'er Sheva")])
a("mount_ebal","Mount Ebal site (Zertal)",2,"Iron Age I (c. 1200-1130 BCE)",
 "Iron Age I stone structure on Mount Ebal excavated by A. Zertal and interpreted by him as an altar, by others as a farmhouse or watchtower.",
 [("https://library.biblicalarchaeology.org/sidebar/the-mt-ebal-site/","Biblical Archaeology Society Library: The Mt. Ebal Site"),
  ("https://en.wikipedia.org/wiki/Mount_Ebal_site",W+"Mount Ebal site")])
a("qurayyah","Qurayyah and Qurayyah (Midianite) painted ware",2,"c. 13th-12th century BCE",
 "Oasis site in north-west Arabia (Hejaz) and its distinctive painted pottery, also found at Timna, used as an archaeological marker of Midian.",
 [("https://library.biblicalarchaeology.org/sidebar/dating-qurayyahs-pottery/","Biblical Archaeology Society Library: Dating Qurayyah's Pottery"),
  ("https://en.wikipedia.org/wiki/Qurayya_ware",W+"Qurayya ware (Midianite pottery)")])
a("punic_tophet","Phoenician-Punic tophet and mlk inscriptions",2,"c. 8th-2nd century BCE",
 "Sacred precincts (e.g. Carthage) containing urns of infant cremations and stelae with mlk dedications, central to the debate on molech and child sacrifice.",
 [("https://www.worldhistory.org/Tophet/","World History Encyclopedia: Tophet"),
  ("https://en.wikipedia.org/wiki/Carthage_tophet",W+"Carthage tophet")])
a("josephus","Flavius Josephus, Jewish Antiquities",3,"c. 93-94 CE",
 "Greek history of the Jews by Josephus, whose first books retell Genesis-Deuteronomy with interpretive additions (e.g. Ant. 1.214 on Arab circumcision at thirteen).",
 [("https://www.gutenberg.org/ebooks/2848","Project Gutenberg: Antiquities of the Jews (W. Whiston translation)"),
  ("https://atlas.perseus.tufts.edu/library/urn:cts:greekLit:tlg0526.tlg001.perseus-eng2/","Perseus Scaife Viewer: Josephus, Antiquitates Judaicae (English)")])
a("greek_historians_egypt","Greek historians on Egypt (Herodotus Book 2; Diodorus Siculus Book 1)",3,"Herodotus c. 430 BCE; Diodorus c. 60-30 BCE",
 "Classical Greek accounts of Egyptian customs cited for circumcision, purity and table separation, embalming periods and land tenure; included at tier 3 as classical (not first-century CE) writers.",
 [("https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Herodotus/2a*.html","LacusCurtius: Herodotus, Histories Book II (Godley translation)"),
  ("https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Diodorus_Siculus/1A*.html","LacusCurtius: Diodorus Siculus, Library of History Book I"),
  ("https://topostext.org/work/133","ToposText: Diodorus Siculus, Library 1-7")])
a("nash_qumran_phylacteries","Nash Papyrus and Qumran tefillin and mezuzot",5,"2nd-1st century BCE (Nash Papyrus); 1st century BCE-1st century CE (Qumran)",
 "Early Hebrew textual witnesses to the Decalogue and the Shema (Nash Papyrus, Cambridge University Library MS Or. 233) and to Deuteronomy 6 and 11 in phylacteries and mezuzot from Qumran.",
 [("https://cudl.lib.cam.ac.uk/view/MS-OR-00233/3","Cambridge Digital Library: Nash Papyrus (MS Or. 233)"),
  ("https://www.loc.gov/exhibits/scrolls/scr2.html","Library of Congress, Scrolls from the Dead Sea exhibition"),
  ("https://www.biblicalarchaeology.org/daily/biblical-artifacts/dead-sea-scrolls/qumran-phylacteries-reveal-nine-new-dead-sea-scrolls/","Biblical Archaeology Society: Qumran phylacteries reveal nine new Dead Sea Scrolls")])
json.dump(R,open('/tmp/work/register.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(R), sum(1 for r in R if r['urls']))
