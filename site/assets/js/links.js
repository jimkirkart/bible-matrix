/* The node graph, inside the reading view (read.html), at every level from the whole of
   Scripture down to a single passage. Each row of the text (a unit's title, each part
   listed under it, each passage of its text) is the centre box of the node graph: on the
   left, labelled nodes for what cites it, with lines running into the row; on the right,
   labelled nodes for what it cites, fed by lines from the row. A passage row shows
   passages; a larger unit shows books with their counts, as the node graph does.
   Hovering a row's nodes shows all of them without moving the text. Selecting a node
   makes it the centre, as in the node graph: the reading view moves to that passage or
   book, with the node you came from marked. "Graph" on the box opens the node graph. */
(function(){
const IN='#0f7f86',OUT='#b8325a';
const CC={torah:'#0b6aa8',fp:'#c0501a',lp:'#1d8160',wr:'#8e4f9e',nt:'#9a7400',dc:'#5b6470'};
const STY=`
#main.lkph .lkpi{box-shadow:inset 3px 0 0 rgba(27,138,138,.55)}#main.lkph .lkpo{box-shadow:inset -3px 0 0 rgba(192,57,43,.5)}
#main.lkph .lkpi.lkpo{box-shadow:inset 3px 0 0 rgba(27,138,138,.55),inset -3px 0 0 rgba(192,57,43,.5)}
#main.lkph [data-lkri]{padding-left:8px;padding-right:8px;touch-action:pan-y}
#lkps{position:fixed;z-index:70;top:53px;bottom:0;width:84vw;display:flex;flex-direction:column;background:#fff;box-shadow:0 0 28px rgba(20,26,50,.22);transition:transform .28s cubic-bezier(.2,.8,.2,1);font-family:'Source Sans 3',sans-serif;padding-bottom:env(safe-area-inset-bottom)}
#lkps.in{left:0;transform:translateX(-105%);border-right:3px solid #1b8a8a}#lkps.out{right:0;transform:translateX(105%);border-left:3px solid #c0392b}#lkps.on{transform:none}
.lkpsh{display:flex;justify-content:space-between;align-items:center;padding:14px 16px 6px;font-size:19px}.lkpst{padding:0 16px 12px;border-bottom:1px solid #e3e6ee;font-size:15px;color:#5d626b}
#lkps.in .lkpsh b{color:#1b8a8a}#lkps.out .lkpsh b{color:#c0392b}.lkpsx{color:#2b3a67;font-weight:600;text-decoration:none;font-size:16px;padding:8px 10px;border:1px solid #c9cfdf;border-radius:18px}
.lkpsl{overflow:auto;flex:1;overscroll-behavior:contain}.lkpsl button{display:flex;align-items:center;gap:12px;width:100%;min-height:58px;border:0;border-bottom:1px solid #eef0f4;background:none;padding:12px 16px;font:18px 'Source Sans 3',sans-serif;color:#16181d;text-align:left}.lkpsl button:active{background:#eef1f8}
.lkpsl i{width:12px;height:12px;border-radius:50%;flex:none}.lkpsl b{color:#5d626b}.lkpsl em{margin-left:auto;font-style:normal;color:#9aa0ad}
#lkps.in .lkpsl em{color:#1b8a8a}#lkps.out .lkpsl em{color:#c0392b}

#main.lkph{padding:0!important}
/* while the margins hold the timeline (assets/js/timeline.js), they hold no links */
#lkg{transition:opacity .25s,visibility .25s}body.tlon #lkg{opacity:0;visibility:hidden}body.tlon .lkbox{display:none}
#main.lkph [data-lkri]{transition:box-shadow .25s}body.tlon #main.lkph [data-lkri]{box-shadow:none}
.lkchip{display:inline-flex;gap:6px;margin-left:6px;padding:1px 7px;border:1px solid #c9cfdf;border-radius:10px;background:#fff;font:600 12px 'Source Sans 3',sans-serif;vertical-align:2px;cursor:pointer}
.lkchip .ci{color:#1b8a8a;font-style:normal}.lkchip .co{color:#c0392b;font-style:normal}
h2 .lkchip{vertical-align:6px}
#lkshb{position:fixed;inset:0;background:rgba(20,26,50,.25);z-index:95;opacity:0;transition:opacity .25s}#lkshb.on{opacity:1}
#lksh{position:fixed;left:0;right:0;bottom:0;max-height:75vh;display:flex;flex-direction:column;background:#fff;border-radius:14px 14px 0 0;z-index:96;transform:translateY(100%);transition:transform .25s ease;box-shadow:0 -8px 30px rgba(0,0,0,.2);font-family:'Source Sans 3',sans-serif}
#lksh.on{transform:none}
.lkshh{display:flex;align-items:center;justify-content:space-between;padding:12px 16px;border-bottom:1px solid #e3e6ee;font-size:17px}
.lkshx{border:0;background:none;font-size:26px;line-height:1;padding:4px 8px;cursor:pointer;color:#555}
.lkshb{overflow:auto;padding:6px 10px}
.lksht{font:600 13px 'Source Sans 3',sans-serif;text-transform:uppercase;letter-spacing:.04em;margin:10px 6px 4px}.lksht.ci{color:#1b8a8a}.lksht.co{color:#c0392b}
.lkshn{display:flex;align-items:center;gap:10px;width:100%;text-align:left;border:0;border-bottom:1px solid #f0f1f5;background:none;padding:12px 8px;font:16px 'Source Sans 3',sans-serif;color:#16181d;cursor:pointer}
.lkshn i{width:10px;height:10px;border-radius:50%;flex:none}.lkshn b{margin-left:auto;color:#5d626b;font-weight:600}
.lkshg{display:block;text-align:center;padding:14px;border-top:1px solid #e3e6ee;font:600 16px 'Source Sans 3',sans-serif;color:#2b3a67;text-decoration:none}
@media (max-width:760px){#lkov{left:0!important;right:0!important;top:53px!important;width:100%!important;height:calc(100% - 53px)!important;border-radius:0!important}}

body.rd header #gl{display:none!important}
#main.lkm{position:relative;padding:0 var(--lkg,48px)}
#lkg{position:absolute;left:0;top:0;width:100%;pointer-events:none;z-index:2;overflow:visible}
#lkg .lkn{pointer-events:all;cursor:pointer}
#lkg .lkn text{font:13px 'Source Sans 3',sans-serif;fill:var(--ink)}
#lkg .lkn .n{fill:var(--mute)}
#lkg .lkn .hit{fill:transparent}
#lkg .lkn:hover .hit,#lkg .lkn:focus .hit{fill:#e9ecf5}
#lkg .lkn.hl text{font-weight:700}
#lkg .lkn.hl .hit{fill:#fff3c4}
#lkg .lkn.more text{fill:#6a7290;font-weight:600}
#lkg path.l{fill:none;stroke-width:1.3}
#lkg .lkfuse{fill:none;stroke:#c3c9dc;stroke-width:1.2;stroke-linejoin:round}
.lkbox.fused{border-color:transparent}
.lkbox.hov{border-color:#c3c9dc}
#lkg .lkframe{fill:var(--bg,#fff);stroke:none;filter:drop-shadow(0 2px 6px rgba(30,40,80,.12))}
#lkg .lkbar{fill:#9aa3bf}
#lkg .oth{opacity:.3;animation:lkdim .25s ease-out}@keyframes lkdim{from{opacity:1}to{opacity:.3}}
#lkg .lkexp{pointer-events:all;cursor:pointer}#lkg .lkexp text{font:600 12.5px 'Source Sans 3',sans-serif;fill:var(--acc,#2b3a67)}#lkg .lkexp:hover text{text-decoration:underline}
#lkg{overflow:visible}
#lkg .shift{animation:lkshift .25s ease-out both}
@keyframes lkshift{from{transform:translateY(var(--sh))}to{transform:none}}
#lkg .lkframe.xtra{animation:lkfade .2s ease-out both}
.lkbox.still{animation:none}
#lkg path.l.rest{stroke-width:2;stroke-opacity:.35;stroke-linecap:round}
#lkg path.l.gr.xtra{stroke-dasharray:1;animation:lkgrow .3s ease-out var(--d,0ms) both}
#lkg path.l.gl.xtra{stroke-dasharray:1;animation:lkgrowl .3s ease-out var(--d,0ms) both}
#lkg .lkn.xtra,#lkg .ah.xtra,#lkg .colh.xtra{animation:lkfade .24s ease-out calc(var(--d,0ms) + 120ms) both}
.lkbox{animation:lkfade .2s ease-out both}
#lkg .leave,.lkbox.leave{animation:lkout .16s ease-in both!important}
@keyframes lkout{from{opacity:1}to{opacity:0}}
#lkg .rowg.grow path.gr{stroke-dasharray:1;animation:lkgrow .28s ease-out both}
#lkg .rowg.grow path.gl{stroke-dasharray:1;animation:lkgrowl .28s ease-out both}
#lkg .rowg.grow .lkn,#lkg .rowg.grow .ah,#lkg .rowg.grow .colh{animation:lkfade .22s ease-out .14s both}
@keyframes lkgrow{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes lkgrowl{from{stroke-dashoffset:-1}to{stroke-dashoffset:0}}
@keyframes lkfade{from{opacity:0}to{opacity:1}}
@media (prefers-reduced-motion:reduce){#lkg .rowg.grow *,#lkg .xtra,#lkg .leave,.lkbox{animation:none!important}}
#lkg .in path.l{stroke:${IN}}#lkg .out path.l{stroke:${OUT}}
#lkg .rowg{opacity:.75}#lkg .rowg.exp{opacity:1}#lkg .rowg.dim{opacity:.1}#lkg .rowg.dim .lkn{pointer-events:none}
#lkg .colh{font:600 12px 'Source Sans 3',sans-serif;fill:var(--mute)}
.lkbox{position:absolute;border:2px solid #2b3a67;border-radius:8px;pointer-events:none;z-index:3}
.lkbox a{pointer-events:all;position:absolute;right:8px;top:-12px;background:#fff;border:1px solid #2b3a67;border-radius:11px;font:600 12px 'Source Sans 3',sans-serif;padding:1px 9px;color:#2b3a67;text-decoration:none}
.lkbox a:hover{background:#e4e8f4}
.lkbox .lkx{pointer-events:all;position:absolute;right:8px;top:-13px;width:24px;height:24px;border-radius:12px;border:1px solid #2b3a67;background:#fff;color:#2b3a67;font:600 15px sans-serif;cursor:pointer;line-height:1}
.lkbox a{right:40px!important}
#lkg .lkn.rest text{font:600 12px 'Source Sans 3',sans-serif}
`;
let LG=null,LGp=null,CACHE={};
let ANC={};
function lg(){if(LG)return Promise.resolve(LG);if(LGp)return LGp;LGp=Promise.all([J('data/graph.json'),J('data/anchors.json').catch(()=>({}))]).then(([G,A])=>{ANC=A||{};const N={},O={},I={};for(const n of G.nodes)N[n[0]]=n;const E=G.edges.filter(e=>N[e[0]]&&N[e[1]]);for(const[a,b,t]of E){(O[a]=O[a]||[]).push([b,t]);(I[b]=I[b]||[]).push([a,t])}return LG={N,E,OUT:O,IN:I}});return LGp}
let ORD=null;const ORDER=()=>ORD||(ORD=TESTS.flatMap(t=>t[2].flatMap(GB)));
const BKOF=id=>LG.N[id][1];
let DEGp=null;window.lkDeg=()=>DEGp||(DEGp=lg().then(L=>{const deg={},book={};for(const[a,b]of L.E){deg[a]=(deg[a]||0)+1;deg[b]=(deg[b]||0)+1;const x=L.N[a][1],y=L.N[b][1];book[x]=(book[x]||0)+1;if(y!==x)book[y]=(book[y]||0)+1}return{deg,book}}));
const ref=id=>{const n=LG.N[id];return n?bname(n[1])+' '+n[4]:id};
const ty=t=>String(t||'').replace(/_/g,' ');
const FLIP={in:'out',out:'in',within:'out'};
const LAB={in:'Cited by',out:'Cites',within:'Links within'};
function nm(u){try{return title(u,u.b?BK[u.b]:null)}catch(_){return u.id||u.b||''}}
async function unitOf(h){const u=fromHash(h);if(u.b)await loadBook(u.b);return u}
function member(u){
 if(u.t==='pas')return id=>id===u.id;
 if(u.t==='ch'||u.t==='sec'){const o=BK[u.b];const[a,z]=span(u,o);const S=new Set(o.es.filter(p=>p._s>=a&&p._s<=z).map(p=>p.id));return id=>S.has(id)}
 let bs=null;if(u.t==='book')bs=[u.b];else if(u.t==='corp')bs=GB(u.k);else if(u.t==='test')bs=TESTS.find(t=>t[0]===u.k)[2].flatMap(GB);
 if(!bs)return()=>true;const B=new Set(bs);return id=>B.has(BKOF(id))}
// items: in/out are [here, there, type]; within are [citing, cited, type]
function collect(u){if(CACHE[u.h])return CACHE[u.h];const m=member(u),R={in:[],out:[],within:[]};
 if(u.t==='pas'){for(const[b,t]of LG.OUT[u.id]||[])R.out.push([u.id,b,t]);for(const[a,t]of LG.IN[u.id]||[])R.in.push([u.id,a,t])}
 if(u.vk){const at=(k,)=>k&&u.keys.has(k)?k:u.first;R.out=R.out.filter(it=>at((ANC[u.id+'>'+it[1]]||[])[0])===u.vk);R.in=R.in.filter(it=>at((ANC[it[1]+'>'+u.id]||[])[1])===u.vk)}
 else for(const[a,b,t]of LG.E){const ai=m(a),bi=m(b);if(ai&&bi)R.within.push([a,b,t]);else if(ai)R.out.push([a,b,t]);else if(bi)R.in.push([b,a,t])}
 return CACHE[u.h]=R}
const there=(it,D)=>D==='within'?it[0]:it[1],here=(it,D)=>D==='within'?it[1]:it[0];
function narrow(items,D,cpU){if(!cpU)return items;const m=member(cpU);return items.filter(it=>m(there(it,D)))}
const pas=id=>({t:'pas',b:id.split('.')[0],id,h:'P:'+id});
let NI=null;const nidx=id=>{if(!NI){NI={};let i=0;for(const k in LG.N)NI[k]=i++}return NI[id]??1e9};
const SV='http://www.w3.org/2000/svg';
// rows of the current view
let ROWS=[],EXP=-1,SEL=-1,FROM=null,G=48;
function nodesOf(u,D){const items=collect(u)[D];
 if(u.t==='pas'){const seen=new Set(),L=[];for(const it of items){const id=there(it,D);if(seen.has(id))continue;seen.add(id);L.push(id)}L.sort((a,b)=>nidx(a)-nidx(b));
  return L.map(id=>({key:id,label:ref(id),go:'P:'+id,fill:CC[LG.N[id][3]]||'#777'}))}
 const by={};for(const it of items){const b=BKOF(there(it,D));by[b]=(by[b]||0)+1}
 return ORDER().filter(b=>by[b]).map(b=>({key:b,label:bname(b),count:by[b],go:'B:'+b,fill:CC[(typeof CORP!=='undefined'&&CORP[b])]||'#777',book:true}))}
function graphHref(u){if(window.lkGraphHref&&u&&u.h&&!u.vk)return window.lkGraphHref(u.h);if(typeof GHREF==='function')return GHREF(u);if(u.t==='pas')return 'graph.html#e-'+u.id.replace(/\./g,'-');if(u.t==='ch')return 'graph.html#c-'+u.b+'-'+u.c;if(u.b)return 'graph.html#b-'+u.b;return typeof GLINK==='function'?GLINK(u):'graph.html'}
async function deco(){const main=document.getElementById('main');if(!main||typeof cur==='undefined'||!cur)return;
 const old=document.getElementById('lkg');if(old)old.remove();for(const b of main.querySelectorAll('.lkbox'))b.remove();ROWS=[];EXP=-1;SEL=-1;PIN=-1;XS=null;BOX=-1;
 if(cur.t==='cmp'){main.classList.remove('lkm');return}
 await lg();const u=cur;if(u.b)await loadBook(u.b);if(cur!==u)return;main.classList.add('lkm');
 const add=(ru,els)=>{const r={u:ru,els,in:nodesOf(ru,'in'),out:nodesOf(ru,'out')};if(r.in.length||r.out.length)ROWS.push(r)};
 const h2=main.querySelector(':scope>h2');
 if(h2&&u.t!=='pas'&&u.t!=='all'){const els=[h2];const sy=main.querySelector(':scope>.syn');if(sy)els.push(sy);add(u,els)}
 for(const k of main.querySelectorAll('.kid[data-h]')){let ku;try{ku=fromHash(k.dataset.h)}catch(_){continue}if(!ku||ku.t==='pas')continue;if(ku.b)await loadBook(ku.b);add(ku,[k])}
 const ls=[...main.querySelectorAll('.ft .vl[data-mx]')];const GR=[];for(const l of ls){const id=l.dataset.mx;if(!id||!LG.N[id])continue;const g=GR[GR.length-1];if(g&&g.id===id)g.els.push(l);else GR.push({id,els:[l]})}
 for(const g of GR){const ks=[...new Set(g.els.map(l=>l.dataset.k))];if(ks.length<2){add(pas(g.id),g.els);continue}
  // a passage of several verses: each link attaches at the verse it links from or to
  const first=ks[0],keys=new Set(ks);for(const k of ks)add(Object.assign(pas(g.id),{vk:k,first,keys,h:'P:'+g.id+'@'+k}),g.els.filter(l=>l.dataset.k===k))}
 if(cur!==u)return;
 const st=history.state&&history.state.lkn;SEL=-1;FROM=st?st.from||null:null;
 draw();if(SEL>=0){const s0=SEL;clearTimeout(window.__lkSelT);window.__lkSelT=setTimeout(()=>{if(SEL!==s0||cur!==u)return;SEL=-1;FROM=null;if(EXP<0&&PIN<0)draw()},2500);const r=ROWS[SEL];const y=r.els[0].getBoundingClientRect().top;if(y<0||y>innerHeight*.7)r.els[0].scrollIntoView({block:'center'})}}
function rpoly(P,R){const Q=[];for(const p of P){const l=Q[Q.length-1];if(!l||Math.abs(l[0]-p[0])+Math.abs(l[1]-p[1])>.5)Q.push(p)}
 const C=[];for(let i=0;i<Q.length;i++){const a=Q[(i-1+Q.length)%Q.length],b=Q[i],c=Q[(i+1)%Q.length];if((a[0]===b[0]&&b[0]===c[0])||(a[1]===b[1]&&b[1]===c[1]))continue;C.push(b)}
 const n=C.length;let d='';for(let i=0;i<n;i++){const a=C[(i-1+n)%n],b=C[i],c=C[(i+1)%n];const l1=Math.hypot(b[0]-a[0],b[1]-a[1]),l2=Math.hypot(c[0]-b[0],c[1]-b[1]),r=Math.min(R,l1/2,l2/2);
  const p1=[b[0]+(a[0]-b[0])*r/l1,b[1]+(a[1]-b[1])*r/l1],p2=[b[0]+(c[0]-b[0])*r/l2,b[1]+(c[1]-b[1])*r/l2];d+=(i?'L':'M')+p1[0].toFixed(1)+','+p1[1].toFixed(1)+'Q'+b[0]+','+b[1]+' '+p2[0].toFixed(1)+','+p2[1].toFixed(1)}return d+'Z'}
let LKC=null;function lkMeasure(t){if(!LKC){LKC=document.createElement('canvas').getContext('2d');LKC.font="13px 'Source Sans 3',sans-serif"}return LKC.measureText(t).width+10}
function geom(r){const t=r.els[0].offsetTop,l=r.els[r.els.length-1],h=l.offsetTop+l.offsetHeight-t;return{t,h,ay:t+Math.min(h/2,r.els[0].tagName==='H2'?24:14)}}

// Phone: no gutters. Each linked row carries a small chip at its end (left count = cited by, right = cites);
// a tap opens a bottom sheet with both lists, each entry going to that place, and the graph of the row.
const PHONE=()=>Math.min(innerWidth,screen.width||innerWidth)<760;
function phoneDraw(main){const sv=document.getElementById('lkg');if(sv)sv.remove();main.style.setProperty('--lkg','0px');main.classList.add('lkph');
 for(const e of main.querySelectorAll('.lkpi,.lkpo'))e.classList.remove('lkpi','lkpo');for(const e of main.querySelectorAll('[data-lkri]'))delete e.dataset.lkri;
 ROWS.forEach((r,i)=>{for(const e of r.els){e.dataset.lkri=i;if(r.in.length)e.classList.add('lkpi');if(r.out.length)e.classList.add('lkpo')}})}
// Swipe a linked row: right = Cited by comes in from the left, left = Cites comes in from the right. The row's text moves
// with the finger and stays pushed aside while the list is open; swipe back or tap the text to close.
let SW=null,PS=null;
function rowAt(t){const e=t.closest&&t.closest('#main [data-lkri]');return e?ROWS[+e.dataset.lkri]:null}
function shove(r,x,anim){for(const e of r.els){e.style.transition=anim?'transform .25s ease':'none';e.style.transform=x?`translateX(${x}px)`:''}}
document.addEventListener('touchstart',ev=>{if(OFFL||!PHONE()||ev.touches.length!==1)return;if(ev.target.closest('#lkps'))return;const r=rowAt(ev.target);
 if(PS&&(!r||r!==PS.r)){closePS();SWAL=Date.now();return}if(!r)return;const t=ev.touches[0];SW={r,x0:t.clientX,y0:t.clientY,dx:0,h:null,base:PS&&PS.r===r?PS.off:0}},{passive:true});
document.addEventListener('touchmove',ev=>{if(!SW)return;const t=ev.touches[0],dx=t.clientX-SW.x0,dy=t.clientY-SW.y0;
 if(SW.h===null){if(Math.abs(dx)<8&&Math.abs(dy)<8)return;SW.h=Math.abs(dx)>Math.abs(dy)*1.2;if(!SW.h){SW=null;return}}
 ev.preventDefault();let x=SW.base+dx;if(!SW.r.in.length)x=Math.min(x,0);if(!SW.r.out.length)x=Math.max(x,0);x=Math.max(-innerWidth*.62,Math.min(innerWidth*.62,x));SW.dx=x;shove(SW.r,x,false)},{passive:false});
document.addEventListener('touchend',()=>{if(!SW)return;const{r,dx,base}=SW;SW=null;const mv=dx-base;
 if(dx>60&&r.in.length&&(mv>20||base>0))openPS(r,'in');else if(dx<-60&&r.out.length&&(mv<-20||base<0))openPS(r,'out');else{if(PS&&PS.r===r)closePS();else shove(r,0,true)}});
function openPS(r,D){if(PS&&PS.r!==r)closePS();const W=Math.round(innerWidth*.84),off=D==='in'?W:-W;shove(r,off,true);
 let p=document.getElementById('lkps');if(p)p.remove();p=document.createElement('div');p.id='lkps';p.className=D;
 const L=r[D],n=L.reduce((a,x)=>a+(x.count||1),0),t=nm(r.u);
 p.innerHTML=`<div class="lkpsh"><b>${D==='in'?'Cited by':'Cites'} · ${n}</b><a class="lkpsx" href="${graphHref(r.u)}">Expand ⤢</a></div><div class="lkpst">${D==='in'?'Passages that cite':'Passages cited by'} ${esc2(t)}</div><div class="lkpsl">${L.map(x=>`<button type="button" data-lkgo="${esc2(x.go)}"><i style="background:${x.fill}"></i><span>${esc2(x.label)}</span>${x.count!=null?`<b>${x.count}</b>`:''}<em>${D==='in'?'→':'←'}</em></button>`).join('')}</div>`;
 document.body.append(p);requestAnimationFrame(()=>requestAnimationFrame(()=>p.classList.add('on')));
 let px=null,py=0;p.addEventListener('touchstart',e=>{px=e.touches[0].clientX;py=e.touches[0].clientY},{passive:true});p.addEventListener('touchend',e=>{if(px==null)return;const dx=e.changedTouches[0].clientX-px,dy=e.changedTouches[0].clientY-py;px=null;if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.5&&(D==='in'?dx<0:dx>0)){SWAL=Date.now();closePS()}},{passive:true});
 p.querySelector('.lkpsx').onclick=ev=>{ev.preventDefault();closePS();openOv(graphHref(r.u),'Graph of '+t,null)};
 for(const b of p.querySelectorAll('[data-lkgo]'))b.onclick=ev=>{ev.stopPropagation();closePS();location.hash=b.dataset.lkgo};
 PS={r,D,off}}
function closePS(){if(!PS)return;shove(PS.r,0,true);const p=document.getElementById('lkps');if(p){p.classList.remove('on');setTimeout(()=>p.remove(),220)}PS=null}
let SWAL=0;document.addEventListener('click',ev=>{if(!PS&&Date.now()-SWAL<700&&!ev.target.closest('#lkps')){ev.preventDefault();ev.stopPropagation();SWAL=0;return}if(PS&&!ev.target.closest('#lkps')){ev.preventDefault();ev.stopPropagation();closePS()}},true);

addEventListener('hashchange',closePS);
function phoneSheet(r){closeSheet();const bk=document.createElement('div');bk.id='lkshb';const sh=document.createElement('div');sh.id='lksh';
 const li=(L,cls)=>L.map(n=>`<button type="button" class="lkshn ${cls}" data-lkgo="${esc2(n.go)}"><i style="background:${n.fill}"></i>${esc2(n.label)}${n.count!=null?` <b>${n.count}</b>`:''}</button>`).join('');
 const t=nm(r.u);sh.innerHTML=`<div class="lkshh"><b>${esc2(t)}</b><button type="button" class="lkshx" aria-label="Close">×</button></div>
 <div class="lkshb">${r.in.length?`<div class="lksht ci">Cited by</div>${li(r.in,'ci')}`:''}${r.out.length?`<div class="lksht co">Cites</div>${li(r.out,'co')}`:''}</div>
 <a class="lkshg" href="${graphHref(r.u)}">Open the graph of ${esc2(t)} ⤢</a>`;
 document.body.append(bk,sh);requestAnimationFrame(()=>{bk.classList.add('on');sh.classList.add('on')});
 bk.onclick=closeSheet;sh.querySelector('.lkshx').onclick=closeSheet;
 sh.querySelector('.lkshg').onclick=ev=>{ev.preventDefault();closeSheet();openOv(graphHref(r.u),'Graph of '+t,null)};
 for(const b of sh.querySelectorAll('.lkshn'))b.onclick=()=>{closeSheet();location.hash=b.dataset.lkgo}}
function closeSheet(){for(const id of['lksh','lkshb']){const e=document.getElementById(id);if(e){e.classList.remove('on');setTimeout(()=>e.remove(),250)}}}
const esc2=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);

