{
const NM={Gen:'Genesis',Exod:'Exodus',Lev:'Leviticus',Num:'Numbers',Deut:'Deuteronomy',Josh:'Joshua',Judg:'Judges',Ruth:'Ruth','1Sam':'1 Samuel','2Sam':'2 Samuel','1Kgs':'1 Kings','2Kgs':'2 Kings','1Chr':'1 Chronicles','2Chr':'2 Chronicles',Ezra:'Ezra',Neh:'Nehemiah',Esth:'Esther',Job:'Job',Ps:'Psalms',Prov:'Proverbs',Eccl:'Ecclesiastes',Song:'Song of Songs',Isa:'Isaiah',Jer:'Jeremiah',Lam:'Lamentations',Ezek:'Ezekiel',Dan:'Daniel',Hos:'Hosea',Joel:'Joel',Amos:'Amos',Obad:'Obadiah',Jonah:'Jonah',Mic:'Micah',Nah:'Nahum',Hab:'Habakkuk',Zeph:'Zephaniah',Hag:'Haggai',Zech:'Zechariah',Mal:'Malachi',Matt:'Matthew',Mark:'Mark',Luke:'Luke',John:'John',Acts:'Acts',Rom:'Romans','1Cor':'1 Corinthians','2Cor':'2 Corinthians',Gal:'Galatians',Eph:'Ephesians',Phil:'Philippians',Col:'Colossians','1Thess':'1 Thessalonians','2Thess':'2 Thessalonians','1Tim':'1 Timothy','2Tim':'2 Timothy',Titus:'Titus',Phlm:'Philemon',Heb:'Hebrews',Jas:'James','1Pet':'1 Peter','2Pet':'2 Peter','1John':'1 John','2John':'2 John','3John':'3 John',Jude:'Jude',Rev:'Revelation',Tob:'Tobit',Jdt:'Judith',EsthGk:'Esther (Greek)',Wis:'Wisdom',Sir:'Sirach',Bar:'Baruch',EpJer:'Letter of Jeremiah',PrAzar:'Prayer of Azariah',Sus:'Susanna',Bel:'Bel and the Dragon','1Macc':'1 Maccabees','2Macc':'2 Maccabees','1Esd':'1 Esdras',PrMan:'Prayer of Manasseh',Ps151:'Psalm 151','3Macc':'3 Maccabees','4Macc':'4 Maccabees','2Esd':'2 Esdras','1En':'1 Enoch',Jub:'Jubilees'};
const $=id=>document.getElementById(id),SV='http://www.w3.org/2000/svg';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const hid=id=>'e-'+id.replace(/\./g,'-');
let IX,G,NODE={},OUT={},IN={},CORP={},HID={},ORD={},nodes=[],edges=[],T={x:0,y:0,s:1},raf=0,alpha=0,DIR='both',TRAIL=[];
const col=k=>`var(--c-${k})`,ref=n=>`${NM[n[1]]} ${n[4]}`,sref=n=>`${n[1]} ${n[4]}`;
// The words of a passage, filled in by graph_p2.js once its book has loaded.
const words=id=>`<span class="vtxt" data-id="${esc(id)}"></span>`;
// The same words, to be selected to open the two passages side by side.
const beside=(id,other)=>`<span class="vtx" data-id="${esc(id)}" data-with="${esc(other)}"></span>`;
const vk=id=>{const n=NODE[id];return (ORD[n[1]]??999)*1e7+n[2]*1e4+(parseInt(n[4].split(':')[1])||0)};
// ---------- overview (force layout)
function sim(){if(RING)return;const W=$('stage').clientWidth,H=$('stage').clientHeight,cx=W/2,cy=H/2,n=nodes.length,k=Math.sqrt(W*H/Math.max(n,1))*.55;
  for(let i=0;i<n;i++){const a=nodes[i];for(let j=i+1;j<n;j++){const b=nodes[j];let dx=a.x-b.x,dy=a.y-b.y,d2=dx*dx+dy*dy+.01;if(d2>k*k*25)continue;const f=k*k/d2*.3;dx*=f;dy*=f;a.vx+=dx;a.vy+=dy;b.vx-=dx;b.vy-=dy}}
  for(const e of edges){const a=e.s,b=e.t;let dx=b.x-a.x,dy=b.y-a.y,d=Math.sqrt(dx*dx+dy*dy)+.01,f=(d-e.len)/d*.04*e.k;dx*=f;dy*=f;a.vx+=dx;a.vy+=dy;b.vx-=dx;b.vy-=dy}
  for(const a of nodes){a.vx+=(cx-a.x)*.0015;a.vy+=(cy-a.y)*.0015;if(a.fx!=null){a.x=a.fx;a.y=a.fy;a.vx=a.vy=0;continue}a.vx*=.82;a.vy*=.82;a.x+=a.vx*alpha;a.y+=a.vy*alpha}
  for(let i=0;i<n;i++){const a=nodes[i];for(let j=i+1;j<n;j++){const b=nodes[j];const dx=b.x-a.x,dy=b.y-a.y,d=Math.sqrt(dx*dx+dy*dy)+.01,m=(a.r||4)+(b.r||4)+6;if(d<m){const s=(m-d)/d/2;if(a.fx==null){a.x-=dx*s;a.y-=dy*s}if(b.fx==null){b.x+=dx*s;b.y+=dy*s}}}}}
function tick(){sim();alpha*=.985;draw();if(alpha>.02)raf=requestAnimationFrame(tick);else raf=0}
function kick(a=1){alpha=Math.max(alpha,a);if(!raf)raf=requestAnimationFrame(tick)}
function draw(){for(const e of edges){e.el.setAttribute('x1',e.s.x);e.el.setAttribute('y1',e.s.y);e.el.setAttribute('x2',e.t.x);e.el.setAttribute('y2',e.t.y)}for(const a of nodes)a.el.setAttribute('transform',`translate(${a.x},${a.y})`)}
function setT(){$('vp').setAttribute('transform',`translate(${T.x},${T.y}) scale(${T.s})`);const k=1/T.s;
  for(const a of nodes){a.c.setAttribute('r',a.r*k);a.c.style.strokeWidth=1.5*k;a.t.setAttribute('x',(a.r+3)*k);a.t.setAttribute('y',4*k);a.t.style.fontSize=(12*k)+'px';if(a.ang!=null){const d=a.ang*180/Math.PI,l=Math.cos(a.ang)<0;a.t.setAttribute('transform',`rotate(${l?d+180:d})`);a.t.setAttribute('text-anchor',l?'end':'start');a.t.setAttribute('x',(l?-1:1)*(a.r+3)*k);a.t.setAttribute('y',4*k)}a.t.style.strokeWidth=(3*k)+'px'}
  for(const e of edges)e.el.setAttribute('stroke-width',e.w)}
function fit(){if(!nodes.length)return;const W=$('stage').clientWidth,H=$('stage').clientHeight;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const a of nodes){x0=Math.min(x0,a.x-a.r);y0=Math.min(y0,a.y-a.r);x1=Math.max(x1,a.x+a.r+40);y1=Math.max(y1,a.y+a.r+14)}const s=Math.min(1.2,.92*Math.min(W/(x1-x0),H/(y1-y0)));T={s,x:W/2-s*(x0+x1)/2,y:H/2-s*(y0+y1)/2};setT()}
let RING=false,POS={},RINGL=[];
function ringKey(){return (ONLY?ONLYN:'all')+'|'}
function ring(N){/* RINGPOS: books on a ring in canonical order, grouped by collection */
  const G=GRP2(),at=G.findIndex(g=>g[0]==='Apocrypha'||g[0]==='Pseudepigrapha');const mid=G.filter(g=>g[0]==='Apocrypha'||g[0]==='Pseudepigrapha'),rest=G.filter(g=>!mid.includes(g));
  const nt=rest.findIndex(g=>g[0]==='Gospels and Acts');const ord=nt<0?[...rest,...mid]:[...rest.slice(0,nt),...mid,...rest.slice(nt)];
  const gap=2.5,tot=ord.reduce((s,g)=>s+g[1].length,0)+gap*ord.length,R=Math.max(260,tot*5.2);let i=gap/2;const by={};for(const a of N)by[a.id]=a;RINGL=[];
  for(const[n,bs]of ord){const s0=i;for(const b of bs){const ang=-Math.PI/2+(i+.5)/tot*2*Math.PI;const a=by[b];if(a){a.ang=ang;a.hx=Math.cos(ang)*R;a.hy=Math.sin(ang)*R}i++}RINGL.push({n,ang:-Math.PI/2+((s0+i)/2)/tot*2*Math.PI,R});i+=gap}
  RING=true;N.R=R}
