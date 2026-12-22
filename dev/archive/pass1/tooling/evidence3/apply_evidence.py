"""Merge analysts' evidence outputs (evidence3/out/v*.json) into register.json and e.meta for every non-Torah passage.
Links: only URLs verified by the analyst who entered them; URLs from batches v03/v08/v19 count only where url_verification.json marks them verified."""
import json,glob,collections,re
D='/home/user/build/data/'; X='/mnt/project-files/matrix/evidence3/'
ALIAS={}
def al(canon,*others):
  for o in others: ALIAS[o]=canon
al('busayra_bozrah','busayra','buseirah_bozrah'); al('bethsaida_excavations','bethsaida_et_tell','bethsaida_sites')
al('galilee_boat','galilee_boat_ginosar'); al('el_jib_gibeon','gibeon_el_jib')
al('herodotus_histories','herodotus_histories_book1','herodotus_babylon','herodotus_ionian_geography')
al('hezekiah_royal_bulla','hezekiah_bulla'); al('jerusalem_586_destruction','jerusalem_babylonian_destruction','jerusalem_destruction_586')
al('broad_wall_jerusalem','jerusalem_broad_wall'); al('yehohanan_ossuary','jehohanan_heel','givat_hamivtar_crucified','yehohanan_crucified')
al('josephus_war','josephus_jewish_war'); al('justin_dialogue_trypho','justin_dialogue'); al('lachish_letters','lachish_ostraca')
al('lachish_gedaliah_bulla','gedaliah_seal_impression'); al('lmlk_seal_impressions','lmlk_jars'); al('mishnah','mishnah_sanhedrin')
al('nazareth_excavations','nazareth_archaeology'); al('papyrus_florence_61','p_florence_61'); al('philo_legatio','philo_embassy_to_gaius')
al('philo_in_flaccum','philo_flaccum'); al('pliny_natural_history','pliny_elder_nh'); al('pliny_letters','pliny_younger_letters')
al('qumran_aramaic_enoch','qumran_enoch_aramaic'); al('royal_steward_inscription','royal_steward_inscription_silwan')
al('samaria_ivories','samaria_palace_ivories'); al('nabonidus_sela_relief','sela_nabonidus_relief'); al('sennacherib_annals','sennacherib_prism')
al('siloam_tunnel_inscription','siloam_inscription'); al('stone_vessels','stone_vessels_chalk','stone_vessels_miqvaot')
al('suetonius_lives','suetonius_claudius','suetonius_claudius_25','suetonius_augustus'); al('susa_achaemenid_palace','susa_achaemenid')
al('tel_beth_shean','beth_shean'); al('tel_dan_sacred_precinct','tel_dan_sanctuary')
al('tell_qasile_ophir_ostracon','tel_qasile_ophir_ostracon','tell_qasile_ostracon','tell_qasile_ostracon_ophir','tel_qasile_ostraca')
al('theodotos_inscription','theodotus_inscription'); al('tiberius_denarius','tiberius_tribute_denarius')
al('araq_el_emir_tobiads','tobiad_araq_el_emir','tobiah_araq_el_emir'); al('uzziah_epitaph','uzziah_burial_plaque')
al('report_of_wenamun','wenamun','wenamun_report'); al('tel_shiloh','shiloh_khirbet_seilun'); al('ekron_royal_inscription','ekron_royal_dedicatory_inscription')
al('iron_age_highland_surveys','iron_i_highland_surveys'); al('alexander_son_of_simon_ossuary','alexander_simon_ossuary')
al('diodorus_bibliotheca','diodorus_siculus'); al('achaemenid_daric','persian_daric_coinage'); al('digest_justinian','roman_digest')
al('holy_sepulchre_excavations','holy_sepulchre_quarry'); al('persian_yehud_surveys','persian_yehud_settlement_archaeology')
al('nebuchadnezzar_inscriptions','nebuchadnezzar_building_inscriptions')
al('uruk_list_of_sages','uruk_apkallu_list'); al('yehud_seals_bullae','yehud_bullae_elnathan')
FIX={'herodotus_histories':('Herodotus, Histories','The Greek historian\'s inquiry (fifth century BCE) into the Persian Wars and the peoples of the Near East, Egypt and the Aegean, including Babylon, Persia and Egypt; specific passages are cited in each record.'),'josephus_against_apion':('Flavius Josephus, Against Apion','Josephus\'s defence of the antiquity of the Jews (late first century CE), quoting earlier historians such as Menander of Ephesus, Dius, Manetho and Berossus, and describing the Jewish scriptures (1.37-43); specific passages are cited in each record.')}
K=lambda k: ALIAS.get(k,k)
T3=re.compile(r'^(josephus|philo|tacitus|suetonius|pliny|cassius_dio|strabo|martial|seneca|petronius|valerius|plutarch|thallus|celsus_de)')
T4=re.compile(r'^(ignatius|first_clement|didache|justin|irenaeus|papias|eusebius|birkat)')
T5=re.compile(r'^(mishnah|megillat_taanit)')
tier=lambda k: 3 if T3.match(k) else 4 if T4.match(k) else 5 if T5.match(k) else 2
ver={v['url']:v['status'] for v in json.load(open(X+'url_verification.json'))}
reg=json.load(open(D+'register.json')); R={r['key']:r for r in reg}
withheld=collections.defaultdict(list); new={}
outs=sorted(glob.glob(X+'out/v*.json'))
for f in outs:
  b=f[-7:-5]; o=json.load(open(f))
  for s in o.get('newSources',[]):
    k=K(s['key'])
    if k in R and k not in new: continue
    r=new.setdefault(k,{'key':k,'name':s['name'],'tier':tier(k),'date':s.get('date',''),'what':s.get('what',''),'urls':[]})
    if s['key']==k and r.get('_alias'): r.update(name=s['name'],date=s.get('date',''),what=s.get('what',''),_alias=False)
    if s['key']!=k and not r['urls'] and len(r)==6: r['_alias']=True
    for u in s.get('urls',[]):
      if b in ('03','08','19') and ver.get(u['url'])!='verified': withheld[k].append(u); continue
      if u['url'] not in {x['url'] for x in r['urls']}: r['urls'].append(u)