addEventListener('keydown',ev=>{if(ev.key==='Escape')closeSheet()});
function draw(){const main=document.getElementById('main');if(!main||!ROWS.length&&!document.getElementById('lkg'))return;
 if(PHONE()){phoneDraw(main);return}main.classList.remove('lkph');for(const c of main.querySelectorAll('.lkchip'))c.remove();
 G=innerWidth>=1000?Math.round(Math.min(230,Math.max(170,innerWidth*.16))):40;main.style.setProperty('--lkg',G+'px');
 let sv=document.getElementById('lkg');if(!sv){sv=document.createElementNS(SV,'svg');sv.id='lkg';main.append(sv)}
 const W=main.clientWidth,H=main.scrollHeight;sv.setAttribute('height',H);sv.style.height=H+'px';
 const MR=main.getBoundingClientRect(),EXL=lkEdge(MR.left),DL0=Math.max(Math.round(G*.6),G-56);let dl=DL0;const wide=G>=100,RH=22,RE=17,dr=W-Math.round(G*.6),act=PIN>=0?PIN:-1,hov=PIN>=0?-1:(EXP>=0?EXP:SEL);
 const fromId=FROM&&FROM.startsWith('P:')?FROM.slice(2):null;let fromBooks=null;
 if(FROM&&!fromId){try{const fu=fromHash(FROM);fromBooks=new Set(fu.b?[fu.b]:fu.t==='corp'?GB(fu.k):fu.t==='test'?TESTS.find(t=>t[0]===fu.k)[2].flatMap(GB):[])}catch(_){}}
 let h=`<defs><marker id="lkai" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0L10,5L0,10z" fill="${IN}"/></marker><marker id="lkao" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0L10,5L0,10z" fill="${OUT}"/></marker></defs>`;
 ZONES=[];REGION=null;XREG=null;SCR=null;let TOP='';const xk=XS?XS.ri+XS.D:act>=0?'p'+act:'';if(xk!==OFFK){OFFK=xk;OFF=0;PX=PXT=0}
 ROWS.forEach((r,ri)=>{const{t,h:rh,ay}=geom(r);const exRow=wide&&(ri===act||(XS&&XS.ri===ri));let paths='',nodes='';ZONES.push({ri,y0:t-2,y1:t+Math.max(rh,RH)+2});
  for(const D of['in','out']){const N=r[D];if(!N.length)continue;const pL=paths.length,nL=nodes.length;let FR='',HD='';if(D==='in'&&wide){const mwA=Math.max(...N.map(n=>lkMeasure(n.label+(n.count!=null?' '+n.count:''))));dl=Math.round(Math.min(G-40,Math.max(DL0,6-EXL+12+mwA+8)))}const ex=wide&&(ri===act||(XS&&XS.ri===ri&&XS.D===D)),mini=wide&&!ex&&ri===hov,faint=wide&&!ex&&!mini;const isL=D==='in',total=collect(r.u)[D].length,unit=N[0].book?'books':'passages';
   let show,cols=1,per,row=RH,shortL=false,SH=0;
   if(!wide)show=[{key:'#',label:String(total),more:true,fill:isL?IN:OUT}];
      else if(ex){show=N}
   else{const slots=Math.max(4,Math.floor(rh/RH));show=N.length<=slots?N:[...N.slice(0,slots-1),{key:'+',label:`+${N.length-slots+1} more`,more:true,fill:'#b4b4b4'}]}
   per=Math.ceil(show.length/cols);
   const colW=cols>1?(G-16)/cols:0;
   const SL=Math.max(4,Math.floor(rh/RH)),K=N.length<=SL?N.length:SL-1,NS=Math.min(N.length,SL);let y0=t+Math.max(0,(rh-NS*RH)/2);
   let V=show.length,FT=0,FB=0;if(ex){const mt=main.getBoundingClientRect().top,vt=-mt+56,vb=-mt+innerHeight-12,wantH=Math.max(NS*RH,Math.min(N.length*RH,(innerHeight-150)*.8));FB=Math.min(vb,y0+N.length*RH+8);FB=Math.max(FB,y0+NS*RH+8);FT=FB-y0<8*RH?Math.min(y0-26,FB-wantH-30):y0-26;FT=Math.max(FT,Math.min(y0-26,vt));const dx0=isL?dl:dr,e0=isL?G-4:W-G+4;SCR={n:N.length,y0,ft:FT+24,fb:FB-2,max:Math.max(0,y0+N.length*RH-(FB-6)),isL,ay,dx:dx0,ex0:e0,m:(dx0+e0)/2,fx:isL?6:W-G+2,fw:G-8};PX=Math.max(0,Math.min(PX,SCR.max));PXT=PX;per=N.length}
   const an=ex&&!NOANIM;
   if(ex){const mr=main.getBoundingClientRect(),ext=Math.round(isL?lkEdge(mr.left):Math.max(0,Math.min(34,innerWidth-mr.right-16))),fx=isL?6-ext:W-G+2,fw=G-8+ext,mw=Math.max(...N.map(n=>lkMeasure(n.label+(n.count!=null?' '+n.count:'')))),fits=isL?(dl-8-mw>=fx+10):(dr+8+mw<=fx+fw-10),bx=isL?fx+3:fx+fw-6;FR+=`<defs><clipPath id="lkclip"><rect x="${fx}" y="${FT+24}" width="${fw}" height="${FB-FT-26}"/></clipPath></defs><rect class="lkframe${an?' xtra':''}" x="${fx}" y="${FT}" width="${fw}" height="${FB-FT}" rx="8"/>`;{const bl=G-4-(isL?0:16),br=W-G+4+(isL?16:0),bt=t-4,bb=t+rh+4;FR+=`<path class="lkfuse${an?' xtra':''}" d="${rpoly(isL?[[fx,FT],[bl,FT],[bl,bt],[br,bt],[br,bb],[bl,bb],[bl,FB],[fx,FB]]:[[fx+fw,FT],[br,FT],[br,bt],[bl,bt],[bl,bb],[br,bb],[br,FB],[fx+fw,FB]],8)}"/>`}if(SCR.max>0)FR+=`<rect id="lkbar" class="lkbar" x="${bx}" y="${FT+26}" width="3" height="20" rx="1.5"/>`;
    HD=`<text class="colh${an?' xtra':''}" x="${isL?G-12:W-G+12}" y="${FT+17}" text-anchor="${isL?'end':'start'}">${LAB[D]} · ${total}</text>`;HD+=`<a class="lkexp${an?' xtra':''}" href="${esc(graphHref(r.u))}"><title>Open the full graph of ${esc(nm(r.u))}</title><text x="${isL?fx+12:fx+fw-12}" y="${FT+17}" text-anchor="${isL?'start':'end'}">Expand ⤢</text></a>`;
    const x0=isL?4-ext:W-G,x1=isL?G:W+ext;const yb=FB;if(ri!==act){XREG={x0,x1,y0:Math.min(FT,t-4),y1:Math.max(FB,t+rh+4)}}REGION=REGION||{x0:1e9,x1:-1e9,y0:1e9,y1:-1e9};REGION.x0=Math.min(REGION.x0,x0);REGION.x1=Math.max(REGION.x1,x1);REGION.y0=Math.min(REGION.y0,FT,t-16);REGION.y1=Math.max(REGION.y1,yb,t+rh+8)}
   if(faint){const e0=isL?G-4:W-G+4,e1=isL?G-30:W-G+30;paths+=`<path class="l rest" stroke="${isL?IN:OUT}" d="M${e0},${ay} L${e1},${ay}"/>`;continue}
   show.forEach((nd,i)=>{const c=0,y=y0+i*row+row/2,di=ex?` data-i="${i}" data-y="${y}"`:'';
    const psh=XS&&XS.ri===ri&&XS.D!==D&&wide?16:0,dx=!wide?(isL?G/2:W-G/2):cols>1?(isL?G-14-c*colW:W-G+14+c*colW):(isL?dl:dr),ex0=isL?G-4-psh:W-G+4+psh,m=(dx+ex0)/2;
    if(wide||!nd.more)paths+=`<path class="l${isL?' gl':' gr'}${an&&i>=K?' xtra':an&&SH?' shift':''}" pathLength="1"${di} stroke="${isL?IN:OUT}"${an&&i>=K?` style="--d:${Math.min(i-K,30)*14}ms"`:an&&SH?` style="--sh:${SH}px"`:''} d="${isL?`M${dx+5},${y} C${m},${y} ${m},${ay} ${ex0},${ay}`:`M${ex0},${ay} C${m},${ay} ${m},${y} ${dx-6},${y}`}" ${isL?'marker-end="url(#lkai)"':''} stroke-opacity=".6"/>`;
    if(!isL&&wide&&!nd.more)nodes+=`<path${di} class="ah${an&&i>=K?' xtra':an&&SH?' shift':''}"${an&&i>=K?` style="--d:${Math.min(i-K,30)*14}ms"`:an&&SH?` style="--sh:${SH}px"`:''} d="M${dx-14},${y-4}L${dx-6},${y}L${dx-14},${y+4}z" fill="${OUT}"/>`;
    const hl=ri===SEL&&((fromId&&nd.key===fromId)||(fromBooks&&nd.book&&fromBooks.has(nd.key)));
    const lab=shortL?(nd.book?nd.key:(LG.N[nd.key]?LG.N[nd.key][1]+' '+LG.N[nd.key][4]:nd.label)):nd.label;
    const lw=wide?(cols>1?colW-12:dl-10):0,tx=isL?dx-8:dx+8;
    if(nd.rest){nodes+=`<g class="lkn rest" data-r="${ri}" data-k="#" aria-label="${total} ${isL?'cite this':'cited'}"><rect class="hit" x="${isL?dl-30:dr-6}" y="${y-RH/2+1}" width="40" height="${RH-2}" rx="3"/><circle cx="${dx}" cy="${y}" r="3" fill="${nd.fill}"/><text x="${tx}" y="${y+4}" text-anchor="${isL?'end':'start'}" class="n">${total}</text></g>`;return}
    nodes+=`<g class="lkn${nd.more?' more':''}${hl?' hl':''}${an&&i>=K?' xtra':an&&SH?' shift':''}"${an&&i>=K?` style="--d:${Math.min(i-K,30)*14}ms"`:an&&SH?` style="--sh:${SH}px"`:''} tabindex="0" role="button"${di} data-r="${ri}" data-k="${esc(nd.key)}" data-go="${esc(nd.go||'')}" aria-label="${esc(nd.label)}${nd.count?', '+nd.count+' links':''}"><title>${esc(nd.label)}${nd.count?' · '+nd.count:''}</title><rect class="hit" x="${isL?dx-lw-2:dx-6}" y="${y-row/2+1}" width="${lw+10}" height="${row-2}" rx="3"/>${nd.more&&!wide?'':`<circle cx="${dx}" cy="${y}" r="4.5" fill="${nd.fill||'#999'}"/>`}<text x="${wide?tx:dx}" y="${y+4}" text-anchor="${wide?(isL?'end':'start'):'middle'}">${esc(lab)}${nd.count!=null?` <tspan class="n">${nd.count}</tspan>`:''}</text></g>`});
   if(!ex&&XS&&XS.ri===ri&&wide){paths=paths.slice(0,pL)+'<g class="oth">'+paths.slice(pL)+'</g>';nodes=nodes.slice(0,nL)+'<g class="oth">'+nodes.slice(nL)+'</g>'}
   if(ex){TOP+=`<g class="rowg exp">${FR}<g class="lkits" clip-path="url(#lkclip)">${paths.slice(pL)}${nodes.slice(nL)}</g>${HD}</g>`;paths=paths.slice(0,pL);nodes=nodes.slice(0,nL)}
  }
  h+=`<g class="rowg${ri===GROW?' grow':''}${exRow||ri===hov?' exp':''}${(act>=0&&ri!==act)||(act<0&&XS&&ri!==XS.ri)?' dim':''}" data-r="${ri}">${paths}${nodes}</g>`});
 h+=TOP;sv.innerHTML=h;GROW=-1;if(SCR)applyPX();
 ROWS.forEach((r,ri)=>{const v=XS&&XS.ri===ri&&wide?(XS.D==='in'?16:-16):0,tf=v?`translateX(${v}px)`:'';for(const el of r.els){if(!el.style.transition)el.style.transition='transform .28s cubic-bezier(.2,.7,.2,1)';if(el.style.transform!==tf)el.style.transform=tf}});
 for(const b of main.querySelectorAll('.lkbox'))b.remove();
 const bx=act>=0?act:XS?XS.ri:(hov>=0&&(wide||hov===SEL)?hov:-1),same=bx>=0&&bx===BOX;BOX=bx;if(bx>=0&&ROWS[bx]){const r=ROWS[bx],{t,h:rh}=geom(r);const b=document.createElement('div');b.className='lkbox'+(NOANIM||same?' still':'')+(XS&&XS.ri===bx?' fused':act<0&&bx!==SEL?' hov':'');b.style.left=(G-4)+'px';b.style.right=(G-4)+'px';b.style.top=(t-4)+'px';b.style.height=(rh+8)+'px';b.innerHTML=`<a href="${esc(graphHref(r.u))}">Graph of ${esc(nm(r.u))} ›</a>${act>=0?'<button type="button" class="lkx" aria-label="Close the list">×</button>':''}`;main.append(b);
  if(act<0){const a=b.firstElementChild,up=barY()+4-a.getBoundingClientRect().top;if(up>0&&up<rh-10)a.style.top=(up-12)+'px'}
  if(REGION&&act>=0){REGION.x0=0;REGION.x1=W;REGION.y0=Math.min(REGION.y0,t-24);REGION.y1=Math.max(REGION.y1,t+rh+8)}}}
