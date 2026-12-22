import re, json, sys
P = {
 'laws_hammurabi': r"Hammurabi|\bLH \d",
 'laws_eshnunna': r"Eshnunna",
 'hittite_laws': r"Hittite Laws|Hittite and Mesopotamian protection",
 'middle_assyrian_laws': r"Middle Assyrian Laws",
 'laws_lipit_ishtar': r"Lipit-Ishtar",
 'laws_ur_nammu': r"Ur-Nammu|Ur-Namma|Sumerian laws",
 'ammisaduqa_edict': r"Ammi-saduqa|misharum|mīšarum",
 'hittite_treaties': r"Hittite (vassal )?treat|Hittite and Syrian treat|Hittite and Neo-Assyrian (treat|loyal)|Hittite and Aramaic treaty|Hittite treat|Suppiluliuma|Alalakh|Hittite and Neo-Assyrian treaty",
 'esarhaddon_succession_treaty': r"Esarhaddon('s)? Succession|Esarhaddon Succession|Vassal Treaties|VTE|Neo-Assyrian treat|Neo-Assyrian Succession|SAA 2\.6|Hittite and Neo-Assyrian",
 'sefire_treaties': r"Sefire",
 'ugaritic_texts': r"Ugarit|KTU|Kirta|Aqhat|RS 18\.38|rpum|Baal cycle",
 'mari_texts': r"\bMari\b",
 'nuzi_texts': r"Nuzi",
 'emar_texts': r"Emar",
 'amarna_letters': r"Amarna (letter|and|sources)|Amarna,|\(Amarna|EA 365|Amarna letters",
 'merneptah_stele': r"Merneptah",
 'mesha_stele': r"Mesha",
 'deir_alla_inscription': r"Deir ?'?Alla",
 'ketef_hinnom_amulets': r"Ketef Hinnom",
 'kuntillet_ajrud': r"Kuntillet|Ajrud|Khirbet el-Qom",
 'tel_arad': r"\bArad\b",
 'timna': r"Timna\b",
 'faynan': r"Faynan|Feinan",
 'proto_sinaitic': r"Proto-Sinaitic|Serabit|Dophkah",
 'tell_el_daba_avaris': r"Dab'a|Avaris|Hyksos",
 'pi_ramesses': r"Pi-Ramesses|Qantir",
 'pithom_wadi_tumilat': r"Pithom|Maskhuta|Retaba|Tjeku|Wadi Tumilat",
 'kadesh_barnea': r"Kadesh-barnea|Qudeirat",
 'tell_el_kheleifeh': r"Kheleifeh",
 'gilgamesh_xi': r"Gilgamesh",
 'atrahasis': r"Atrahasis|Ark Tablet|Ziusudra",
 'enuma_elish': r"Enuma Elish",
 'sumerian_king_list': r"Sumerian King List|Enmeduranki|Berossus",
 'sargon_birth_legend': r"Sargon of Akkad",
 'sa_gig': r"SA\.GIG",
 'kudurru': r"kudurru",
 'assyrian_royal_inscriptions': r"Assyrian (royal inscriptions|annals|records|reliefs|tribute|deportation|impalement|court|astral|sources|geography|lamassu)|Assyrian and Babylonian (siege|deportation)|Tiglath-pileser|Ashurbanipal|Shalmaneser|Sennacherib|Rassam|Lachish reliefs|Esarhaddon's inscriptions|Assyrian\)",
 'beni_hasan': r"Beni Hasan",
 'papyrus_brooklyn': r"Brooklyn",
 'papyrus_anastasi_vi': r"Anastasi|Shasu",
 'execration_texts': r"[Ee]xecration",
 'philistines_caphtor': r"Philistin|Caphtor|Keftiu|Kaptara|Sea Peoples|Medinet Habu",
 'kadesh_reliefs_ramesses': r"Qadesh|Kadesh (inscriptions|reliefs)|Ramesses II Kadesh",
 'rekhmire': r"Rekhmire|Duties of the Vizier",
 'tutankhamun': r"Tutankhamun",
 'famine_stela': r"Famine Stela",
 'egyptian_instructions': r"Amenemope|Merikare|Ptahhotep|Eloquent Peasant",
 'egyptian_papyri_other': r"Chester Beatty|Ipuwer|Leiden 348|Westcar|d'Orbiney|Ebers|Wilbour",
 'egyptian_topographical_lists': r"topographical lists?|Thutmose III|Shishak|Shoshenq",
 'hurrians': r"Hurrian",
 'megiddo_ivories_ahiram': r"Megiddo ivories|Ahiram",
 'hittite_rituals': r"Hittite rituals?|Hittite birth|Hittite scapegoat|Ashella|Uhhamuwa|Hittite and other ANE purification",
 'elephantine_papyri': r"Elephantine",
 'gezer_calendar': r"Gezer [Cc]alendar|cf\. Gezer",
 'mesad_hashavyahu': r"Hashavyahu|Ḥashavyahu|Yavneh-Yam",
 'tel_dan_stele': r"Tel Dan inscription|house of David",
 'samaria_ostraca': r"Samaria ostraca",
 'judahite_weights': r"beka|beqa|[Ss]hekel weights|shekel and gerah|Judahite (shekel|weights)|weight systems of Iron Age Judah|inscribed shekel weights",
 'tell_balata_shechem': r"Balata",
 'machpelah_haram': r"Haram el-Khalil|Cave of the Patriarchs|Machpelah",
 'bab_edh_dhra': r"Bab edh-Dhra|Numeira|Tall el-Hammam",
 'tell_hesban': r"Hesban",
 'tel_beersheba': r"Beer-?sheba",
 'mount_ebal': r"Ebal",
 'qurayyah': r"Qurayyah",
 'punic_tophet': r"tophet|Punic mlk|mlk sacrificial",
 'josephus': r"Josephus",
 'greek_historians_egypt': r"Herodotus|Diodorus",
 'nash_qumran_phylacteries': r"Nash Papyrus|Qumran tefillin",
}

def mapit():
    out={}; cnt={k:0 for k in P}
    for line in open('/tmp/work/meta_candidates.tsv',encoding='utf-8'):
        f=line.rstrip('\n').split('\t')
        eid,note=f[0],f[2]
        ks=[k for k,p in P.items() if re.search(p,note)]
        out[eid]=ks
        for k in ks: cnt[k]+=1
    return out,cnt
if __name__=='__main__':
    import json as J; reg={r['key'] for r in J.load(open('/tmp/work/register.json'))}; assert set(P)==reg, (set(P)^reg)
    out,cnt=mapit()
    print(len(out), sum(1 for v in out.values() if v))
    for k,v in sorted(cnt.items(), key=lambda x:-x[1]): print(v,k)
    if len(sys.argv)>1:
        for line in open('/tmp/work/meta_candidates.tsv',encoding='utf-8'):
            f=line.rstrip('\n').split('\t')
            if not out[f[0]]: print('  -',f[2])