function build(N,E){cancelAnimationFrame(raf);raf=0;const W=$('stage').clientWidth,H=$('stage').clientHeight;nodes=N;
  const byId={};nodes.forEach((a,i)=>{byId[a.id]=a;if(a.hx!=null){const p=POS[ringKey()+a.id];a.x=p?p.x:a.hx;a.y=p?p.y:a.hy;a.vx=a.vy=0;return}const ang=i/nodes.length*Math.PI*2;a.x=W/2+Math.cos(ang)*Math.min(W,H)*.35+(Math.random()-.5)*20;a.y=H/2+Math.sin(ang)*Math.min(W,H)*.35+(Math.random()-.5)*20;a.vx=a.vy=0});
  edges=E.filter(e=>byId[e.a]&&byId[e.b]).map(e=>({...e,s:byId[e.a],t:byId[e.b]}));
  const gE=$('E'),gN=$('N');gE.innerHTML='';gN.innerHTML='';
  for(const e of edges){const l=document.createElementNS(SV,'line');l.setAttribute('class','e');gE.append(l);e.el=l}
  for(const a of nodes){const g=document.createElementNS(SV,'g');g.setAttribute('class','node');g.setAttribute('tabindex','0');g.setAttribute('role','button');g.setAttribute('aria-label',a.aria);
    const c=document.createElementNS(SV,'circle');c.style.fill=a.fill;g.append(c);const t=document.createElementNS(SV,'text');t.textContent=a.label;g.append(t);gN.append(g);a.el=g;a.c=c;a.t=t;
    g.addEventListener('pointerdown',ev=>dragStart(ev,a));g.addEventListener('pointerenter',()=>hover(a));g.addEventListener('pointerleave',()=>hover(null));
    g.addEventListener('keydown',ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();a.go()}});g.addEventListener('focus',()=>hover(a))}
  if(N.R){alpha=0;const W=$('stage').clientWidth,H=$('stage').clientHeight,s=Math.min(W,H)/(2*(N.R+150));T={s,x:W/2,y:H/2};setT();draw();const k=1/s;for(const l of RINGL){const t=document.createElementNS(SV,'text');t.setAttribute('class','ringl');const x=Math.cos(l.ang)*(l.R+115),y=Math.sin(l.ang)*(l.R+115);t.setAttribute('x',x);t.setAttribute('y',y);t.setAttribute('text-anchor',Math.abs(Math.cos(l.ang))<.3?'middle':Math.cos(l.ang)<0?'end':'start');t.style.fontSize=(14*k)+'px';t.textContent=l.n;gN.prepend(t)}return}RING=false;for(let i=0;i<220;i++){alpha=1;sim()}alpha=.3;draw();fit();kick(.3)}
function hover(a){const tip=$('tip');if(!a){tip.style.display='none';for(const n of nodes)n.el.classList.remove('dim');for(const e of edges)e.el.classList.remove('dim','hl');return}
  const nb=new Set([a]);for(const e of edges)if(e.s===a||e.t===a){nb.add(e.s);nb.add(e.t);e.el.classList.add('hl')}else e.el.classList.add('dim');for(const n of nodes)n.el.classList.toggle('dim',!nb.has(n));
  tip.innerHTML=a.tip;tip.style.display='block';const r=$('stage').getBoundingClientRect(),bx=a.x*T.s+T.x,by=a.y*T.s+T.y;tip.style.left=Math.min(r.width-350,bx+14)+'px';tip.style.top=Math.max(4,by-10)+'px'}