// Rest: faint lines. Hover a row: its outline, its graph button and its first few nodes appear. Hover a side: its full list opens.
// or the row's gutter to open the full list, which stays until it is closed (×, Esc or a click
// elsewhere). A short grace period covers small slips of the pointer.
let PX=0,PXT=0,RAF=0,OFF=0,OFFK='',SCR=null,NOANIM=false,GROW=-1,ZONES=[],REGION=null,XREG=null,XS=null,CLOSE=0,PIN=-1;
function mainPt(ev){const m=document.getElementById('main');if(!m)return null;const b=m.getBoundingClientRect();return{x:ev.clientX-b.left,y:ev.clientY-b.top,W:m.clientWidth,bar:ev.clientY<barY()}}
function inRegion(p){const R=REGION;if(!R)return false;const pad=24;return p.x>=R.x0-pad&&p.x<=R.x1+pad&&p.y>=R.y0-pad&&p.y<=R.y1+pad}
// the bars that stay at the top of the window: a row beneath them is out of sight and is not hovered
function barY(){const b=document.getElementById('rdbar'),v=document.querySelector('.vhead');let y=b?b.getBoundingClientRect().bottom:0;if(v){const r=v.getBoundingClientRect();if(r.top<=y+2)y=Math.max(y,r.bottom)}return y}
function bandAt(p){if(p.bar)return -1;const z=ZONES.find(z=>p.y>=z.y0&&p.y<=z.y1);return z?z.ri:-1}
let BUSY=0;
// the margins hold either the links or the timeline; whatever is open here closes when the timeline takes its turn
window.lkShow=on=>{if(on===!OFFL)return;OFFL=!on;closePS();SW=null;if(on)return;calm();clearTimeout(BUSY);BUSY=0;const was=EXP>=0||XS||PIN>=0||SEL>=0;XS=null;EXP=PIN=SEL=-1;FROM=null;if(was)setTimeout(()=>{if(OFFL)draw()},250)};
// where the toggle between the two stands, at the left edge: an open list ends beside it
const lkEdge=l=>Math.min(34,l+6-(innerWidth>=1280?60:28));
function leave(sel,fn){const x=document.querySelectorAll(sel);if(!x.length){fn();return}for(const e of x)e.classList.add('leave');BUSY=setTimeout(()=>{BUSY=0;fn()},170)}
const XT='#lkg .xtra',XB='#lkg .xtra,.lkbox',ALL='#lkg .rowg.exp .lkn,#lkg .rowg.exp path.l,#lkg .rowg.exp .ah,#lkg .colh,.lkbox';
// An open list is held while the pointer is on it, on its row or on its graph button (which shows as soon as the row is hovered), with a margin round each. On the way to
// the button (inside the cone from where the pointer left to the button) other rows wait as well; anywhere else they answer at once.
let OFFL=false,PT=null,LAST=null,NEAR=1e9,DUE=0,BOX=-1;
const within=(p,x0,y0,x1,y1,m)=>p.x>=x0-m&&p.x<=x1+m&&p.y>=y0-m&&p.y<=y1+m;
function btnRect(){const a=document.querySelector('.lkbox a'),m=document.getElementById('main');if(!a||!m)return null;const r=a.getBoundingClientRect(),o=m.getBoundingClientRect();return{x0:r.left-o.left,y0:r.top-o.top,x1:r.right-o.left,y1:r.bottom-o.top}}
function inCone(p,o,b){const m=14,C=[[b.x0-m,b.y0-m],[b.x1+m,b.y0-m],[b.x1+m,b.y1+m],[b.x0-m,b.y1+m]],sd=(u,v)=>(p.x-v[0])*(u[1]-v[1])-(u[0]-v[0])*(p.y-v[1]),O=[o.x,o.y];
 return C.some((c,i)=>{const e=C[(i+1)%4],x=sd(O,c),y=sd(c,e),z=sd(e,O);return!((x<0||y<0||z<0)&&(x>0||y>0||z>0))})}