for r in new.values():
  r.pop('_alias',None)
  if r['key'] in FIX: r['name'],r['what']=FIX[r['key']]
reg+= sorted(new.values(),key=lambda r:r['key']); R={r['key']:r for r in reg}
CORP=['fp','lp','wr','nt','dc']; data={};E={}
for c in CORP:
  d=json.load(open(D+c+'.json')); data[c]=d
  for e in (d['entries'] if isinstance(d,dict) else d): E[e['id']]=e
st=collections.Counter(); miss=[]; P=0
for f in outs:
  o=json.load(open(f))
  for pid,p in o['passages'].items():
    if pid not in E: miss.append(pid); continue
    recs=[]
    for x in p.get('records',[]):
      k=K(x['key'])
      if k not in R: miss.append((pid,k)); continue
      m={'key':k,'relation':x['relation'],'note':x.get('note',''),'basis':x.get('basis',''),'uncertain':bool(x.get('uncertain')),'name':R[k]['name'],'tier':R[k]['tier'],'claimKind':x.get('claimKind','')}
      for y in ('similar','differs','polemic'):
        if x.get(y): m[y]=x[y]
      recs.append(m); st[x['relation']]+=1
    E[pid]['meta']=recs
    if recs: P+=1
for c in CORP: json.dump(data[c],open(D+c+'.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(reg,open(D+'register.json','w'),ensure_ascii=False,indent=1)
json.dump(withheld,open(X+'withheld_urls.json','w'),ensure_ascii=False,indent=1)
print('register',len(reg),'new',len(new),'new with links',sum(1 for r in new.values() if r['urls']),'withheld keys',len(withheld),'urls',sum(map(len,withheld.values())))
print('passages with records',P,dict(st),'missing',len(miss),miss[:8])