let drag=null;
function dragStart(ev,a){ev.stopPropagation();const p0={x:ev.clientX,y:ev.clientY};drag={moved:false};a.el.setPointerCapture(ev.pointerId);
  const mv=e=>{const dx=e.clientX-p0.x,dy=e.clientY-p0.y;if(!drag.moved&&dx*dx+dy*dy<16)return;drag.moved=true;const r=$('stage').getBoundingClientRect();a.fx=a.x=(e.clientX-r.left-T.x)/T.s;a.fy=a.y=(e.clientY-r.top-T.y)/T.s;a.vx=a.vy=0;if(RING)POS[ringKey()+a.id]={x:a.x,y:a.y};draw()};
  const up=()=>{a.el.removeEventListener('pointermove',mv);a.el.removeEventListener('pointerup',up);a.el.removeEventListener('pointercancel',up);if(!drag.moved)a.go();drag=null};
  a.el.addEventListener('pointermove',mv);a.el.addEventListener('pointerup',up);a.el.addEventListener('pointercancel',up)}
{const svg=$('svg');let p=null;svg.addEventListener('pointerdown',e=>{p={x:e.clientX,y:e.clientY,tx:T.x,ty:T.y};svg.setPointerCapture(e.pointerId)});
 svg.addEventListener('pointermove',e=>{if(!p)return;T.x=p.tx+e.clientX-p.x;T.y=p.ty+e.clientY-p.y;setT()});
 const end=()=>{p=null};svg.addEventListener('pointerup',end);svg.addEventListener('pointercancel',end);
 svg.addEventListener('wheel',e=>{e.preventDefault();const r=svg.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top,s=Math.min(8,Math.max(.1,T.s*Math.exp(-e.deltaY*.0015)));T.x=mx-(mx-T.x)*s/T.s;T.y=my-(my-T.y)*s/T.s;T.s=s;setT()},{passive:false});
 const z=f=>{const W=$('stage').clientWidth/2,H=$('stage').clientHeight/2,s=Math.min(8,Math.max(.1,T.s*f));T.x=W-(W-T.x)*s/T.s;T.y=H-(H-T.y)*s/T.s;T.s=s;setT()};
 $('zin').onclick=()=>z(1.3);$('zout').onclick=()=>z(1/1.3);$('zfit').onclick=fit;$('zbk').onclick=()=>{const on=document.body.classList.toggle('fsheet');$('zbk').setAttribute('aria-pressed',String(on));const St=$('stage');if(on)scrollBy(0,St.getBoundingClientRect().top-56);const W=St.clientWidth,H=on?Math.max(160,innerHeight*.48-Math.max(0,St.getBoundingClientRect().top)-8):St.clientHeight,R=(nodes.R||260)+150;const s=Math.min(W,H)/(2*R);T={s,x:W/2,y:H/2};setT()};$('unpin').onclick=()=>{if(RING){for(const k of Object.keys(POS))if(k.startsWith(ringKey()))delete POS[k];canon();return}for(const a of nodes)a.fx=a.fy=null;kick(.6)}}