const isOpen=()=>XS?XS.ri:BOX>=0&&EXP===BOX?BOX:-1;
function held(p){const o=isOpen();if(o<0||p.bar)return false;const b=btnRect();
 return!!(XS&&XREG&&within(p,XREG.x0,XREG.y0,XREG.x1,XREG.y1,16)||b&&within(p,b.x0,b.y0,b.x1,b.y1,14)||p.x>=0&&p.x<=p.W&&bandAt(p)===o)}
function calm(){clearTimeout(CLOSE);CLOSE=0;NEAR=1e9}
function wait(ms){const t=performance.now()+ms;clearTimeout(CLOSE);DUE=t;CLOSE=setTimeout(()=>{CLOSE=0;NEAR=1e9;if(BUSY||PIN>=0||(EXP<0&&!XS))return;const p=PT&&mainPt(PT);if(p&&held(p))return;
 const to=()=>{const q=PT&&mainPt(PT);return q&&q.x>=0&&q.x<=q.W?bandAt(q):-1};const go=()=>{XS=null;EXP=GROW=to();draw()};if(!XS&&to()>=0)go();else leave(XS?XB:ALL,go)},ms)}
document.addEventListener('pointermove',ev=>{if(ev.pointerType&&ev.pointerType!=='mouse')return;PT={clientX:ev.clientX,clientY:ev.clientY};if(typeof OV!=='undefined'&&OV)return;if(OFFL||G<100||!ROWS.length||PIN>=0||BUSY)return;const p=mainPt(ev);if(!p)return;
 const ri=(p.x>=0&&p.x<=p.W)?bandAt(p):-1,D=p.x<G?'in':p.x>p.W-G?'out':null,o=isOpen();
 if(held(p)){calm();LAST=p;if(ri!==o||!D||!ROWS[ri][D].length)return;if(!XS){XS={ri,D};draw()}else if(D!==XS.D&&!(XREG&&within(p,XREG.x0,XREG.y0,XREG.x1,XREG.y1,16)))leave(XT,()=>{XS={ri,D};draw()});return}
 if(o>=0){const b=btnRect(),z=ZONES[o],edge=z&&p.y>=z.y0-14&&p.y<=z.y1+14,cone=b&&LAST&&inCone(p,LAST,b),way=edge||cone,ms=ri<0?350:!XS?(way?150:0):way?300:60;
  const d=b?Math.hypot(Math.max(b.x0-p.x,0,p.x-b.x1),Math.max(b.y0-p.y,0,p.y-b.y1)):0,closer=d<NEAR-1;if(closer)NEAR=d;
  if(!CLOSE||(closer&&way)||DUE>performance.now()+ms){if(ms)wait(ms)}if(ms)return}
 if(ri>=0){calm();const r=ROWS[ri];if(ri===EXP&&D&&r[D].length){XS={ri,D};LAST=p;draw();return}
  if(ri!==EXP){EXP=ri;GROW=ri;draw()}return}
 if(EXP>=0&&!CLOSE)wait(350)},{passive:true});
