/* The timeline, inside the text at every level of the reading view, as the links are (trial).

   It is expanded and minimized at its own head, beside the title of the text, where the line begins; the head stays in view
   with the line. It is drawn in the empty margin, so the text never moves: the line of years draws itself downward out of the
   head and the ties grow out of it to the rows, and minimizing it draws everything back up into the head.
   The choice is kept for the next visit; the timeline begins hidden.

   One line of years stands at the left edge of the page and stays in view. It holds the years of whatever is open: the whole
   of Scripture, a testament, a collection, a book. Each row of the text (the title and each part listed under it) is tied to
   its place on that line, once for when it happened (blue) and once for when it was written (gold). At rest the ties are
   faint; pointing at a row brings its two ties forward and writes its dates on the row's own edge. On a phone, where nothing
   can be pointed at, the row nearest the top of the screen is the one brought forward.

   The line is not navigated: the reader moves through the text. Opening a part stretches the line to the years of that part,
   going out widens it again, and following a link carries it to the years of the passage that the link leads to.

   All dates come from data/books.json (timeline.then, timeline.written). They are dates of whole books, so the chapters,
   sections and passages of a book show where that book stands. Where several dates of writing are recorded, the gold reaches
   from the earliest to the latest. */
(function(){
const yr=y=>y<0?-y+' BC':'AD '+y;
const years=(a,b)=>a==null&&b==null?'no date recorded':a==null?'by '+yr(b):b==null?'from '+yr(a):a===b?yr(a):a<0&&b<0?`${-a}–${-b} BC`:a>0?`AD ${a}–${b}`:`${yr(a)}–${yr(b)}`;
const tl=b=>(BOOKS[b]||{}).timeline||{};
const dates=(b,f)=>((tl(b)[f]||{}).positions||[]).map(p=>({a:p.from,b:p.to,label:p.label||''}));
const known=p=>p.a!=null||p.b!=null;
// the years a book covers: the recorded whole where both ends are known, otherwise what its recorded dates reach
function covers(b){const t=tl(b).then||{},ps=dates(b,'then').filter(known);if(t.from!=null&&t.to!=null)return{a:t.from,b:t.to};if(!ps.length)return null;
 const lo=Math.min(...ps.map(p=>p.a==null?p.b:p.a)),hi=Math.max(...ps.map(p=>p.b==null?p.a:p.b));return{a:ps.some(p=>p.a==null)||t.from==null&&t.to!=null?null:lo,b:hi,lo}}
// the earliest or the latest year recorded for the writing, as {a,b} with one end empty for "from" and "by". For the latest,
// a range that only encloses a narrower recorded date is passed over, and so is a bare "by" where anything closer is recorded.
function written(b,late){let ps=dates(b,'written').filter(known);if(!ps.length)return null;const two=p=>p.a!=null&&p.b!=null;
 if(!late){const v=p=>p.a==null?p.b:p.a,p=ps.sort((p,q)=>v(p)-v(q))[0];return p.a==null?{a:null,b:p.b}:two(p)?{a:p.a,b:p.a}:{a:p.a,b:null}}
 ps=ps.filter(p=>!two(p)||!ps.some(q=>two(q)&&q.a>=p.a&&q.b<=p.b&&q.b-q.a<p.b-p.a));const c=ps.filter(p=>p.a!=null);if(c.length)ps=c;
 const v=p=>p.b==null?p.a+.5:p.b,p=ps.sort((p,q)=>v(q)-v(p))[0];return p.b==null?{a:p.a,b:null}:two(p)?{a:p.b,b:p.b}:{a:null,b:p.b}}
const PH=()=>innerWidth<=760,low=u=>['ch','sec','pas'].includes(u.t);
const books=u=>u.b?[u.b]:u.t==='corp'?GB(u.k):u.t==='test'?TESTS.find(t=>t[0]===u.k)[2].flatMap(GB):ORDER;
// the dates of one row: {h:[from,to], w:[from,to]} on the line, and in words
function datesOf(u){const B=books(u),H=B.map(covers).filter(Boolean),E=B.map(b=>written(b,false)).filter(Boolean),L=B.map(b=>written(b,true)).filter(Boolean),r={};
 const lo=p=>p.a==null?(p.lo==null?p.b:p.lo):p.a,hi=p=>p.b==null?p.a:p.b;
 if(H.length){r.h=[Math.min(...H.map(lo)),Math.max(...H.map(hi))];r.ht=H.length===1?years(H[0].a,H[0].b):years(...r.h)}
 if(E.length){r.w=[Math.min(...E.map(lo)),Math.max(...L.map(hi))];const e=E[0],l=L[0];r.wt=B.length>1||e.a!=null&&l.b!=null?years(...r.w):r.w[0]===r.w[1]?years(e.a,e.b):(e.a==null?'by '+yr(r.w[0])+' or as late as ':'from '+yr(r.w[0])+' to ')+yr(r.w[1])+(l.b==null?' or later':'')}
 return r}

let rows=[],goal=null,view=null,anim=0,hot=-1,svg=null,chip=null,seen='',btn=null,on=false,amt=0,run=0;
try{on=localStorage.getItem('rdTimeline')==='1'}catch(_){}amt=+on;
const calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
function toggle(){
 on=!on;try{localStorage.setItem('rdTimeline',on?'1':'0')}catch(_){}label();cancelAnimationFrame(run);
 const a=amt,z=+on,t0=performance.now(),D=calm()?0:700*Math.abs(z-a);if(!D){amt=z;paint();return}
 const step=t=>{const x=Math.min(1,Math.max(0,(t-t0)/D));amt=a+(z-a)*(x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2);paint();if(x<1)run=requestAnimationFrame(step)};run=requestAnimationFrame(step)}
function label(){
 if(!btn){btn=document.createElement('button');btn.type='button';btn.id='thead';btn.innerHTML='<span>Timeline</span><svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1.5 1.5L6 6L10.5 1.5"/></svg>';btn.onclick=toggle;
  // pointing at the head is not pointing at the title behind it
  btn.addEventListener('pointermove',e=>{e.stopPropagation();if(hot>=0){hot=-1;soon()}});
  document.getElementById('main').before(btn)}
 btn.hidden=!goal;btn.classList.toggle('on',on);btn.setAttribute('aria-expanded',on);btn.title=on?'Minimize the timeline':'Expand the timeline'}
function collect(){
 const main=document.getElementById('main');rows=[];hot=-1;const h2=main.querySelector(':scope>h2');
 if(!cur||cur.t==='cmp'||!h2){goal=null;return}
 rows.push({el:h2,u:cur,...datesOf(cur)});
 if(!low(cur)&&cur.t!=='book')for(const k of main.querySelectorAll(':scope>.kid[data-h]')){const u=fromHash(k.dataset.h);rows.push({el:k,u,...datesOf(u)})}
 const v=rows.flatMap(r=>[...(r.h||[]),...(r.w||[])]);if(!v.length){goal=null;return}
 const a=Math.min(...v),b=Math.max(...v),pad=Math.max(5,(b-a)*.05);goal=[a-pad,b+pad];
}
// the line moves from the years it showed to the years of what was opened, in the same moment as the text
function travel(){
 cancelAnimationFrame(anim);label();if(!goal){view=null;paint();return}
 if(!view||!amt||calm()){view=goal.slice();paint();return}
 const from=view.slice(),to=goal.slice(),t0=performance.now(),D=650;
 const step=t=>{const x=Math.min(1,Math.max(0,(t-t0)/D)),k=x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;view=[from[0]+(to[0]-from[0])*k,from[1]+(to[1]-from[1])*k];paint();if(x<1)anim=requestAnimationFrame(step)};anim=requestAnimationFrame(step)
}
// the place to the right of a title of one line, if something of this width fits there
function beside(el,w,right){const g=document.createRange();g.selectNodeContents(el);const q=[...g.getClientRects()],e=Math.max(...q.map(z=>z.right)),gap=PH()?8:16;return new Set(q.map(z=>Math.round(z.top))).size===1&&e+gap+w<=right?{x:e+gap,y:q[0].top+q[0].height/2+2}:null}
function paint(){
 if(!svg){const d=document.createElement('div');d.id='tline';d.setAttribute('aria-hidden','true');d.innerHTML='<svg></svg>';document.body.append(d);svg=d.firstChild;chip=document.createElement('div');chip.id='tchip';document.body.append(chip)}
 if(!view||!rows.length){svg.innerHTML='';chip.className='';return}
 const main=document.getElementById('main'),M=main.getBoundingClientRect(),ph=PH(),bar=document.getElementById('rdbar'),vh=document.querySelector('.vhead');
 let lim=bar?bar.getBoundingClientRect().bottom:0;if(vh){const r=vh.getBoundingClientRect();if(r.top<=lim+2)lim=Math.max(lim,r.bottom)}
 const G=parseFloat(getComputedStyle(main).paddingLeft)||0,tight=innerWidth<1280,head=Math.max(lim,M.top)+(ph?8:6),foot=innerHeight-(ph?70:18),x=ph?M.left-3:tight?M.left-4:M.left+28,top=head+btn.offsetHeight+8,Y=y=>top+(foot-top)*(y-view[0])/(view[1]-view[0]);
 btn.style.transform=`translate(${Math.round(ph?0:tight?x-btn.offsetWidth+4:x-btn.offsetWidth/2)}px,${Math.round(head)}px)`;
 // an open list of links lies over the line, and so over its head
 {const h=btn.getBoundingClientRect();btn.classList.toggle('under',[...document.querySelectorAll('#lkg .lkframe')].some(f=>{const q=f.getBoundingClientRect();return q.left<h.right&&q.right>h.left&&q.top<h.bottom&&q.bottom>h.top}))}
 if(!amt){svg.innerHTML='';chip.className='';return}
 let g=`<path class="ln" d="M${x} ${top-8}V${top-8+(foot-top+14)*amt}"/>`;
 const reach=top+(foot-top)*amt,grow=Math.max(0,Math.min(1,amt*1.6-.6)),dash=amt<1?` pathLength="1" stroke-dasharray="${grow.toFixed(3)} 2"`:'';
 // where the names of a row's links reach the line, the years there give way
 const names=ph||tight?[]:[...document.querySelectorAll('#lkg .lkn text')].map(e=>e.getBoundingClientRect()).filter(q=>q.left<x+4&&q.width);
 const st=[1,2,5,10,20,25,50,100,200,250,500].find(s=>(view[1]-view[0])/s<=(foot-top)/(ph?90:52))||1000;
 for(let y=Math.ceil(view[0]/st)*st;y<=view[1];y+=st){const v=y||1,q=Y(v);if(q<top+4||q>foot-4||q>reach||names.some(n=>q>n.top-8&&q<n.bottom+8))continue;g+=tight?`<path class="tk" d="M${x-3} ${q}h6"/><text class="ty" text-anchor="middle" transform="translate(${x-(ph?2.5:5)} ${q}) rotate(-90)" dy="0">${yr(v)}</text>`:`<path class="tk" d="M${x-6} ${q}h6"/><text class="ty" x="${x-10}" y="${q+4}" text-anchor="end">${yr(v)}</text>`}
 const edge=M.left+G-4,one=rows.length===1;let act=hot;
 const at=rows.map(r=>{const b=r.el.getBoundingClientRect();return{t:b.top,b:b.bottom,l:b.left,y:b.top+Math.min(b.height/2,r.el.tagName==='H2'?24:14)}});
 if(one)act=0;else if(ph){act=at.findIndex((a,i)=>i>0&&a.t>lim-10);if(act<0)act=rows.length-1;if(scrollY<30)act=0;if(act===0&&rows.length>1&&!beside(rows[0].el,110,M.right-G))act=1}
 let dim='',lit='';
 rows.forEach((r,i)=>{const a=at[i],on=i===act,in_=a.b>lim&&a.t<innerHeight,y=Math.max(lim+2,Math.min(innerHeight,a.y));let s='';
  for(const k of['h','w']){const d=r[k];if(!d)continue;const p=Y(d[0]),q=Math.min(Y(d[1]),Math.max(p,reach)),m=(p+Y(d[1]))/2,c=(ex,ey)=>`M${ex} ${ey} C${ex+(edge-ex)*.5} ${ey} ${ex+(edge-ex)*.5} ${y} ${edge} ${y}`;
   if(i===0&&!on)continue; // the title covers all of its parts, so it is drawn only when it is pointed at
   const sx=x+(k==='h'?-1:1)*(ph?1.8:3),full=i===hot;
   if(p>reach)continue;if(on){if(!ph&&in_&&!full)s+=`<path class="tie ${k}" style="opacity:.35;stroke-width:1.3"${dash} d="${c(x,m)}"/>`;else if(!ph&&in_){s+=`<path class="fan ${k}" d="M${x} ${p} C${x+(edge-x)*.5} ${p} ${x+(edge-x)*.5} ${y} ${edge} ${y} C${x+(edge-x)*.5} ${y} ${x+(edge-x)*.5} ${q} ${x} ${q}z"/><path class="tie ${k}"${dash} d="${c(x,m)}"/>`}
    s+=`<path class="sp ${k}" d="M${sx} ${p}V${Math.max(q,p+.1)}"/>`}
   else{if(!ph&&in_)s+=`<path class="tie ${k}"${dash} d="${c(x,m)}"/>`;if(m<=reach)s+=`<circle class="${k}" cx="${x}" cy="${m}" r="${ph?2.5:3.5}"/>`}}
  if(on)lit=`<g class="on">${s}</g>`;else dim+=s});
 svg.style.opacity=Math.min(1,amt*3);svg.innerHTML=g+`<g class="rest${act>=0?' back':''}">${dim}</g>`+lit;
 const r=rows[act],a=at[act],show=amt>.75&&r&&(r.ht||r.wt)&&a.t>lim+6&&a.t<innerHeight-60;
 chip.className=show?'on':'';if(show){const t=(r.ht?`<b class="h">Happened ${esc(r.ht)}</b>`:'')+(r.wt?`<b class="w">Written ${esc(r.wt)}</b>`:'');if(t!==seen){seen=t;chip.innerHTML=t}
  // beside the title where there is room, otherwise on the row's upper edge
  let cx=edge+(ph?4:14),cy=a.t-12;chip.classList.remove('two');if(r.el.tagName==='H2'){let q=beside(r.el,chip.offsetWidth,M.right-G);if(!q&&ph){chip.classList.add('two');q=beside(r.el,chip.offsetWidth,M.right-G)}
   if(q){cx=q.x;cy=q.y-chip.offsetHeight/2}else{chip.classList.remove('two');cx=edge+4;cy=a.t-chip.offsetHeight+2}}
  chip.style.transform=`translate(${Math.round(cx)}px,${Math.round(cy)}px)`}
}
let wait=0;const soon=()=>{if(!wait)wait=requestAnimationFrame(()=>{wait=0;paint()})};
document.addEventListener('DOMContentLoaded',()=>{const main=document.getElementById('main');let h='';
 new MutationObserver(m=>{if(!m.some(x=>[...x.addedNodes].some(n=>n.tagName==='H2'||n.id===undefined||n.classList&&n.classList.contains('cmp'))))return soon();collect();travel()}).observe(main,{childList:true});
 new ResizeObserver(soon).observe(main);addEventListener('scroll',soon,{passive:true});addEventListener('resize',soon);
 document.addEventListener('pointermove',e=>{if(e.pointerType&&e.pointerType!=='mouse')return;const M=main.getBoundingClientRect(),b=document.getElementById('rdbar');
  let i=-1;if(e.clientX>=M.left-60&&e.clientX<=M.right&&(!b||e.clientY>b.getBoundingClientRect().bottom))i=rows.findIndex(r=>{const q=r.el.getBoundingClientRect();return e.clientY>=q.top-3&&e.clientY<=q.bottom+3});if(i!==hot){hot=i;soon()}},{passive:true});
 document.addEventListener('focusin',e=>{const i=rows.findIndex(r=>r.el===e.target);if(i>=0){hot=i;soon()}})});
})();