(function(){ // touch: pinch to zoom, drag to pan (phone)
 const C=$('cols');let Z={s:1,x:0,y:0},pts=new Map(),st=null;
 const ap=()=>{const g=C.querySelector('svg');if(g){g.style.transformOrigin='0 0';g.style.transform=`translate(${Z.x}px,${Z.y}px) scale(${Z.s})`}};
 window.pzReset=()=>{Z={s:1,x:0,y:0};ap()};window.pzSet=(s,x,y)=>{Z={s,x,y};ap()};
 const mid=()=>{const a=[...pts.values()];return a.length<2?a[0]:{x:(a[0].x+a[1].x)/2,y:(a[0].y+a[1].y)/2,d:Math.hypot(a[0].x-a[1].x,a[0].y-a[1].y)}};
 const begin=()=>{const m=mid();st={...Z,m}};
 C.addEventListener('pointerdown',e=>{if(e.pointerType!=='touch'||!PHONEG())return;pts.set(e.pointerId,{x:e.clientX,y:e.clientY});begin()});
 C.addEventListener('pointermove',e=>{if(!pts.has(e.pointerId)||!st)return;pts.set(e.pointerId,{x:e.clientX,y:e.clientY});const m=mid();const r=C.getBoundingClientRect();
  if(pts.size>=2&&st.m.d){const s=Math.min(6,Math.max(.15,st.s*m.d/st.m.d));const ox=st.m.x-r.left,oy=st.m.y-r.top;Z.s=s;Z.x=ox-(ox-st.x)*s/st.s+(m.x-st.m.x);Z.y=oy-(oy-st.y)*s/st.s+(m.y-st.m.y)}
  else{Z.x=st.x+m.x-st.m.x;Z.y=st.y+m.y-st.m.y}
  if(Math.hypot(m.x-st.m.x,m.y-st.m.y)>8||pts.size>1)C.__moved=true;ap()});
 const end=e=>{if(!pts.has(e.pointerId))return;pts.delete(e.pointerId);if(pts.size)begin();else{st=null;setTimeout(()=>C.__moved=false,50)}};
 C.addEventListener('pointerup',end);C.addEventListener('pointercancel',end);
 C.addEventListener('click',e=>{if(C.__moved){e.preventDefault();e.stopPropagation()}},true);
 const S=$('svg');const sp=new Map();let s0=null;
 S.addEventListener('pointerdown',e=>{if(e.pointerType!=='touch')return;sp.set(e.pointerId,{x:e.clientX,y:e.clientY});if(sp.size===2){const a=[...sp.values()];s0={d:Math.hypot(a[0].x-a[1].x,a[0].y-a[1].y),x:(a[0].x+a[1].x)/2,y:(a[0].y+a[1].y)/2,T:{...T}}}},true);
 S.addEventListener('pointermove',e=>{if(!sp.has(e.pointerId))return;sp.set(e.pointerId,{x:e.clientX,y:e.clientY});if(sp.size===2&&s0){e.stopImmediatePropagation();const a=[...sp.values()],d=Math.hypot(a[0].x-a[1].x,a[0].y-a[1].y),r=S.getBoundingClientRect(),mx=s0.x-r.left,my=s0.y-r.top,s=Math.min(8,Math.max(.1,s0.T.s*d/s0.d));T.x=mx-(mx-s0.T.x)*s/s0.T.s+((a[0].x+a[1].x)/2-s0.x);T.y=my-(my-s0.T.y)*s/s0.T.s+((a[0].y+a[1].y)/2-s0.y);T.s=s;setT()}},true);
 const se=e=>{sp.delete(e.pointerId);if(sp.size<2)s0=null};S.addEventListener('pointerup',se,true);S.addEventListener('pointercancel',se,true);
})();
function mode(m){const ov=m==='canon';if(!ov)document.body.classList.remove('fsheet');$('svg').style.display=ov?'':'none';$('zoomw').style.display=ov?'':'none';$('unpin').style.display=ov?'':'none';$('minw').style.display=ov?'':'none';$('cols').style.display=ov?'none':'block';$('dirw').style.display=m==='book'?'':'none';$('tip').style.display='none';$('cols').scrollTop=0}
// ---------- column views: left cites right
const PHONEG=()=>Math.min(innerWidth,screen.width||innerWidth)<760;
function colView(o){ // o: {left:[{key,label,sub,fill,go,count}], right:[...], centre:{label,sub,go}|null, links:[{a,b,w,cls}], lh, rh}
  const PH=PHONEG(),W=Math.max(560,$('stage').clientWidth-16),RH=o.rowH||24,TOP=40,lx=W*.30,rx=W*.70,cx=W/2;
  const nL=o.left.length,nR=o.right.length,Hc=o.centre?60:0,H=TOP+Math.max(nL,nR,3)*RH+30;
  const off=n=>o.centre?0:(Math.max(nL,nR)-n)*RH/2,yL=i=>TOP+off(nL)+i*RH+RH/2,yR=i=>TOP+off(nR)+i*RH+RH/2,cy=Math.min(TOP+Math.max(nL,nR,3)*RH/2,Math.max(TOP+40,($('stage').clientHeight-40)/2));
  const posL={},posR={};o.left.forEach((r,i)=>posL[r.key]=yL(i));o.right.forEach((r,i)=>posR[r.key]=yR(i));
  const cw=Math.min(220,W*.3);
  let s=`<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="${SV}"><defs>
<marker id="ai" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--in)"/></marker>
<marker id="ao" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--out)"/></marker></defs>
<text class="colh" x="${lx}" y="22" text-anchor="end">${esc(o.lh)}</text><text class="colh" x="${rx}" y="22">${esc(o.rh)}</text>`;
  const L=[];for(const k of o.links){let x1,y1,x2,y2;
    if(o.centre){if(k.a==='C'){x1=cx+cw/2;y1=cy;x2=rx-6;y2=posR[k.b]}else{x1=lx+6;y1=posL[k.a];x2=cx-cw/2;y2=cy}}
    else{x1=lx+6;y1=posL[k.a];x2=rx-6;y2=posR[k.b]}
    if(y1==null||y2==null)continue;const m=(x1+x2)/2;L.push(`<path class="l ${k.cls}" data-a="${esc(k.a)}" data-b="${esc(k.b)}" stroke-width="${k.w}" ${/par/.test(k.cls)?'':`marker-end="url(#${k.cls==='in'?'ai':'ao'})"`} d="M${x1},${y1}C${m},${y1} ${m},${y2} ${x2},${y2}"/>`)}
  s+=L.join('');
  const row=(r,side,y)=>{const x=side==='L'?lx:rx,a=side==='L'?'end':'start',tx=side==='L'?x-10:x+10,w=Math.min(W*.28,300);
    return `<g class="row" tabindex="0" role="button" data-k="${esc(r.key)}" data-s="${side}" aria-label="${esc(r.aria||r.label)}"><rect class="hit" x="${side==='L'?x-w:x}" y="${y-RH/2+1}" width="${w}" height="${RH-2}" rx="3"/><circle cx="${x}" cy="${y}" r="5" style="fill:${r.fill}"/><text x="${tx}" y="${y+4}" text-anchor="${a}">${esc(r.label)}${r.count!=null?` <tspan class="n">${r.count}</tspan>`:''}</text></g>`};
  o.left.forEach((r,i)=>s+=row(r,'L',yL(i)));o.right.forEach((r,i)=>s+=row(r,'R',yR(i)));
  if(o.centre)s+=`<g class="ctr${o.centre.go?' row':''}" ${o.centre.go?'tabindex="0" role="button" data-k="C" data-s="C"':''}><rect x="${cx-cw/2}" y="${cy-Hc/2}" width="${cw}" height="${Hc}" rx="6"/><text x="${cx}" y="${cy-2}" text-anchor="middle">${esc(o.centre.label)}</text><text x="${cx}" y="${cy+17}" text-anchor="middle" style="font:13px 'Source Sans 3',sans-serif;fill:var(--mute)">${esc(o.centre.sub||'')}</text></g>`;
  s+='</svg>';const C=$('cols');C.innerHTML=s;if(PH&&window.pzSet){const g=C.querySelector('svg');g.style.width=W+'px';g.style.height=H+'px';window.pzSet(1,Math.min(0,(C.clientWidth-W)/2),0)}
  const go={},lab={};for(const r of o.left){go['L'+r.key]=r.go;lab['L'+r.key]=r.tip}for(const r of o.right){go['R'+r.key]=r.go;lab['R'+r.key]=r.tip}if(o.centre&&o.centre.go)go.CC=o.centre.go;
  const paths=[...C.querySelectorAll('path.l')];
  const hl=(k,side)=>{for(const p of paths){const on=k==null?null:(side==='L'?p.dataset.a===k:side==='R'?p.dataset.b===k:(p.dataset.a==='C'||p.dataset.b==='C'));p.classList.toggle('hl',on===true);p.classList.toggle('dim',on===false)}
    const tip=$('tip');const t=k==null?null:lab[side+k];if(!t){tip.style.display='none';return}tip.innerHTML=t;tip.style.display='block'};
  for(const g of C.querySelectorAll('.row')){const k=g.dataset.k,sd=g.dataset.s;
    g.addEventListener('pointerenter',e=>{hl(k,sd);const r=$('stage').getBoundingClientRect(),b=g.getBoundingClientRect();$('tip').style.left=Math.min(r.width-350,Math.max(4,b.left-r.left+(sd==='L'?-60:40)))+'px';$('tip').style.top=(b.bottom-r.top+4)+'px'});
    g.addEventListener('pointerleave',()=>hl(null));g.addEventListener('focus',()=>hl(k,sd));g.addEventListener('blur',()=>hl(null));
    const f=go[sd+k];g.addEventListener('click',()=>f&&f());g.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&f){e.preventDefault();f()}})}}