function applyPX(){const S=SCR,sv=document.getElementById('lkg');if(!S||!sv)return;
 for(const p of sv.querySelectorAll('.lkits path.l[data-y]')){const y=+p.dataset.y-PX;p.style.visibility=(y<S.ft-30||y>S.fb+30)?'hidden':'';p.setAttribute('d',S.isL?`M${S.dx+5},${y} C${S.m},${y} ${S.m},${S.ay} ${S.ex0},${S.ay}`:`M${S.ex0},${S.ay} C${S.m},${S.ay} ${S.m},${y} ${S.dx-6},${y}`)}
 for(const g of sv.querySelectorAll('.lkits .lkn[data-i],.lkits .ah[data-i]'))g.setAttribute('transform',`translate(0,${-PX})`);
 const b=document.getElementById('lkbar');if(b&&S.max>0){const H=S.fb-S.ft-4,th=Math.max(20,H*H/(H+S.max));b.setAttribute('height',th);b.setAttribute('y',S.ft+2+(H-th)*PX/S.max)}}
function stepPX(){const d=PXT-PX;PX=Math.abs(d)<.5?PXT:PX+d*.28;applyPX();RAF=PX!==PXT?requestAnimationFrame(stepPX):0}
document.addEventListener('wheel',ev=>{if(!SCR||SCR.max<=0||!(XS||PIN>=0))return;const p=mainPt(ev);const R=XS?XREG:REGION;if(!p||!R||p.x<R.x0||p.x>R.x1||p.y<R.y0||p.y>R.y1)return;ev.preventDefault();
 const dy=ev.deltaY*(ev.deltaMode===1?22:ev.deltaMode===2?300:1);PXT=Math.max(0,Math.min(SCR.max,PXT+dy));if(!RAF)RAF=requestAnimationFrame(stepPX)},{passive:false});
