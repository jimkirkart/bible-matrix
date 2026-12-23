/* Site toolbar on every page: Read by unit, Overview, Search.
   - Read by unit returns to the place last read, or to the passage open in the matrix record.
   - Overview (index.html#overview) shows the statistics, ribbons and whole-canon charts, with no passage list.
   - Search: on the matrix record page the filter panel slides in; elsewhere a search field slides in
     and opens the results in the matrix page.
   - On the reading page, a scoped graph button and a Greek and Hebrew toggle sit in the unit bar. */
(function(){
const css=`
#gbar{position:sticky;top:0;z-index:62;display:flex;gap:6px;align-items:center;flex-wrap:wrap;justify-content:flex-end;padding:6px max(1.4vw,12px);background:var(--bg,#fff);border-bottom:1px solid var(--rule,var(--line,#ddd));font:14px "Source Sans 3",system-ui,sans-serif}
#gbar .gt{margin-right:auto;font-weight:700;color:inherit;text-decoration:none}
#gbar a.gl,#gbar button{font:inherit;padding:5px 10px;border:1px solid var(--rule,var(--line,#ccc));border-radius:4px;background:transparent;color:inherit;text-decoration:none;cursor:pointer;min-height:0;line-height:1.3}
#gbar a.gl[aria-current]{font-weight:700;border-color:currentColor}
#gsp{position:fixed;top:0;right:0;bottom:0;width:min(340px,90vw);z-index:70;background:var(--bg,#fff);border-left:1px solid var(--rule,var(--line,#ccc));padding:16px;transform:translateX(105%);transition:transform .2s;font:14px "Source Sans 3",system-ui,sans-serif;box-shadow:-4px 0 16px rgba(0,0,0,.15)}
#gsp.open{transform:none}
#gsp input{width:100%;box-sizing:border-box;font:16px "Source Sans 3",system-ui,sans-serif;padding:8px;min-height:44px;border:1px solid var(--rule,var(--line,#ccc));border-radius:4px;background:var(--bg,#fff);color:inherit}
body.mx .top a.btn:not([href^="idioms"]):not(#gwhole),body.rd header nav{display:none!important}
body.mx .wrap{grid-template-columns:minmax(0,1fr) minmax(0,1.35fr)}
body.mx .rail{position:fixed;top:0;left:0;bottom:0;width:min(300px,90vw);z-index:70;overflow:auto;background:var(--bg,#fff);border-right:1px solid var(--rule,#ccc);transform:translateX(-105%);transition:transform .2s;box-shadow:4px 0 16px rgba(0,0,0,.15)}
body.mx.rail-open .rail{transform:none}
body.mx.rail-dock .wrap{grid-template-columns:240px minmax(0,1fr) minmax(0,1.35fr)}
body.mx.rail-dock .rail{position:static;transform:none;box-shadow:none;width:auto;z-index:auto}
body.mx:not(.ovpage) :is(.lede,#figs,#ribbons,.shade,#rkey,#rlg,.viz,#gwhole){display:none}
body.mx.ovpage main.wrap{display:none}
body.noxw .xw{max-height:44px!important;overflow:hidden!important}
.xw{position:relative}
.xwt{position:sticky;top:0;float:right;margin:-4px -8px 0 10px;width:30px;height:30px;padding:0;border:1px solid var(--line,var(--rule,#ccc));border-radius:4px;background:var(--bg,#fff);color:inherit;font:700 18px/1 system-ui,sans-serif;cursor:pointer;z-index:2}
mark{font-weight:700}
#gvw{display:inline-flex;border:1px solid var(--rule,var(--line,#ccc));border-radius:6px;overflow:hidden}
#gvw a{padding:5px 12px;color:inherit;text-decoration:none;border-left:1px solid var(--rule,var(--line,#ccc))}#gvw a:first-child{border-left:0}
#gvw a[aria-current]{background:#2b3a67;color:#fff;font-weight:600}.btn.gto{display:none!important}#gvw a[aria-current].soff{background:#fff;color:#2b3a67;box-shadow:inset 0 0 0 2px #2b3a67}#gvw a{text-align:center}#gvw a:hover:not([aria-current]){background:#eef0f6}
@media (max-width:760px){#gbar .gt{display:none}#gvw{margin-right:auto}#gvw a{padding:7px 12px;font-size:15px}}
#glinks{display:contents}#gmenu{display:none}
@media (max-width:760px){
#gbar{flex-wrap:nowrap;gap:6px;padding:6px 10px}
#gbar .gt{overflow:hidden;white-space:nowrap;text-overflow:ellipsis;min-width:0;font-size:15px}
#gmenu{display:inline-block;font-size:20px!important;line-height:1!important;padding:6px 12px!important}
#glinks{display:none}
body.gm-open #glinks{display:flex;flex-direction:column;position:fixed;top:50px;left:8px;right:8px;background:var(--bg,#fff);border:1px solid var(--rule,#ccc);border-radius:10px;padding:8px;gap:6px;z-index:90;box-shadow:0 8px 28px rgba(0,0,0,.18)}
body.gm-open #glinks a.gl,body.gm-open #glinks button{padding:12px 14px!important;font-size:17px;text-align:left}
body.rd header{display:none}
html,body{overflow-x:clip;max-width:100vw}body.rd .wrap{display:block}body.rd article,#rdbar,.zoom,#tree,.spkey{max-width:100%;min-width:0}body.rd aside{width:auto}
body.rd .wrap{padding:0 12px 70px}
#rdbar{padding:4px 0}
#rdbar #trail{min-width:0;flex:1 1 0;white-space:nowrap;overflow-x:auto;scrollbar-width:none;font-size:14px}#rdbar #trail::-webkit-scrollbar{display:none}
#rdbar .arrow{position:fixed;bottom:0;z-index:61;width:50%!important;max-width:none!important;height:54px;border-radius:0!important;background:var(--bg,#fff)!important;border:0!important;border-top:1px solid var(--line,#ddd)!important;font-size:15px!important;padding:0 14px!important;text-align:left}
#rdbar #prev{left:0;border-right:1px solid var(--line,#ddd)!important}#rdbar #next{right:0;text-align:right}
#rdbar .arrow[disabled]{color:#b9bdc6}
.spkey{flex-wrap:nowrap!important;overflow-x:auto;white-space:nowrap;scrollbar-width:none}
body.rd dl{grid-template-columns:1fr!important;gap:2px 0!important}body.rd dd{margin-bottom:10px!important}
body.rd .kid{grid-template-columns:1fr!important;gap:4px!important}
body.rd h2{font-size:26px}body.rd h2 .ul{display:block;margin:4px 0 0}
body.rd .syn{font-size:18px}
#gbar{display:grid!important;grid-template-columns:44px minmax(0,1fr) 44px;gap:8px!important;align-items:stretch!important;padding:6px 10px!important}
body.rd #gbar:has(#gver:not([hidden])){grid-template-columns:44px minmax(0,1fr) auto 44px}
#gbar .gt{display:none!important}
#gbar #gbk,#gbar #gmenu{box-sizing:border-box;width:44px!important;height:40px!important;min-width:0!important;margin:0!important;padding:0!important;display:flex!important;align-items:center;justify-content:center;border:1px solid var(--rule,var(--line,#ccc))!important;border-radius:8px!important;background:var(--bg,#fff)!important;color:#2b3a67!important;font:600 22px/1 "Source Sans 3",system-ui,sans-serif!important;white-space:nowrap;overflow:hidden}
#gbar #gbk .gbt{display:none}
body.rd #main.lkm{padding-left:0!important;padding-right:0!important}
body.rd .zoom{position:static!important;border-bottom:0!important;padding:0!important}body.rd #rdbar{position:sticky;top:53px;z-index:5;background:var(--bg,#fff)}body.rd .zrow{display:contents!important}body.rd #up{display:none!important}body.rd #tree:empty{display:none}body.rd #tree{margin-top:6px}
#gbar #gvw{display:flex!important;margin:0!important;height:40px;box-sizing:border-box;border-radius:8px;min-width:0}
#gbar #gvw a{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 4px!important;font-size:16px!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
}
body.rd{--s12:#5b2a9e}
body.rd .zoom{position:static}
#rdbar{position:sticky;z-index:40;display:flex;align-items:center;gap:10px;background:var(--bg,#fff);padding:6px 0;border-bottom:1px solid var(--line,#dcdde0)}
#rdbar #trail{flex:1;margin:0}
.zrow .zx{font:600 14px "Source Sans 3",sans-serif}
@media(max-width:900px){body.mx .wrap,body.mx.rail-dock .wrap{grid-template-columns:1fr}}
`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const ls=(k,v)=>{try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(_){}};
const ss=(k,v)=>{try{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v)}catch(_){}};
function init(){
 const page=document.querySelector('aside.rail')?'mx':document.getElementById('zoomrows')?'rd':'';
 const bar=document.createElement('div');bar.id='gbar';
 bar.innerHTML=`<a class="gt" href="read.html">The Holy Bible matrix</a><button type="button" id="gbk" aria-label="Back to the previous view">←<span class="gbt"> Back</span></button><span id="gvw" role="group" aria-label="View this unit as"><a id="grd" href="read.html">Read</a><a id="ggr" href="graph.html">Graph</a><a id="gmx" href="index.html">Matrix</a></span>${page==='rd'?'<button type="button" id="gver" aria-haspopup="true" aria-expanded="false" hidden></button>':''}<button type="button" id="gmenu" aria-label="Menu" aria-expanded="false">☰</button><span id="glinks"><a class="gl" id="gov" href="index.html#overview">Overview</a><a class="gl" id="gcf" href="formulas.html">Quotations and fulfilments</a><button type="button" id="gsb" aria-label="Search">Search</button></span>`;
 document.body.insertBefore(bar,document.body.firstChild);
 {const mb=document.getElementById('gmenu');mb.onclick=ev=>{ev.stopPropagation();const o=document.body.classList.toggle('gm-open');mb.setAttribute('aria-expanded',o)};document.addEventListener('click',ev=>{if(!ev.target.closest('#gmenu'))document.body.classList.remove('gm-open')})}
 document.getElementById('gbk').onclick=()=>{if(window.lkBack)window.lkBack();else history.back()};

 // Read by unit keeps the reader's place: the passage open in the matrix record, else the last unit read.
 const rd=document.getElementById('grd');
 const setRd=()=>{const h=window.lkPlace();rd.href='read.html'+(h&&h!=='all'?'#'+h:'#all')};
 rd.addEventListener('pointerdown',setRd);rd.addEventListener('focus',setRd);rd.addEventListener('click',setRd);
 if(document.getElementById('zoomrows')){const st=()=>rd.classList.toggle('soff',!(window.lkSum&&window.lkSum()));st();rd.title='Show or hide summaries';rd.addEventListener('click',e=>{e.preventDefault();e.stopImmediatePropagation();window.dispatchEvent(new Event('lkSumToggle'));setTimeout(st,0)},true)}

 // ONE function decides where the graph opens, on every page: the unit the reader is in, exactly.
 // Reading page: the unit shown (passage, section, chapter, book, collection, testament). Matrix page: the passage
 // record open, else the single book filtered. Book and chapter page: that book or chapter. Pages with no unit of
 // their own (word lists, quotations, idioms): the last unit read. Only All of Scripture opens the whole graph.
 window.lkPlace=()=>{const h=decodeURIComponent(location.hash.slice(1));const pg=location.pathname.split('/').pop()||'index.html';let m;
  if(pg==='read.html')return h||'all';
  if(pg==='index.html'){if(m=h.match(/^e-(.+)$/)){const id=m[1].replace(/-/g,'.'),lu=ss('lkUnit')||'';let k;if((k=lu.match(/^H:(.+)$/))&&id.startsWith(k[1]+'.'))return lu;if((k=lu.match(/^[BS]:([^.]+)/))&&id.startsWith(k[1]+'.'))return lu;return 'P:'+id}if(typeof gTarget==='function'){const t=gTarget();if(t.startsWith('e-'))return 'P:'+t.slice(2).replace(/-/g,'.');if(t.startsWith('b-'))return 'B:'+t.slice(2)}if((m=h.match(/^g:([^,]+)$/)))return 'B:'+m[1];if(h==='overview')return 'all'}
  if(pg==='graph.html'){const last=ss('rdLast')||ls('rdLast')||'';if(m=h.match(/^e-(.+)$/))return 'P:'+m[1].replace(/-/g,'.');if(m=h.match(/^b-(.+)$/))return 'B:'+m[1];if(m=h.match(/^c-(.+)-(\d+)$/))return 'H:'+m[1]+'.'+m[2];if(m=h.match(/^p-(.+?)-/))return 'B:'+m[1];if(/^r-/.test(h)&&/^S:/.test(last))return last;if(/^g-/.test(h)&&/^[CT]:/.test(last))return last;return 'all'}
  return ss('rdLast')||ls('rdLast')||'all'};
 window.lkGraphHref=place=>{place=place||window.lkPlace();if(place==='all')return 'graph.html';
  if(typeof GHREF==='function'&&typeof fromHash==='function'){try{const u=fromHash(place);if(u.t==='cmp')return 'graph.html#e-'+u.a.replace(/\./g,'-');return GHREF(u)}catch(_){}}
  let m;if(m=place.match(/^P:(.+)$/))return 'graph.html#e-'+m[1].replace(/\./g,'-');if(m=place.match(/^H:(.+)\.(\d+)$/))return 'graph.html#c-'+m[1]+'-'+m[2];if(m=place.match(/^B:(.+)$/))return 'graph.html#b-'+m[1];
  if(m=place.match(/^X:([^|]+)/))return 'graph.html#e-'+m[1].replace(/\./g,'-');
  return 'graph.html'};
 {const sv=()=>{const pl=window.lkPlace();if(pl&&pl!=='all'){ss('rdLast',pl);ls('rdLast',pl)}};addEventListener('hashchange',sv);setTimeout(sv,0)}
 // Matrix view of the same unit: a passage opens its record; a chapter or section opens the record of its first
 // passage; a book or collection opens the matrix filtered to its books.
 window.lkMatrixHref=async place=>{place=place||window.lkPlace();let m;
  if(m=place.match(/^P:(.+)$/))return 'index.html#e-'+m[1].replace(/\./g,'-');
  if(m=place.match(/^X:([^|]+)/))return 'index.html#e-'+m[1].replace(/\./g,'-');
  if(typeof fromHash==='function'&&typeof BK!=='undefined'){try{const u=fromHash(place);if((u.t==='ch'||u.t==='sec')&&BK[u.b]&&BK[u.b].T){const o=BK[u.b],[a,z]=span(u,o),p=o.es.find(x=>x._e>=a&&x._s<=z);if(p)return 'index.html#e-'+p.id.replace(/\./g,'-')}
   if(u.t==='corp')return 'index.html#g:'+GB(u.k).join(',');if(u.t==='test')return 'index.html#g:'+TESTS.find(t=>t[0]===u.k)[2].flatMap(GB).join(',')}catch(_){}}
  if(m=place.match(/^H:(.+)\.(\d+)$/)){const b=m[1],c=+m[2];
   if(typeof NODE!=='undefined'&&typeof G!=='undefined'&&G&&G.nodes){const n=G.nodes.find(n=>n[1]===b&&n[2]===c);if(n)return 'index.html#e-'+n[0].replace(/\./g,'-')}
   let M=typeof MAP!=='undefined'&&MAP?MAP:null;if(!M){try{M=await fetch('data/navmap.json').then(r=>r.json())}catch(_){}}const L=M&&M[b]&&M[b][String(c)];if(L&&L.length)return 'index.html#e-'+L[0][1].replace(/\./g,'-');return 'index.html#g:'+b}
  if(m=place.match(/^B:(.+)$/))return 'index.html#g:'+m[1];
  if(m=place.match(/^S:([^.]+)\./))return 'index.html#g:'+m[1];
  return 'index.html'};
 {const mx=document.getElementById('gmx');const go=async ev=>{ev.preventDefault();const pl=window.lkPlace();ss('lkUnit',pl);location.href=await window.lkMatrixHref(pl)};mx.addEventListener('click',go);
  const pg=location.pathname.split('/').pop()||'index.html';const on=pg==='read.html'?'grd':pg==='graph.html'?'ggr':pg==='index.html'&&location.hash!=='#overview'?'gmx':'';if(on)document.getElementById(on).setAttribute('aria-current','page');}
 {const gg=document.getElementById('ggr');const setG=()=>{gg.href=window.lkGraphHref()};gg.addEventListener('pointerdown',setG);gg.addEventListener('focus',setG);gg.addEventListener('click',setG,true)}
 const sb=document.getElementById('gsb'),ovl=document.getElementById('gov');
 if(page==='mx'){
  document.body.classList.add('mx');
  const q=document.getElementById('q'),ft=document.getElementById('ft'),rail=document.querySelector('aside.rail');
  const band=document.querySelector('header.band .top');if(band){const g=document.createElement('a');g.id='gwhole';g.className='btn';g.href='graph.html';g.textContent='Network graph of the whole canon';band.appendChild(g)}
  const mode=()=>{const o=location.hash==='#overview';document.body.classList.toggle('ovpage',o);o?ovl.setAttribute('aria-current','page'):ovl.removeAttribute('aria-current')};
  mode();addEventListener('hashchange',mode);
  const dock=()=>document.body.classList.toggle('rail-dock',!!(q.value.trim()||ft.value.trim()));
  setInterval(dock,400);q.addEventListener('input',dock);
  sb.onclick=ev=>{ev.stopPropagation();if(document.body.classList.contains('ovpage')){history.pushState(null,'','#q:');mode()}document.body.classList.add('rail-open');q.focus()};
  q.addEventListener('focus',()=>document.body.classList.add('rail-open'));
  document.addEventListener('click',ev=>{if(!rail.contains(ev.target))document.body.classList.remove('rail-open')});
  document.addEventListener('keydown',ev=>{if(ev.key==='Escape')document.body.classList.remove('rail-open')});
 }else{
  const p=document.createElement('div');p.id='gsp';
  p.innerHTML=`<label for="gsq" style="display:block;font-weight:600;margin-bottom:6px">Search passages, glosses, original text</label><input id="gsq" type="search" placeholder="Type, then press Enter"><p style="margin-top:8px;opacity:.75">The results open in the matrix, with every filter available.</p>`;
  document.body.appendChild(p);const i=p.querySelector('input');
  sb.onclick=ev=>{ev.stopPropagation();p.classList.add('open');i.focus()};
  i.addEventListener('keydown',ev=>{if(ev.key==='Enter'&&i.value.trim())location.href='index.html#q:'+encodeURIComponent(i.value.trim());if(ev.key==='Escape')p.classList.remove('open')});
  document.addEventListener('click',ev=>{if(!p.contains(ev.target)&&!i.value.trim())p.classList.remove('open')});
 }
 if(page==='rd'){
  document.body.classList.add('rd');rd.setAttribute('aria-current','page');
  const save=()=>{const h=location.hash.slice(1);if(h){ss('rdLast',h);ls('rdLast',h)}};save();addEventListener('hashchange',save);
  // Unit bar: graph scoped to the unit. Each original-language window carries its own +/- toggle.
  const zr=document.querySelector('.zrow'),sp=zr&&zr.querySelector('span'),gl=document.getElementById('gl');
  const tr=document.getElementById('trail'),pv=document.getElementById('prev'),nx=document.getElementById('next'),zm=document.querySelector('.zoom');
  if(tr&&pv&&nx&&zm){const rb=document.createElement('div');rb.id='rdbar';zm.parentNode.insertBefore(rb,zm);rb.append(pv,tr,nx);const top=()=>rb.style.top=bar.offsetHeight+'px';top();addEventListener('resize',top)}
  if(zr&&sp&&gl){gl.classList.add('zx');gl.textContent='Graph of this unit';gl.className='';
   const mx=document.createElement('a');mx.textContent='Matrix of this unit';mx.href='index.html#g:';window.__ulk=[mx,gl];
   const setM=()=>{try{const u=cur;let h='g:';if(u.t==='pas')h='e-'+u.id.replace(/\./g,'-');else if(u.t==='ch'||u.t==='sec'){const o=BK[u.b],[a,z]=span(u,o),p=o.es.find(x=>x._e>=a&&x._s<=z);h=p?'e-'+p.id.replace(/\./g,'-'):'g:'+u.b}else if(u.t==='book')h='g:'+u.b;else if(u.t==='corp')h='g:'+GB(u.k).join(',');else if(u.t==='test')h='g:'+TESTS.find(t=>t[0]===u.k)[2].flatMap(GB).join(',');mx.href='index.html#'+h}catch(_){mx.href='index.html#g:'}};
   mx.addEventListener('pointerdown',setM);mx.addEventListener('focus',setM);mx.addEventListener('click',setM)}
  const lab=()=>document.body.classList.contains('noxw')?['+','Show the Greek or Hebrew text']:['\u2212','Hide the Greek or Hebrew text'];
  const sync=()=>{const[t,a]=lab();for(const b of document.querySelectorAll('.xwt'))if(b.textContent!==t){b.textContent=t;b.title=a;b.setAttribute('aria-label',a)}};
  const add=()=>{const U=window.__ulk,h2=document.querySelector('#main>h2');if(false){const sp=document.createElement('span');sp.className='ul';sp.append(U[0],' · ',U[1]);h2.append(sp)}for(const x of document.querySelectorAll('.xw'))if(!x.querySelector(':scope>.xwt')){const b=document.createElement('button');b.type='button';b.className='xwt';x.insertBefore(b,x.firstChild)}sync()};
  document.body.classList.toggle('noxw',ls('rdOriginal')==='0');
  document.addEventListener('click',ev=>{if(!ev.target.closest('.xwt'))return;const on=document.body.classList.toggle('noxw');ls('rdOriginal',on?'0':'1');sync()});
  new MutationObserver(add).observe(document.getElementById('main')||document.body,{childList:true,subtree:true});add();
 }
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
/* One Back for the whole site. Every view the reader sees is an entry in one stack kept in sessionStorage:
   the page and its #place (any page: reading, graph, matrix, word lists), the reading position, and, on the
   reading page, the graph layer if it is open (its own #place). Every Back button pops this stack. */
(function(){
if(window.name==='lkembed')return;
const K='lkNav',SS=window.sessionStorage;
const here=()=>(location.pathname.split('/').pop()||'read.html')+location.hash;
const load=()=>{try{return JSON.parse(SS.getItem(K)||'[]')}catch(_){return[]}};
const save=a=>{try{SS.setItem(K,JSON.stringify(a.slice(-300)))}catch(_){}};
const same=(e,u,g)=>e&&e.u===u&&(e.g||'')===(g||'');
let restoring=null,pending=null;
function push(g,gt){const u=here();const a=load();const top=a[a.length-1];if(same(top,u,g))return;if(top&&top.u===u&&!g&&!top.g)return;
 a.push({u,y:Math.round(scrollY),g:g||'',gt:gt||''});save(a)}
window.lkNavPush=push;
function record(){const u=here();let a=load();let back=null;try{back=SS.getItem('lkBackTo');SS.removeItem('lkBackTo')}catch(_){}
 if(back!=null){const e=a[a.length-1];if(e&&e.u===u){tag(e,a);restoring=e.y;if(e.g)pending=e}return}
 const top=a[a.length-1];
 // browser back or forward to an entry this stack already holds: cut the stack back to it
 const hk=history.state&&history.state.lkK;if(hk){const i=a.findIndex(e=>e.k===hk);if(i>=0){if(i<a.length-1){a=a.slice(0,i+1);restoring=a[i].y;save(a)}return}}
 if(top&&top.u===u&&!top.g){tag(top,a);return}
 const e={u,y:0,g:'',gt:'',k:Math.random().toString(36).slice(2,10)};a.push(e);save(a);tag(e,a)}
function tag(e,a){if(!e.k){e.k=Math.random().toString(36).slice(2,10);save(a)}try{history.replaceState(Object.assign({},history.state||{},{lkK:e.k}),'')}catch(_){}}
function restore(){if(restoring==null)return;const y=restoring;restoring=null;let user=false;const stop=()=>{user=true};for(const t of['wheel','touchstart','keydown','mousedown'])addEventListener(t,stop,{once:true,passive:true});
 for(const d of[150,400,800,1400,2200])setTimeout(()=>{if(!user&&Math.abs(scrollY-y)>2)scrollTo(0,y)},d)}
function layer(){return window.lkLayer||null}
function showPending(){if(!pending)return;const e=pending;let n=0;const t=()=>{const L=layer();if(L){pending=null;L.show(e.g,e.gt)}else if(n++<40)setTimeout(t,100)};t()}
let ST=0;addEventListener('scroll',()=>{clearTimeout(ST);ST=setTimeout(()=>{const a=load(),e=a[a.length-1];if(e&&e.u===here()&&!(layer()&&layer().isOpen())){e.y=Math.round(scrollY);save(a)}},200)},{passive:true});
addEventListener('click',()=>{const a=load(),e=a[a.length-1];if(e&&e.u===here()&&!e.g){e.y=Math.round(scrollY);save(a)}},true);
addEventListener('hashchange',()=>{record();restore();showPending()});
window.lkBack=function(){const a=load();if(a.length<2){const L=layer();if(L&&L.isOpen()){L.hide();return}history.back();return}
 a.pop();const t=a[a.length-1];save(a);
 const cur=location.pathname.split('/').pop()||'read.html',tp=t.u.split('#')[0]||'read.html',L=layer();
 if(t.u===here()){if(t.g){L&&L.show(t.g,t.gt)}else{if(L&&L.isOpen())L.hide();restoring=t.y;restore()}return}
 if(L&&L.isOpen())L.hide();
 try{SS.setItem('lkBackTo','1')}catch(_){}
 if(tp===cur)location.hash=t.u.slice(tp.length)||'#';else location.href=t.u};
record();restore();showPending();
})();
/* Reader reports: the right-click menu on computers (report.js) and the address the reports go to (report-config.js). */
for(const f of['report-config.js','report.js']){const s=document.createElement('script');s.src='assets/js/'+f;s.async=false;document.head.appendChild(s)}