// ---------- book-level counts
let BIN={},BOUT={};
function counts(){BIN={};BOUT={};for(const[a,b]of G.edges){const x=NODE[a][1],y=NODE[b][1];(BOUT[x]=BOUT[x]||{})[y]=(BOUT[x][y]||0)+1;(BIN[y]=BIN[y]||{})[x]=(BIN[y][x]||0)+1}}
const lw=v=>Math.min(3.5,.8+Math.log2(v)*.5);
// ---------- views
let COLL=new Set((()=>{try{return JSON.parse(localStorage.getItem('graphColl')||'[]')}catch(_){return[]}})()),HIDE=new Set((()=>{try{return JSON.parse(localStorage.getItem('graphHide')||'[]')}catch(_){return[]}})()),SEL='';
function GRP2(){const C=Object.fromEntries(IX.corpora.map(c=>[c.key,c]));return[[C.torah.name,C.torah.books],[C.fp.name,C.fp.books],[C.lp.name,C.lp.books],[C.wr.name,C.wr.books],['Gospels and Acts',['Matt','Mark','Luke','John','Acts']],['Letters of Paul',['Rom','1Cor','2Cor','Gal','Eph','Phil','Col','1Thess','2Thess','1Tim','2Tim','Titus','Phlm']],['Hebrews and the general letters',['Heb','Jas','1Pet','2Pet','1John','2John','3John','Jude']],['Revelation',['Rev']],['Apocrypha',C.dc.books.filter(b=>b!=='1En'&&b!=='Jub')],['Pseudepigrapha',['1En','Jub']]].map(([n,bs])=>[n,bs.filter(b=>NM[b]&&(!ONLY||ONLY.has(b)))]).filter(g=>g[1].length)}
function bookFilter(){const G=GRP2();return `<style>.fg{margin:10px 0}.fgh{display:flex;align-items:center;gap:6px;font:700 15px 'Source Sans 3',sans-serif;color:#1d2440;border-bottom:2px solid #2b3a67;padding:4px 0}.fgh .gn{flex:1}.fgh.off .gn{text-decoration:line-through;opacity:.5}#side .fc{border:0!important;background:transparent;width:28px;height:28px;padding:0!important;cursor:pointer;font:600 15px sans-serif;color:inherit;text-decoration:none!important}.fl{list-style:none;margin:0;padding:0 0 0 26px}.fl[hidden]{display:none}.fr{display:flex;align-items:center;justify-content:space-between;padding:4px 6px;border-radius:4px;cursor:pointer;min-height:34px}.fr:hover{background:#eef0f6}.fr.sel{background:#dfe4f2;outline:2px solid #2b3a67}.fr.off .fn{text-decoration:line-through;opacity:.5}.fn{color:#2b3a67}#side .fx{border:1px solid #ccd!important;text-decoration:none!important;display:inline-flex;align-items:center;justify-content:center;padding:0!important;border-radius:4px;background:transparent;width:30px;height:28px;cursor:pointer;font:600 15px sans-serif;color:inherit}</style>
<div style="display:flex;justify-content:space-between;align-items:center"><h2 style="font-size:16px;margin:0">Books</h2>${HIDE.size?`<button type="button" class="fx" style="width:auto;padding:0 8px" data-xall="1">Show all</button>`:''}</div><p style="font-size:13px;color:var(--mute);margin:4px 0">Select a row to find the book in the graph; select its name to open it; × removes it from the graph.</p>`+G.map(([n,bs],gi)=>{const all=bs.every(b=>HIDE.has(b)),cl=COLL.has(n);return `<div class="fg"><div class="fgh${all?' off':''}"><button type="button" class="fc" data-cg="${gi}" aria-expanded="${!cl}" aria-label="Show or hide the books of ${esc(n)}">${cl?'▸':'▾'}</button><span class="gn">${esc(n)}</span><button type="button" class="fx" data-xg="${gi}" aria-label="${all?'Restore':'Remove'} ${esc(n)}">${all?'+':'×'}</button></div><ul class="fl"${cl?' hidden':''}>${bs.map(b=>`<li class="fr${HIDE.has(b)?' off':''}${SEL===b?' sel':''}" data-fb="${b}"><a class="fn" href="#b-${b}">${esc(NM[b])}</a><button type="button" class="fx" data-xb="${b}" aria-label="${HIDE.has(b)?'Restore':'Remove'} ${esc(NM[b])}">${HIDE.has(b)?'+':'×'}</button></li>`).join('')}</ul></div>`}).join('')}
document.addEventListener('click',ev=>{const sd=ev.target.closest('#side');if(!sd)return;const t=ev.target;const save=()=>{try{localStorage.setItem('graphHide',JSON.stringify([...HIDE]))}catch(_){}};
 const cg=t.closest('[data-cg]');if(cg){const g=cg.closest('.fg'),n=GRP2()[+cg.dataset.cg][0],ul=g.querySelector('.fl');COLL.has(n)?COLL.delete(n):COLL.add(n);try{localStorage.setItem('graphColl',JSON.stringify([...COLL]))}catch(_){}const cl=COLL.has(n);ul.hidden=cl;cg.textContent=cl?'▸':'▾';cg.setAttribute('aria-expanded',String(!cl));return}
 if(t.closest('[data-xall]')){HIDE.clear();save();canon();return}
 const xg=t.closest('[data-xg]');if(xg){const bs=GRP2()[+xg.dataset.xg][1];const all=bs.every(b=>HIDE.has(b));for(const b of bs)all?HIDE.delete(b):HIDE.add(b);save();canon();return}
 const xb=t.closest('[data-xb]');if(xb){const b=xb.dataset.xb;HIDE.has(b)?HIDE.delete(b):HIDE.add(b);if(SEL===b)SEL='';save();canon();return}
 if(t.closest('a.fn'))return;const r=t.closest('[data-fb]');if(r){SEL=SEL===r.dataset.fb?'':r.dataset.fb;for(const x of sd.querySelectorAll('.fr'))x.classList.toggle('sel',x.dataset.fb===SEL);const a=nodes.find(n=>n.id===SEL);hover(a||null)}},true);
