/* Site toolbar on every page: Read by unit, Overview, Search.
   - Read by unit returns to the place last read, or to the passage open in the matrix record.
   - Overview (index.html#overview) shows the statistics, ribbons and whole-canon charts, with no passage list.
   - Search: on the matrix record page the filter panel slides in; elsewhere a search field slides in
     and opens the results in the matrix page.
   - On the reading page, a scoped graph button and a Greek and Hebrew toggle sit in the unit bar. */
(function(){
const css=`
#gbar{position:sticky;top:0;z-index:60;display:flex;gap:6px;align-items:center;flex-wrap:wrap;justify-content:flex-end;padding:6px max(1.4vw,12px);background:var(--bg,#fff);border-bottom:1px solid var(--rule,var(--line,#ddd));font:14px "Source Sans 3",system-ui,sans-serif}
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
 bar.innerHTML=`<a class="gt" href="read.html">The Holy Bible matrix</a><button type="button" id="gbk" aria-label="Back to the previous view">← Back</button><a class="gl" id="grd" href="read.html">Read by unit</a><a class="gl" id="gnv" href="nav.html">Book and chapter</a><a class="gl" id="gov" href="index.html#overview">Overview</a><a class="gl" id="gcf" href="formulas.html">Quotations and fulfilments</a><button type="button" id="gsb" aria-label="Search">Search</button>`;
 document.body.insertBefore(bar,document.body.firstChild);
 document.getElementById('gbk').onclick=()=>history.back();
 if(/nav\.html/.test(location.pathname))document.getElementById('gnv').setAttribute('aria-current','page');
 // Read by unit keeps the reader's place: the passage open in the matrix record, else the last unit read.
 const rd=document.getElementById('grd');
 const setRd=()=>{let h='';if(page==='mx'&&location.hash.startsWith('#e-'))h='P:'+location.hash.slice(3).replace(/-/g,'.');else h=ss('rdLast')||ls('rdLast')||'';rd.href='read.html'+(h?'#'+h:'')};
 rd.addEventListener('pointerdown',setRd);rd.addEventListener('focus',setRd);rd.addEventListener('click',setRd);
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
  if(zr&&sp&&gl){gl.classList.add('zx');gl.textContent='Graph of this unit';zr.insertBefore(gl,sp);
   const mx=document.createElement('a');mx.className='btn zx';mx.textContent='Matrix of this unit';mx.href='index.html#g:';zr.insertBefore(mx,sp);
   const setM=()=>{try{const u=cur;let h='g:';if(u.t==='pas')h='e-'+u.id.replace(/\./g,'-');else if(u.t==='ch'||u.t==='sec'){const o=BK[u.b],[a,z]=span(u,o),p=o.es.find(x=>x._e>=a&&x._s<=z);h=p?'e-'+p.id.replace(/\./g,'-'):'g:'+u.b}else if(u.t==='book')h='g:'+u.b;else if(u.t==='corp')h='g:'+GB(u.k).join(',');else if(u.t==='test')h='g:'+TESTS.find(t=>t[0]===u.k)[2].flatMap(GB).join(',');mx.href='index.html#'+h}catch(_){mx.href='index.html#g:'}};
   mx.addEventListener('pointerdown',setM);mx.addEventListener('focus',setM);mx.addEventListener('click',setM)}
  const lab=()=>document.body.classList.contains('noxw')?['+','Show the Greek or Hebrew text']:['\u2212','Hide the Greek or Hebrew text'];
  const sync=()=>{const[t,a]=lab();for(const b of document.querySelectorAll('.xwt'))if(b.textContent!==t){b.textContent=t;b.title=a;b.setAttribute('aria-label',a)}};
  const add=()=>{for(const x of document.querySelectorAll('.xw'))if(!x.querySelector(':scope>.xwt')){const b=document.createElement('button');b.type='button';b.className='xwt';x.insertBefore(b,x.firstChild)}sync()};
  document.body.classList.toggle('noxw',ls('rdOriginal')==='0');
  document.addEventListener('click',ev=>{if(!ev.target.closest('.xwt'))return;const on=document.body.classList.toggle('noxw');ls('rdOriginal',on?'0':'1');sync()});
  new MutationObserver(add).observe(document.getElementById('main')||document.body,{childList:true,subtree:true});add();
 }
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
