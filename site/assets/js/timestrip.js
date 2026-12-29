/* The timeline, at every level of the reading view (trial).

   Above the chapter: two upright lines of years, the earliest year at the top. On the left line stands the time when each
   part happened, on the right line the time when it was written; every mark carries its name and its years, and a line joins
   the two marks of one part. Selecting a name opens that part, whose own years then fill the whole height (where a
   book's chapters are dated, the lines break before its writing so that the chapters have room):
     all of Scripture, a testament, a collection   one mark on each line for each part
     a book                                        its dated events (or chapters) and its recorded dates of writing
   The chapter and below: one level line of years under the name, with a mark that follows the verse being read and a mark
   for the writing of the book.

   All dates come from data/books.json (timeline.then, timeline.written) except WHEN. A mark for
   several years stands at their middle. Of the recorded dates of writing the reader chooses the earliest or the latest.

   WHEN dates the events of 1 Kings from each verse onward: [first verse, earliest year, latest year, what happens]. The
   years are BC and follow Thiele's chronology of the kings, one of the two positions recorded for the book. Where the text
   gives no year, the mark spans the reign or period in which the text places the event. No other book has such dates yet. */
(function(){
const WHEN={'1Kgs':[
 ['1.1',971,970,'David’s last days'],
 ['2.12',970,967,'Solomon takes the throne'],
 ['3.1',970,966,'Solomon’s early reign'],
 ['6.1',966,966,'The temple is begun'],
 ['6.2',966,959,'The temple is built'],
 ['6.38',959,959,'The temple is finished'],
 ['7.1',959,946,'Solomon builds his palace'],
 ['7.13',966,959,'The temple is furnished'],
 ['8.1',959,958,'The temple is dedicated'],
 ['9.1',946,946,'Temple and palace are finished'],
 ['9.15',966,946,'Solomon’s building works'],
 ['9.24',946,931,'Solomon’s wealth and fame'],
 ['11.1',946,931,'Solomon turns away'],
 ['11.14',1010,931,'Solomon’s adversaries, from David’s days on'],
 ['11.26',946,931,'Jeroboam rebels'],
 ['11.41',931,931,'Solomon dies'],
 ['12.1',931,931,'The kingdom divides'],
 ['12.25',931,910,'Jeroboam reigns in Israel'],
 ['13.1',931,910,'The man of God at Bethel'],
 ['14.1',931,910,'Ahijah’s word against Jeroboam'],
 ['14.19',910,910,'Jeroboam dies'],
 ['14.21',931,913,'Rehoboam reigns in Judah'],
 ['14.25',926,925,'Shishak comes against Jerusalem'],
 ['14.29',913,913,'Rehoboam dies'],
 ['15.1',913,911,'Abijam reigns in Judah'],
 ['15.9',911,870,'Asa reigns in Judah'],
 ['15.16',909,886,'Asa and Baasha at war'],
 ['15.23',870,870,'Asa dies'],
 ['15.25',910,909,'Nadab reigns in Israel'],
 ['15.33',909,886,'Baasha reigns in Israel'],
 ['16.8',886,885,'Elah reigns in Israel'],
 ['16.15',885,885,'Zimri reigns seven days'],
 ['16.21',885,880,'Israel divides between Tibni and Omri'],
 ['16.23',885,874,'Omri reigns in Israel'],
 ['16.29',874,853,'Ahab reigns in Israel'],
 ['17.1',874,853,'Elijah in the days of Ahab'],
 ['20.1',874,856,'Ahab’s wars with Aram'],
 ['21.1',874,853,'Naboth’s vineyard'],
 ['22.1',853,853,'Ahab falls at Ramoth-gilead'],
 ['22.41',870,848,'Jehoshaphat reigns in Judah'],
 ['22.52',853,852,'Ahaziah reigns in Israel']].map(x=>[x[0],-x[1],-x[2],x[3]])};
const ERAS=[
 ['Before the kings',-9999,-1050],['One kingdom',-1050,-931],['Two kingdoms',-931,-722],['Judah alone',-722,-586],['Exile in Babylon',-586,-538],['Persian rule',-538,-332],['Greek rule',-332,-63],['Roman rule',-63,9999]];
const ERAS_NT=[['Life of Jesus',-6,33],['The apostles',33,70],['After the fall of Jerusalem',70,9999]];
const yr=y=>y<0?-y+' BC':'AD '+y;
const years=(a,b)=>a==null&&b==null?'no date recorded':a==null?'by '+yr(b):b==null?'from '+yr(a):a===b?yr(a):a<0&&b<0?`${-a}–${-b} BC`:a>0?`AD ${a}–${b}`:`${yr(a)}–${yr(b)}`;
const tl=b=>(BOOKS[b]||{}).timeline||{};
const dates=(b,f)=>((tl(b)[f]||{}).positions||[]).map(p=>({a:p.from,b:p.to,label:p.label||''}));
const known=p=>p.a!=null||p.b!=null;
const shortLabel=t=>{t=t.split(/ \(|; |: /)[0].trim();return t[0].toUpperCase()+t.slice(1)};
const num=k=>{const[c,v]=k.split('.').map(Number);return c*1000+v};
function chapters(b){const W=WHEN[b],out=[];if(!W)return out;const o=BK[b];
 for(const c of Object.keys(o.ch)){const n=+c,L=W.filter((x,i)=>{const s=num(x[0]),e=W[i+1]?num(W[i+1][0]):1e9;return s<(n+1)*1000&&e>n*1000+1});if(L.length){const x=L.find(x=>num(x[0])>=n*1000)||L[0];const z=out[out.length-1];if(z&&z.what===x[3])z.to=c;else out.push({c,to:c,what:x[3],a:x[1],b:x[2]})}}return out}
const mid=p=>p.a==null?p.b:p.b==null?p.a:(p.a+p.b)/2;
// the years a book covers: the recorded whole where both ends are known, otherwise what its recorded dates reach
function covers(b){const t=tl(b).then||{},ps=dates(b,'then').filter(known);if(t.from!=null&&t.to!=null)return{a:t.from,b:t.to};if(!ps.length)return null;
 const lo=Math.min(...ps.map(p=>p.a==null?p.b:p.a)),hi=Math.max(...ps.map(p=>p.b==null?p.a:p.b));return{a:ps.some(p=>p.a==null)||t.from==null&&t.to!=null?null:lo,b:hi,lo}}
// the earliest or the latest year recorded for the writing, as {a,b} with one end empty for "from" and "by". For the latest,
// a range that only encloses a narrower recorded date is passed over, and so is a bare "by" where anything closer is recorded.
function written(b,late){let ps=dates(b,'written').filter(known);if(!ps.length)return null;const two=p=>p.a!=null&&p.b!=null;
 if(!late){const v=p=>p.a==null?p.b:p.a,p=ps.sort((p,q)=>v(p)-v(q))[0];return p.a==null?{a:null,b:p.b}:two(p)?{a:p.a,b:p.a}:{a:p.a,b:null}}
 ps=ps.filter(p=>!two(p)||!ps.some(q=>two(q)&&q.a>=p.a&&q.b<=p.b&&q.b-q.a<p.b-p.a));const c=ps.filter(p=>p.a!=null);if(c.length)ps=c;
 const v=p=>p.b==null?p.a+.5:p.b,p=ps.sort((p,q)=>v(q)-v(p))[0];return p.b==null?{a:p.a,b:null}:two(p)?{a:p.b,b:p.b}:{a:null,b:p.b}}
// several books together: from the first to the last of their dates
function whole(ps){ps=ps.filter(Boolean);if(!ps.length)return null;const lo=ps.map(p=>p.a==null?(p.lo==null?p.b:p.lo):p.a),hi=ps.map(p=>p.b==null?p.a:p.b);return{a:Math.min(...lo),b:Math.max(...hi)}}
const place=p=>p.a==null&&p.lo!=null?(p.lo+p.b)/2:mid(p);

let late=false;try{late=localStorage.getItem('tlLate')==='1'}catch(_){}
const list=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];

/* the levels above the chapter */
function model(u){ // {l: marks on the happened line, r: marks on the written line, join, none: what has no date}
 const all=[],none=[];let l=[],r=[];
 if(u.t==='book'){const C=chapters(u.b);
  l=C.length?C.map(c=>({p:c,name:c.what,sub:title(U.ch(u.b,c.c))+(c.to===c.c?'':'–'+c.to),h:'H:'+u.b+'.'+c.c})):dates(u.b,'then').map(p=>({p,name:shortLabel(p.label),tip:p.label}));
  r=dates(u.b,'written').map(p=>({p,name:shortLabel(p.label),tip:p.label}));
  const no=(L,t)=>{const x=L.filter(m=>!known(m.p));if(x.length)none.push(t+': '+x.map(m=>m.name).join('; ')+'.')};no(l,'Setting without a date');no(r,'Writing without a date');
  l=l.filter(m=>known(m.p));r=r.filter(m=>known(m.p));return{l,r,none,all:[...l,...r].map(m=>place(m.p)),cut:C.length>0&&r.length>0}}
 const ks=u.t==='all'?TESTS.flatMap(t=>t[2].map(U.corp)):kids(u),bs=k=>k.t==='corp'?GB(k.k):[k.b],one=ps=>ps.length===1?ps[0]:whole(ps),nh=[],nw=[];
 for(const k of ks){const B=bs(k),h=one(B.map(covers)),w=[false,true].map(z=>one(B.map(b=>written(b,z)))),m={name:title(k),h:k.h};
  if(h){l.push({...m,p:h});all.push(place(h))}else nh.push(m.name);if(w[0]){r.push({...m,p:w[+late]});all.push(...w.map(place))}else nw.push(m.name)}
 if(nh.length)none.push('No date is recorded for the events of '+list(nh)+'.');if(nw.length)none.push('No date is recorded for the writing of '+list(nw)+'.');
 return{l,r,none,all,join:true,choice:true}}
// labels keep their order and at least their own height, each as near its mark as the others allow
function spread(ms,H){ms.sort((a,b)=>a.y-b.y);const G=[];for(const m of ms){let g={ms:[m],h:m.ht,y:m.y-m.ht/2};G.push(g);
  while(G.length>1){const q=G[G.length-2];g=G[G.length-1];if(q.y+q.h<=g.y)break;const n=q.ms.length+g.ms.length;const y=(q.y*q.ms.length+(g.y-q.h)*g.ms.length)/n;q.ms.push(...g.ms);q.h+=g.h;q.y=y;G.pop()}
  }for(const g of G)g.y=Math.max(0,Math.min(H-g.h,g.y));
 let y=0;for(const g of G){y=Math.max(y,g.y);for(const m of g.ms){m.ly=y+m.ht/2;y+=m.ht}}
 y=H;for(const m of [...ms].reverse()){if(m.ly+m.ht/2>y)m.ly=y-m.ht/2;y=m.ly-m.ht/2}}
function draw2(d){
 const u=d.u,M=model(u);if(!M.all.length){d.remove();return}
 const W=d.clientWidth,small=W<560,xl=Math.round(W*(small?.35:.37)),xr=W-xl,off=small?14:30,top=46,lw=xl-off-6;
 const ext=v=>{let a=Math.min(...v),b=Math.max(...v);const pad=Math.max(4,(b-a)*.06);return[a-pad,b+pad]};
 const D=M.cut?[ext(M.l.map(m=>place(m.p))),ext(M.r.map(m=>place(m.p)))]:[ext(M.all)],lo=D[0][0],hi=D[D.length-1][1];
 const cell=(m,i,s)=>`<${m.h?'button type="button" data-h="'+esc(m.h)+'"':'div'} class="tv-m ${s}" data-n="${esc(m.name)}" title="${esc(m.tip||m.name)}" style="width:${lw}px"><b>${esc(m.name)}</b><small>${m.sub?esc(m.sub)+', ':''}${esc(years(m.p.a,m.p.b))}</small></${m.h?'button':'div'}>`;
 d.innerHTML=`<div class="tv-h" style="height:${top}px"><strong class="h" style="left:0;width:${xl+4}px">When it happened</strong><strong class="w" style="right:0;width:${xl+4}px">When it was written</strong></div>${M.choice?`<div class="tv-c" role="group" aria-label="Which recorded date of writing"><button type="button" data-late="0" aria-pressed="${!late}">Earliest date recorded</button><button type="button" data-late="1" aria-pressed="${late}">Latest date recorded</button></div>`:''}<div class="tv">${M.l.map((m,i)=>cell(m,i,'h')).join('')}${M.r.map((m,i)=>cell(m,i,'w')).join('')}</div>${M.join?'<p class="tv-n">A name with several years stands at their middle.</p>':''}${M.none.map(t=>`<p class="tv-n">${esc(t)}</p>`).join('')}`;
 const tv=d.querySelector('.tv'),el=[...tv.children],all=[...M.l,...M.r];all.forEach((m,i)=>{m.el=el[i];m.ht=el[i].offsetHeight+(small?6:8)});
 const sum=L=>L.reduce((a,m)=>a+m.ht,0),H=Math.max(small?420:460,sum(M.l),sum(M.r))+30,B=M.cut?[[12,H*.74],[H*.74+26,H-12]]:[[12,H-12]],Y=y=>{const i=M.cut&&y>D[0][1]?1:0,d=D[i],b=B[i];return i&&y<d[0]?b[0]-13:b[0]+(b[1]-b[0])*(y-d[0])/(d[1]-d[0])};
 tv.style.height=H+'px';all.forEach(m=>m.y=Y(place(m.p)));spread(M.l,H);spread(M.r,H);all.forEach(m=>m.el.style.top=m.ly-m.el.offsetHeight/2+'px');
 // the years and the periods of the history between the two lines
 const E=(lo>-60?ERAS_NT:ERAS).filter(e=>e[2]>lo&&e[1]<hi);let g='',t='';const used=[];
 E.forEach((e,i)=>{const a=Math.max(0,Y(e[1])),b=Math.min(H,Y(e[2]));if(i%2)g+=`<rect class="era" x="${xl}" y="${a}" width="${xr-xl}" height="${b-a}"/>`;
  const need=small&&e[0].length>12?e[0].length>20?44:30:16;if(b-a>=need)t+=`<span class="tv-e" style="left:${xl+(small?50:64)}px;width:${xr-xl-(small?54:76)}px;top:${(a+b)/2}px">${e[0]}</span>`});
 D.forEach((d,i)=>{const st=[1,2,5,10,20,25,50,100,200,250,500].find(s=>(d[1]-d[0])/s<=(B[i][1]-B[i][0])/44)||1000;
 for(let y=Math.ceil(d[0]/st)*st;y<=d[1];y+=st){const v=y||1,q=Y(v);g+=`<path class="tick" d="M${xl} ${q}h7M${xr} ${q}h-7"/>`;t+=`<span class="tv-y" style="left:${xl+10}px;top:${q}px">${yr(v)}</span>`}});
 let j='';if(M.join)for(const a of M.l){const b=M.r.find(m=>m.name===a.name);if(b)j+=`<path class="join" data-n="${esc(a.name)}" d="M${xl} ${a.y}L${xr} ${b.y}"/>`}
 const side=(L,x,s,c)=>L.map(m=>{const e=x+s*off,A=Y(m.p.a==null?(m.p.lo==null?m.p.b:m.p.lo):m.p.a),B=Y(m.p.b==null?m.p.a:m.p.b);return`<path class="lead ${c}" data-n="${esc(m.name)}" d="M${x} ${m.y}L${e} ${m.ly}"/><path class="spn ${c}" data-n="${esc(m.name)}" d="M${x} ${Math.max(0,A)}V${Math.min(H,B)}"/><circle class="${c}" data-n="${esc(m.name)}" cx="${x}" cy="${m.y}" r="6"/>`}).join('');
 tv.insertAdjacentHTML('afterbegin',`<svg width="${W}" height="${H}" aria-hidden="true">${g}${j}<path class="ln h" d="M${xl} 0V${H}"/><path class="ln w" d="M${xr} 0V${H}"/>${M.cut?[xl,xr].map(x=>`<path class="cutb" d="M${x-9} ${B[0][1]+16}l18 -8v10l-18 8z"/><path class="cutl" d="M${x-9} ${B[0][1]+16}l18 -8M${x-9} ${B[0][1]+26}l18 -8"/>`).join(''):''}${side(M.l,xl,-1,'h')}${side(M.r,xr,1,'w')}</svg>${t}`);
 d.w=W}
function light(d,n){d.classList.toggle('lit',n!=null);d.querySelectorAll('[data-n]').forEach(e=>e.classList.toggle('on',n!=null&&e.dataset.n===n))}
function panel(u){const d=document.createElement('section');d.id='tlpanel';d.setAttribute('aria-label','Timeline: when it happened and when it was written');d.u=u;
 d.addEventListener('click',e=>{const c=e.target.closest('[data-late]');if(!c)return;late=c.dataset.late==='1';try{localStorage.setItem('tlLate',late?'1':'0')}catch(_){}draw2(d);const f=d.querySelector(`[data-late="${+late}"]`);if(f)f.focus({preventScroll:true})});
 const over=e=>{const m=e.target.closest('[data-n]');light(d,m?m.dataset.n:null)};d.addEventListener('pointerover',over);d.addEventListener('pointerleave',()=>light(d,null));d.addEventListener('focusin',over);
 return d}

/* the chapter and below: one line of years */
let box=null,now=null,bk=null,dom=null;
function build(bar){box=document.createElement('div');box.id='tstrip';box.setAttribute('role','group');box.setAttribute('aria-label','When these events happened and when the book was written');bar.append(box)}
function setBook(b){bk=b;now=null;const C=covers(b),w=[written(b,false),written(b,true)].filter(Boolean),v=[...(WHEN[b]||[]).flatMap(x=>[x[1],x[2]]),...(C?[C.a==null?C.lo:C.a,C.b]:[]),...w.flatMap(p=>[p.a,p.b])].filter(y=>y!=null);
 if(!v.length){dom=null;return}const lo=Math.min(...v),hi=Math.max(...v),pad=Math.max(3,(hi-lo)*.05);dom=[lo-pad,hi+pad]}
function draw(){
 const W=box.clientWidth,[,a,b,what]=now,e1=written(bk,false),e2=written(bk,true),name=bname(bk),dated=!!WHEN[bk];
 if(!dom){box.innerHTML=`<span class="s-h">No date is recorded for ${esc(name)}</span>`;return}
 const X=y=>8+(W-16)*(y-dom[0])/(dom[1]-dom[0]),y=34;let g='',t='';
 const p=a==null?b:a,q=b==null?a:b,hx=p==null?null:(X(p)+X(q))/2;
 const has=e1&&(e1.a!=null||e1.b!=null),w1=has?(e1.a==null?e1.b:e1.a):null,w2=has?(e2.b==null?e2.a:e2.b):null,wx=has?(X(w1)+X(w2))/2:null;
 const st=[5,10,20,25,50,100,200,250,500].find(s=>(dom[1]-dom[0])/s<=W/90)||1000;
 for(let v=Math.ceil(dom[0]/st)*st;v<=dom[1];v+=st){const z=v||1,x=X(z);if(x<24||x>W-24)continue;g+=`<path class="tick" d="M${x} ${y}v7"/>`;if(wx==null||Math.abs(x-wx)>28)t+=`<span class="tv-y" style="left:${x}px;top:${y+16}px">${yr(z)}</span>`}
 const C=covers(bk);if(dated&&C)g+=`<path class="bk" d="M${X(C.a)} ${y-3}H${X(C.b)}"/>`;
 const seg=(x1,x2,yy,c)=>`<path class="spn ${c}" d="M${x1} ${yy}H${x2}"/>`+(x2-x1<12?`<circle class="${c}" cx="${(x1+x2)/2}" cy="${yy}" r="7"/>`:`<circle class="${c}" cx="${x1}" cy="${yy}" r="5"/><circle class="${c}" cx="${x2}" cy="${yy}" r="5"/>`);
 if(has)g+=`<path class="stem w" d="M${wx} ${y+3}V${y+24}"/>`+seg(X(w1),X(w2),y+(hx!=null&&X(q)>X(w1)-12?4:0),'w');
 if(hx!=null)g+=`<path class="stem h" d="M${hx} ${y}V22"/>`+seg(X(p),X(q),y-(has&&X(q)>X(w1)-12?4:0),'h');
 const wt=!has?`No date is recorded for the writing of ${name}`:`${name} written `+(w1===w2?years(e1.a,e1.b):`${e1.a==null?'by':'between'} ${yr(w1)} ${e1.a==null?'or as late as':'and'} ${yr(w2)}`);
 box.innerHTML=`<svg width="${W}" height="${box.clientHeight}" aria-hidden="true"><path class="ln" d="M0 ${y}H${W}"/>${g}</svg>${t}<span class="s-h">${esc(hx==null?`No date is recorded for the events of ${name}`:dated?`${what}, ${years(a,b)}`:`Events of ${name}, ${years(a,b)}`)}</span><span class="s-w">${esc(wt)}</span>`;
 for(const[c,x]of[['.s-h',hx],['.s-w',wx]]){const s=box.querySelector(c),n=s.offsetWidth;s.style.left=Math.max(0,Math.min(W-n,(x==null?0:x)-n/2))+'px'}
}
function follow(){
 if(!box||box.hidden)return;const L=WHEN[bk],C=covers(bk);let w=now;
 if(!L)w=now||['',C?C.a:null,C?C.b:null,''];
 else{const v=[...document.querySelectorAll('#main .vl[data-k]')];if(!v.length)return;
  const h=document.querySelector('.vhead'),line=Math.max(box.getBoundingClientRect().bottom,h?h.getBoundingClientRect().bottom:0)+30,end=scrollY>0&&innerHeight+scrollY>=document.documentElement.scrollHeight-4,
  e=!end&&v.find(e=>e.getBoundingClientRect().bottom>line)||v[v.length-1],n=num(e.dataset.k);w=L.filter(x=>num(x[0])<=n).pop()||L[0]}
 if(w!==now){now=w;draw()}
}
function sync(){
 const bar=document.getElementById('rdbar'),main=document.getElementById('main');if(!bar||!cur||!main.querySelector('h2')||main.querySelector('#tlpanel'))return;
 const low=['ch','sec','pas'].includes(cur.t);
 if(low&&!box)build(bar);
 if(box)box.hidden=!low;bar.classList.toggle('ts',low);
 document.documentElement.style.setProperty('--vtop',(parseFloat(bar.style.top)||0)+bar.offsetHeight-1+'px');
 if(low){if(bk!==cur.b)setBook(cur.b);now=null;follow()}
 else if(cur.t!=='cmp'){const d=panel(cur),parts=cur.t==='book'&&main.querySelector('.kh');if(parts)parts.before(d);else main.querySelector('h2').after(d);draw2(d);RO.disconnect();if(d.isConnected)RO.observe(d)}
}
const RO=new ResizeObserver(e=>{const d=e[0].target;if(d.isConnected&&d.clientWidth!==d.w)draw2(d)});
let wait=0;const soon=()=>{if(!wait)wait=requestAnimationFrame(()=>{wait=0;follow()})};
document.addEventListener('DOMContentLoaded',()=>{new MutationObserver(sync).observe(document.getElementById('main'),{childList:true});addEventListener('scroll',soon,{passive:true});
 const again=()=>{if(box&&!box.hidden&&now)draw()};addEventListener('resize',again);
 if(document.fonts)document.fonts.addEventListener('loadingdone',()=>{again();const d=document.getElementById('tlpanel');if(d)draw2(d)})});
})();