let ONLY=null,ONLYN='';function canon(){mode('canon');const min=+$('min').value;
  const cnt={},pair={};for(const n of G.nodes)if((!ONLY||ONLY.has(n[1]))&&!HIDE.has(n[1]))cnt[n[1]]=(cnt[n[1]]||0)+1;
  for(const[a,b]of G.edges){const x=NODE[a][1],y=NODE[b][1];if(x===y||HIDE.has(x)||HIDE.has(y)||(ONLY&&!(ONLY.has(x)&&ONLY.has(y))))continue;const k=x<y?x+'|'+y:y+'|'+x;pair[k]=(pair[k]||0)+1}
  const N=Object.keys(cnt).map(b=>{const i=Object.entries(BIN[b]||{}).filter(([o])=>o!==b).reduce((s,[,v])=>s+v,0),o=Object.entries(BOUT[b]||{}).filter(([x])=>x!==b).reduce((s,[,v])=>s+v,0);
    return{id:b,label:b,r:2.5+Math.sqrt(cnt[b])*.2,fill:col(CORP[b]),aria:`${NM[b]}: cited ${i} times by other books, cites other books ${o} times. Open.`,tip:`<b>${esc(NM[b])}</b><br><span class="dir-in">Cited by other books: ${i}</span><br><span class="dir-out">Cites other books: ${o}</span><br><span style="color:var(--mute)">Select to see which books cite it and which it cites.</span>`,go:()=>nav('b-'+b)}});
  const E=Object.entries(pair).filter(([,v])=>v>=min).map(([k,v])=>{const[a,b]=k.split('|');return{a,b,w:Math.min(2.5,.5+Math.log2(v)*.3),len:140/Math.log2(v+2),k:Math.min(3,.4+Math.log2(v)/3)}});
  ring(N);build(N,E);
  $('side').innerHTML=`<h2>${ONLY?esc(ONLYN):'Whole canon'}</h2>${ONLY?`<div class='acts'><a class='btn' href='index.html#g:${[...ONLY].join(',')}'>Open the matrix</a></div>`:''}<p>Each circle is a book, coloured by corpus; lines join books whose passages reference one another. Select a book to open it: the books that <span class="dir-in">cite it</span> appear on the left, the books that <span class="dir-out">it cites</span> on the right.</p>${bookFilter()}`}