function pin(ri){PIN=ri;EXP=-1;XS=null;clearTimeout(CLOSE);CLOSE=0;draw()}
function unpin(){if(PIN<0)return;PIN=-1;draw()}
document.addEventListener('click',ev=>{if(PIN<0)return;const t=ev.target;if(t.closest&&(t.closest('.lkx'))){ev.preventDefault();unpin();return}if(t.closest&&(t.closest('#lkg .lkn')||t.closest('.lkbox')))return;const p=mainPt(ev);if(p&&inRegion(p))return;unpin()});
document.addEventListener('click',ev=>{const n=ev.target.closest&&ev.target.closest('#lkg .lkn');if(!n)return;ev.preventDefault();ev.stopPropagation();const r=ROWS[+n.dataset.r];if(!r)return;
 if(n.classList.contains('more')||n.classList.contains('rest')){if(G<100){location.href=graphHref(r.u);return}pin(+n.dataset.r);return}
 const go=n.dataset.go;if(!go)return;try{history.replaceState(Object.assign({},history.state||{},{lkn:{sel:r.u.h,from:(history.state&&history.state.lkn||{}).from||null}}),'')}catch(_){}
 NEXT={sel:go,from:r.u.h};location.hash=go},true);
document.addEventListener('keydown',ev=>{const n=ev.target.closest&&ev.target.closest('#lkg .lkn');if(n&&(ev.key==='Enter'||ev.key===' ')){ev.preventDefault();n.dispatchEvent(new MouseEvent('click',{bubbles:true}))}if(ev.key==='Escape'){if(PIN>=0){unpin();return}if(SEL>=0||EXP>=0||XS){XS=null;SEL=-1;EXP=-1;FROM=null;draw()}}});
let NEXT=null;
addEventListener('hashchange',()=>{EXP=-1;PIN=-1;XS=null;const s=history.state;if(s&&s.lkn)return;if(NEXT){try{history.replaceState(Object.assign({},s||{},{lkn:NEXT}),'')}catch(_){}NEXT=null}});
addEventListener('resize',()=>draw());