function book(b){mode('book');for(const x of $('dirw').querySelectorAll('button'))x.setAttribute('aria-pressed',x.dataset.d===DIR);
  const ins=Object.entries(BIN[b]||{}).filter(([o])=>o!==b).sort((x,y)=>ORD[x[0]]-ORD[y[0]]),outs=Object.entries(BOUT[b]||{}).filter(([o])=>o!==b).sort((x,y)=>ORD[x[0]]-ORD[y[0]]);
  const self=(BOUT[b]||{})[b]||0,showI=DIR!=='out',showO=DIR!=='in';
  const mk=(o,v,d)=>({key:o,label:NM[o],count:v,fill:col(CORP[o]),aria:d==='in'?`${NM[o]} cites ${NM[b]} ${v} times; show the passages`:`${NM[b]} cites ${NM[o]} ${v} times; show the passages`,
    tip:d==='in'?`<b>${esc(NM[o])}</b> cites ${esc(NM[b])}: ${v}<br><span style="color:var(--mute)">Select to list each passage in ${esc(NM[o])} and the passage of ${esc(NM[b])} it cites.</span>`:`<b>${esc(NM[b])}</b> cites ${esc(NM[o])}: ${v}<br><span style="color:var(--mute)">Select to list each passage in ${esc(NM[b])} and the passage of ${esc(NM[o])} it cites.</span>`,
    go:()=>nav(d==='in'?`p-${o}-${b}`:`p-${b}-${o}`)});
  colView({left:showI?ins.map(([o,v])=>mk(o,v,'in')):[],right:showO?outs.map(([o,v])=>mk(o,v,'out')):[],lh:showI?`Cited by (${ins.reduce((s,x)=>s+x[1],0)})`:'',rh:showO?`Cites (${outs.reduce((s,x)=>s+x[1],0)})`:'',
    centre:{label:NM[b],sub:self?`${self} references within the book`:'',go:self?()=>nav(`p-${b}-${b}`):null},
    links:[...(showI?ins.map(([o,v])=>({a:o,b:'C',w:lw(v),cls:'in'})):[]),...(showO?outs.map(([o,v])=>({a:'C',b:o,w:lw(v),cls:'out'})):[])]});
  $('side').innerHTML=`<h2>${esc(NM[b])}</h2><p><span class="dir-in">Left: books that cite ${esc(NM[b])}.</span> <span class="dir-out">Right: books that ${esc(NM[b])} cites.</span> Numbers count passage-to-passage references. Select a book to see the passages on both sides of each reference.${self?` Select the centre to see the ${self} references within ${esc(NM[b])}.`:''}</p>
<div class="acts"><a class="btn" href="index.html#g:${b}">Open the matrix</a></div>
${showI?`<h2 style="font-size:16px" class="dir-in">Cited by</h2><ul>${ins.slice().sort((x,y)=>y[1]-x[1]).map(([o,v])=>`<li><button type="button" data-h="p-${o}-${b}">${esc(NM[o])}</button>: ${v}</li>`).join('')||'<li>None recorded.</li>'}</ul>`:''}
${showO?`<h2 style="font-size:16px;margin-top:12px" class="dir-out">Cites</h2><ul>${outs.slice().sort((x,y)=>y[1]-x[1]).map(([o,v])=>`<li><button type="button" data-h="p-${b}-${o}">${esc(NM[o])}</button>: ${v}</li>`).join('')||'<li>None recorded.</li>'}</ul>`:''}`}
function pair(x,y){mode('pair'); // x cites y
  const E=G.edges.filter(([a,b])=>NODE[a][1]===x&&NODE[b][1]===y);
  const Ls=[...new Set(E.map(e=>e[0]))].sort((a,b)=>vk(a)-vk(b)),Rs=[...new Set(E.map(e=>e[1]))].sort((a,b)=>vk(a)-vk(b));
  const cnt=(id,i)=>E.filter(e=>e[i]===id).length;
  const mk=id=>{const n=NODE[id];return{key:id,label:sref(n),fill:col(CORP[n[1]]),aria:ref(n),tip:`<b>${esc(ref(n))}</b><br>${words(id)}<br><span style="color:var(--mute)">Select to open this passage with everything it cites and everything that cites it.</span>`,go:()=>nav(hid(id))}};
  const same=x===y;
  colView({left:Ls.map(mk),right:Rs.map(mk),lh:same?`${NM[x]}: citing passage`:`${NM[x]} (citing)`,rh:same?`${NM[y]}: passage cited`:`${NM[y]} (cited)`,rowH:26,links:E.map(([a,b,,p])=>({a,b,w:1.2,cls:p?'in par':'in'}))});
  const rev=!same&&((BOUT[y]||{})[x]||0);
  const grp=Ls.map(a=>{const n=NODE[a];return `<div class="pair"><b><a href="index.html#${hid(a)}">${esc(ref(n))}</a></b>${words(a)}${E.filter(e=>e[0]===a).map(([,b,t,p])=>{const m=NODE[b];return `${p?'↔ parallel, no direction, with':'→ cites'} <a href="index.html#${hid(b)}">${esc(ref(m))}</a> <span class="q">(${esc(t)})</span>${beside(b,a)}`}).join('')}</div>`}).join('');
  $('side').innerHTML=`<h2>${same?`References within ${esc(NM[x])}`:`${esc(NM[x])} citing ${esc(NM[y])}`}</h2><p>${E.length} reference${E.length===1?'':'s'}. Each passage on the left cites the passage it is joined to on the right. Select a passage in the graph to follow its own references. Below, select the text of a cited passage to read it side by side with the passage that cites it; the references open the matrix.</p>
<div class="acts">${same?'':`<button class="b" type="button" data-h="p-${y}-${x}">${esc(NM[y])} citing ${esc(NM[x])} (${rev})</button><button class="b" type="button" data-h="b-${x}">Open ${esc(NM[x])}</button><button class="b" type="button" data-h="b-${y}">Open ${esc(NM[y])}</button>`}</div>${grp}`}
function unitView(b,inU,label){mode('pass');
  const S=new Set(G.nodes.filter(n=>n[1]===b&&inU(n)).map(n=>n[0]));const vkey=id=>vk(id);
  const insE=G.edges.filter(([a,c])=>S.has(c)&&!S.has(a)),outE=G.edges.filter(([a,c])=>S.has(a)&&!S.has(c)),wE=G.edges.filter(([a,c])=>S.has(a)&&S.has(c));
  const showI=DIR!=='out',showO=DIR!=='in';
  const L=[...new Set(insE.map(e=>e[0]))].sort((x,y)=>vkey(x)-vkey(y)),R=[...new Set(outE.map(e=>e[1]))].sort((x,y)=>vkey(x)-vkey(y));
  const mk=o=>{const m=NODE[o];return{key:o,label:sref(m),fill:col(CORP[m[1]]),aria:ref(m),tip:`<b>${esc(ref(m))}</b><br>${words(o)}<br><span style="color:var(--mute)">Select to move to this passage.</span>`,go:()=>nav(hid(o))}};
  colView({left:showI?L.map(mk):[],right:showO?R.map(mk):[],lh:showI?`Cited by (${insE.length})`:'',rh:showO?`Cites (${outE.length})`:'',centre:{label,sub:wE.length?`${wE.length} reference${wE.length===1?'':'s'} within`:'',go:null},
    links:[...(showI?L.map(o=>({a:o,b:'C',w:1.2,cls:'in'})):[]),...(showO?R.map(o=>({a:'C',b:o,w:1.2,cls:'out'})):[])]});
  const li=(E,i,j,verb)=>E.slice().sort((x,y)=>vkey(x[i])-vkey(y[i])).map(e=>{const m=NODE[e[i]],h=NODE[e[j]];return `<li><button type="button" data-h="${hid(e[i])}">${esc(ref(m))}</button> ${verb} <button type="button" data-h="${hid(e[j])}">${esc(ref(h))}</button> <span style="color:var(--mute)">(${esc(e[2])})</span>${beside(e[i],e[j])}</li>`}).join('')||'<li>None recorded.</li>';
  $('side').innerHTML=`<h2>${esc(label)}</h2><p>${S.size} passage${S.size===1?'':'s'} in this unit. Only references that cross its edge are drawn; ${wE.length} reference${wE.length===1?' stays':'s stay'} within it.</p>
${showI?`<h2 style="font-size:16px" class="dir-in">Cited by</h2><ul>${li(insE,0,1,'cites')}</ul>`:''}${showO?`<h2 style="font-size:16px;margin-top:12px" class="dir-out">Cites</h2><ul>${li(outE,1,0,'is cited by')}</ul>`:''}`}
function passage(id){mode('pass');const n=NODE[id],ins=(IN[id]||[]).slice().sort((a,b)=>vk(a[0])-vk(b[0])),outs=(OUT[id]||[]).slice().sort((a,b)=>vk(a[0])-vk(b[0]));
  const mk=([o,t],d)=>{const m=NODE[o];return{key:o,label:sref(m),fill:col(CORP[m[1]]),aria:ref(m),tip:`<b>${esc(ref(m))}</b> (${esc(t)})<br>${words(o)}<br><span style="color:var(--mute)">Select to move to this passage.</span>`,go:()=>nav(hid(o))}};
  colView({left:ins.map(x=>mk(x,'in')),right:outs.map(x=>mk(x,'out')),lh:`Cited by (${ins.length})`,rh:`Cites (${outs.length})`,centre:{label:ref(n),sub:'Open in the matrix',go:()=>{goOut('index.html#'+hid(id))}},
    links:[...ins.map(([o,,p])=>({a:o,b:'C',w:1.2,cls:p?'in par':'in'})),...outs.map(([o,,p])=>({a:'C',b:o,w:1.2,cls:p?'out par':'out'}))]});
  const li=(arr)=>arr.map(([o,t,p])=>{const m=NODE[o];return `<li><button type="button" data-h="${hid(o)}">${esc(ref(m))}</button> <span style="color:var(--mute)">(${esc(t)}${p?', parallel, no direction':''})</span>${beside(o,id)}</li>`}).join('')||'<li>None recorded.</li>';
  $('side').innerHTML=`<h2>${esc(ref(n))}</h2><p style="color:var(--ink)">${words(id)}</p><div class="acts"><a class="btn" href="index.html#${hid(id)}">Open in the matrix</a><button class="b" type="button" data-h="b-${n[1]}">Open ${esc(NM[n[1]])}</button></div>
<h2 style="font-size:16px" class="dir-in">Cited by</h2><ul>${li(ins)}</ul><h2 style="font-size:16px;margin-top:12px" class="dir-out">Cites</h2><ul>${li(outs)}</ul>`}
// ---------- routing, trail, back
function title(h){if(!h)return'Whole canon';let m;if(m=h.match(/^b-(.+)$/))return NM[m[1]];if(m=h.match(/^p-(.+?)-(.+)$/))return m[1]===m[2]?`Within ${NM[m[1]]}`:`${NM[m[1]]} citing ${NM[m[2]]}`;if(HID[h])return ref(NODE[HID[h]]);if(m=h.match(/^g-([^~]+)~/))return decodeURIComponent(m[1]);if(m=h.match(/^c-(.+)-(\d+)$/))return NM[m[1]]+' '+m[2];if(m=h.match(/^r-(.+)-(\d+)\.(\d+)-(\d+)\.(\d+)$/))return NM[m[1]]+' '+m[2]+':'+m[3]+'–'+m[4]+':'+m[5];if(m=h.match(/^c-(.+)-(\d+)$/))return (NM[m[1]]||m[1])+' '+m[2];return decodeURIComponent(h)}
function nav(h){location.hash=h}
function crumb(){const t=TRAIL;$('crumb').innerHTML=t.map((h,i)=>i<t.length-1?`<button type="button" data-h="${esc(h)}">${esc(title(h))}</button><span>›</span>`:`<b>${esc(title(h))}</b>`).join(' ')}
function route(){const h=decodeURIComponent(location.hash.slice(1));$('back').href='index.html'+(h.startsWith('e-')?'#'+h:'');
  const i=TRAIL.indexOf(h);if(!h)TRAIL=[''];else if(i>=0)TRAIL=TRAIL.slice(0,i+1);else{if(!TRAIL.length)TRAIL=[''];TRAIL.push(h)}crumb();
  let m;if(HID[h]){passage(HID[h]);return}
  if((m=h.match(/^p-(.+?)-(.+)$/))&&NM[m[1]]&&NM[m[2]]){pair(m[1],m[2]);return}
  if((m=h.match(/^b-(.+)$/))&&NM[m[1]]){book(m[1]);return}
  if((m=h.match(/^c-(.+)-(\d+)$/))&&NM[m[1]]){const c=+m[2];unitView(m[1],n=>n[2]===c,NM[m[1]]+' '+c);return}
  if((m=h.match(/^r-(.+)-(\d+)\.(\d+)-(\d+)\.(\d+)$/))&&NM[m[1]]){const a=+m[2]*1000+ +m[3],z=+m[4]*1000+ +m[5];const lb=NM[m[1]]+' '+m[2]+':'+m[3]+(m[2]===m[4]?(m[3]===m[5]?'':'–'+m[5]):'–'+m[4]+':'+m[5]);unitView(m[1],n=>{const v=n[2]*1000+parseInt(String(n[4]).split(':')[1]);return v>=a&&v<=z},lb);return}
  if((m=h.match(/^g-(.*)~(.+)$/))){ONLYN=m[1];ONLY=new Set(m[2].split(','));canon();return}
  ONLY=null;canon()}
$('bk').onclick=()=>{if(window.lkBack)window.lkBack();else if(history.length>1)history.back();else location.href='read.html'};
document.addEventListener('click',e=>{const b=e.target.closest('[data-h]');if(b&&!b.closest('svg'))nav(b.dataset.h)});
$('dirw').addEventListener('click',e=>{const b=e.target.closest('[data-d]');if(!b)return;DIR=b.dataset.d;route()});
(async()=>{try{[IX,G]=await Promise.all([fetch('data/index.json').then(r=>r.json()),fetch('data/graph.json').then(r=>r.json())]);
  let o=0;for(const k of IX.corpora)for(const b of k.books){CORP[b]=k.key;ORD[b]=o++}for(const n of G.nodes){NODE[n[0]]=n;HID[hid(n[0])]=n[0]}
  for(const[a,b,t,p]of G.edges){(OUT[a]=OUT[a]||[]).push([b,t,p]);(IN[b]=IN[b]||[]).push([a,t,p])}counts();
  $('leg').innerHTML=IX.corpora.map(k=>`<span><i style="background:${col(k.key)}"></i>${esc(k.name)}</span>`).join('')+`<span class="dir-in">― cited by (inbound)</span><span class="dir-out">― cites (outbound)</span><span>- - - parallel, no direction</span>`;
  if(!location.hash.slice(1)){let t='';try{t=sessionStorage.getItem('graphTarget')||localStorage.getItem('graphTarget')||''}catch(_){}if(t)history.replaceState(null,'','#'+t)}
  try{sessionStorage.removeItem('graphTarget');localStorage.removeItem('graphTarget')}catch(_){}
  route()}catch(err){$('side').innerHTML='<p>The graph data could not be loaded: '+esc(err.message)+'</p>'}})();
addEventListener('hashchange',route);
$('min').addEventListener('input',()=>{$('minv').textContent=$('min').value;if(!location.hash.slice(1))canon()});
let RZT=0;addEventListener('resize',()=>{clearTimeout(RZT);RZT=setTimeout(()=>{if(typeof G!=='undefined'&&G&&location.hash.slice(1))route()},120)});
}