function boot(){const st=document.createElement('style');st.textContent=STY;document.head.append(st);const m=document.getElementById('main');if(!m)return;
 let q=0;const run=()=>{if(q)return;q=setTimeout(()=>{q=0;deco().catch(e=>console.error('links',e))},0)};
 new MutationObserver(ms=>{if(ms.every(x=>[...x.addedNodes,...x.removedNodes].every(n=>n.id==='lkg'||(n.classList&&n.classList.contains('lkbox')))))return;run()}).observe(m,{childList:true});
 let lastH=0;if(window.ResizeObserver)new ResizeObserver(()=>{if(m.scrollHeight!==lastH){lastH=m.scrollHeight;draw()}}).observe(m);run()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();


// Expand: the full graph grows out of the panel as a layer over the text. Back, × or Esc fold it back.
let OV=null;
function ovCss(){if(document.getElementById('lkovs'))return;const st=document.createElement('style');st.id='lkovs';st.textContent=`
#lkovb{position:fixed;inset:0;background:rgba(20,26,50,.18);z-index:60;opacity:0;transition:opacity .3s}
#lkov{position:fixed;z-index:61;background:#fff;border:1px solid #c3c9dc;border-radius:10px;box-shadow:0 10px 40px rgba(20,30,70,.25);overflow:hidden;transition:left .34s cubic-bezier(.2,.7,.2,1),top .34s cubic-bezier(.2,.7,.2,1),width .34s cubic-bezier(.2,.7,.2,1),height .34s cubic-bezier(.2,.7,.2,1)}
#lkov .lkovh{display:flex;align-items:center;gap:10px;height:40px;padding:0 10px 0 16px;border-bottom:1px solid #e3e6ef;font:600 14px 'Source Sans 3',sans-serif;color:#1d2440}
#lkov .lkovh span{flex:1}
#lkov .lkovh button{border:1px solid #c3c9dc;background:#fff;border-radius:6px;height:28px;padding:0 10px;font:600 13px 'Source Sans 3',sans-serif;color:#2b3a67;cursor:pointer}
#lkov iframe{display:block;width:100%;height:calc(100% - 41px);border:0;opacity:0;transition:opacity .25s .15s}
#lkov.ready iframe{opacity:1}
#lkov.fold iframe{opacity:0;transition:opacity .1s}
@media (prefers-reduced-motion:reduce){#lkov,#lkovb,#lkov iframe{transition:none}}`;document.head.append(st)}
function ovTarget(){const t=Math.max(52,(document.getElementById('gbar')||{getBoundingClientRect:()=>({bottom:52})}).getBoundingClientRect().bottom+8);return{left:Math.round(innerWidth*.03),top:t,width:Math.round(innerWidth*.94),height:innerHeight-t-14}}
function ovSet(el,r){el.style.left=r.left+'px';el.style.top=r.top+'px';el.style.width=r.width+'px';el.style.height=r.height+'px'}
function openOv(href,title,from){if(OV)return;ovCss();const b=document.createElement('div');b.id='lkovb';const o=document.createElement('div');o.id='lkov';o.setAttribute('role','dialog');o.setAttribute('aria-label',title);
 o.innerHTML=`<div class="lkovh"><button type="button" class="lkovb" aria-label="Back one step in the graph">← Back</button><span>${esc(title)}</span><button type="button" class="lkovx" aria-label="Close the graph and return to the text">× Close</button></div><iframe name="lkembed" title="${esc(title)}"></iframe>`;
 const fr=from?{left:from.left,top:from.top,width:from.width,height:from.height}:ovTarget();ovSet(o,fr);document.body.append(b,o);
 const f=o.querySelector('iframe');f.name='lkembed';f.addEventListener('load',()=>o.classList.add('ready'));f.src=href;
 o.querySelector('.lkovb').addEventListener('click',ev=>{ev.preventDefault();ev.stopPropagation();ovBack()});o.querySelector('.lkovx').addEventListener('click',ev=>{ev.preventDefault();ev.stopPropagation();closeOv()});b.addEventListener('click',ev=>{ev.preventDefault();ev.stopPropagation();closeOv()});
 OV={o,b,from:fr,skip:null,cur:'',title};
 requestAnimationFrame(()=>requestAnimationFrame(()=>{b.style.opacity=1;ovSet(o,ovTarget())}))}
function ovBack(){if(window.lkBack)window.lkBack();else closeOv()}
function foldOv(then){if(!OV)return then&&then();const{o,b,from}=OV;OV=null;o.classList.remove('ready');o.classList.add('fold');b.style.opacity=0;ovSet(o,from);setTimeout(()=>{o.remove();b.remove();then&&then()},350)}
// Closing the layer (×, Esc, a click outside it) is itself a move: the text without the layer becomes the newest view.
function closeOv(then){if(!OV)return;foldOv(then);if(!then&&window.lkNavPush)window.lkNavPush('')}
window.lkLayer={isOpen:()=>!!OV,hash:()=>OV?OV.cur:'',hide:()=>foldOv(),show:(g,gt)=>{if(OV){OV.skip=g;OV.o.querySelector('iframe').contentWindow.postMessage({lkgoto:g},'*')}else{openOv('graph.html'+g,gt||'Graph',null);OV.skip=g}}};
addEventListener('message',ev=>{const d=ev.data||{};if(!OV)return;if(d.lkhash!=null){const h=d.lkhash||'#';OV.cur=h;if(OV.skip===h){OV.skip=null;return}if(window.lkNavPush)window.lkNavPush(h,OV.title);return}if(d.lkclose)closeOv();if(d.lkgo){let h=d.lkgo,m=h.match(/^index\.html#e-(.+)$/),g=h.match(/^index\.html#g:(.+)$/);const go=m?'P:'+m[1].replace(/-/g,'.'):g&&!g[1].includes(',')?'B:'+g[1]:null;
 closeOv(()=>{if(go)location.hash=go;else location.href=h})}});
addEventListener('keydown',ev=>{if(ev.key==='Escape'&&OV){ev.stopImmediatePropagation();closeOv()}},true);
document.addEventListener('click',ev=>{const a=ev.target.closest&&ev.target.closest('#lkg .lkexp');if(!a)return;ev.preventDefault();ev.stopPropagation();const fr=document.querySelector('#lkg .lkframe');const r=fr?fr.getBoundingClientRect():null;const row=XS?ROWS[XS.ri]:PIN>=0?ROWS[PIN]:null;openOv(a.getAttribute('href'),'Graph of '+(row?nm(row.u):'this unit'),r)},true);
})();
