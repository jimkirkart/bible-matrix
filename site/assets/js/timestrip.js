/* The timeline, at every level of the reading view (trial). One picture repeats: blue marks for when it happened, gold marks
   for when it was written, one scale of years, and the periods of the history named across the top. Each level stretches
   its own years across the whole width, so the resolution grows on the way down:
     all of Scripture, a testament, a collection   one line for each part; selecting a line opens it
     a book                                        one line for each date recorded for it, and one for each dated chapter
     a chapter, section or passage                 a strip that stays under the name and follows the verse being read

   All dates come from data/books.json (timeline.then, timeline.written) except WHEN. A mark with both ends known is a block,
   paler the wider it is; a mark with one end known is a line that fades toward the unknown end. Nothing is drawn where no
   date is recorded.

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
 ['Before the kings',-9999,-1050],['One kingdom',-1050,-931],['Two kingdoms',-931,-722],['Judah alone',-722,-586],['Exile',-586,-538],['Persian rule',-538,-332],['Greek rule',-332,-63],['Roman rule',-63,9999]];
const ERAS_NT=[['Life of Jesus',-6,33],['The apostles',33,70],['After the fall of Jerusalem',70,9999]];
const yr=y=>y<0?-y+' BC':'AD '+y;
const years=(a,b)=>a==null&&b==null?'no date recorded':a==null?'by '+yr(b):b==null?'from '+yr(a):a===b?yr(a):a<0&&b<0?`${-a}–${-b} BC`:a>0?`AD ${a}–${b}`:`${yr(a)}–${yr(b)}`;
const gapOf=(p,q)=>q-p-(p<0&&q>0?1:0); // there is no year 0
const tl=b=>(BOOKS[b]||{}).timeline||{};
const dates=(b,f)=>((tl(b)[f]||{}).positions||[]).map(p=>({a:p.from,b:p.to,label:p.label||''}));
const known=p=>p.a!=null||p.b!=null;
const shortLabel=t=>{t=t.split(/ \(|; |: /)[0].trim();return t[0].toUpperCase()+t.slice(1)};
// the years a book covers: the recorded whole where both ends are known, otherwise what its recorded dates reach
function covers(b){const t=tl(b).then||{},ps=dates(b,'then').filter(known);if(t.from!=null&&t.to!=null)return[{a:t.from,b:t.to}];if(!ps.length)return[];
 const lo=ps.map(p=>p.a==null?p.b:p.a),hi=ps.map(p=>p.b==null?p.a:p.b);return[{a:ps.some(p=>p.a==null)||t.from==null&&t.to!=null?null:Math.min(...lo),b:Math.max(...hi),lo:Math.min(...lo)}]}
function chapters(b){const W=WHEN[b],out=[];if(!W)return out;const o=BK[b];
 for(const c of Object.keys(o.ch)){const n=+c,L=W.filter((x,i)=>{const s=num(x[0]),e=W[i+1]?num(W[i+1][0]):1e9;return s<(n+1)*1000&&e>n*1000+1});if(L.length)out.push({c,what:(L.find(x=>num(x[0])>=n*1000)||L[0])[3],a:Math.min(...L.map(x=>x[1])),b:Math.max(...L.map(x=>x[2]))})}return out}
const num=k=>{const[c,v]=k.split('.').map(Number);return c*1000+v};
function domain(ps){let lo=1e9,hi=-1e9;for(const p of ps){const two=p.a!=null&&p.b!=null;for(const y of two?[p.a,p.b]:p.lo!=null?[p.lo,p.b]:[]){lo=Math.min(lo,y);hi=Math.max(hi,y)}}
 if(lo>hi)for(const p of ps)for(const y of[p.a,p.b])if(y!=null){lo=Math.min(lo,y);hi=Math.max(hi,y)}
 if(lo>hi)return null;
 // a single known end widens the scale only where it lies near; farther off, its line runs off the edge
 const far=(hi-lo)*.35,L=lo,R=hi;for(const p of ps)if((p.a==null)!==(p.b==null)&&p.lo==null){const y=p.a==null?p.b:p.a;if(y<L&&L-y<=far)lo=Math.min(lo,y);if(y>R&&y-R<=far)hi=Math.max(hi,y)}
 const pad=Math.max(3,(hi-lo)*.04);return[lo-pad,hi+pad]}
const scale=D=>y=>Math.max(0,Math.min(100,100*(y-D[0])/(D[1]-D[0])));
function mark(p,cls,x,D){
 if(p.a==null&&p.b==null)return'';const t=` title="${cls==='h'?'Happened':'Written'} ${esc(years(p.a,p.b))}${p.label?': '+esc(p.label):''}"`;
 if(p.a==null&&p.lo!=null)return mark({a:p.lo,b:p.b},cls,x,D)+`<i class="${cls} to" style="left:calc(${x(p.lo)}% - 40px)"></i>`;
 if(p.a==null)return p.b<D[0]?'':`<i class="${cls} to${p.b>D[1]?' off':''}"${t} style="left:calc(${x(p.b)}% - 40px)"></i>`;
 if(p.b==null)return p.a>D[1]?'':`<i class="${cls} from"${t} style="left:${x(p.a)}%"></i>`;
 const w=x(p.b)-x(p.a),o=cls==='w'?Math.max(.22,Math.min(.9,.9*Math.sqrt(5/Math.max(w,.1)))):1;
 return`<i class="${cls}"${t} style="left:${x(p.a)}%;width:${w}%;opacity:${o.toFixed(2)}"></i>`}
function eras(D,x){return(D[0]>-60?ERAS_NT:ERAS).filter(e=>e[2]>D[0]&&e[1]<D[1]).map(e=>{const l=x(e[1]),w=x(e[2])-l;return`<span class="era" title="${esc(e[0])}${e[1]>-9999&&e[2]<9999?', '+years(e[1],e[2]):''}" style="left:${l}%;width:${w}%"><u>${e[0]}</u></span>`}).join('')}
function ticks(D,x){const r=D[1]-D[0],st=[5,10,20,25,50,100,200,250,500].find(s=>r/s<=7)||1000;let h='';for(let y=Math.ceil(D[0]/st)*st;y<=D[1];y+=st){const v=y===0?1:y,l=x(v);if(l>5&&l<94)h+=`<span class="tk" style="left:${l}%">${yr(v)}</span>`}return h}
// eras whose name does not fit keep the name in their title
const fit=e=>e.querySelectorAll('.era').forEach(s=>{const u=s.firstChild;u.style.visibility='';u.style.visibility=Math.max(u.offsetWidth,u.scrollWidth)>s.clientWidth||u.offsetHeight>s.clientHeight+1?'hidden':''});

/* the levels above the chapter: a table of lines */
const row=(name,h,l,x,D,none)=>`<${h?`button type="button" data-h="${esc(h)}"`:'div'} class="tl-row"><span class="nm">${name}</span><span class="tr">${l.map(([c,ps])=>ps.map(p=>mark(p,c,x,D)).join('')).join('')}${none?`<em>${none}</em>`:''}</span></${h?'button':'div'}>`;
const head=(D,x)=>`<div class="tl-row tl-head"><span class="nm"></span><span class="tr">${eras(D,x)}${ticks(D,x)}</span></div>`;
const KEY='<p class="tl-key"><span><i class="h"></i>When it happened</span><span><i class="w"></i>When it was written, a mark for each recorded date</span><span><i class="w to"></i>No later than</span><span><i class="w from"></i>No earlier than</span></p>';
function panel(u){
 let h='';
 if(u.t==='book'){
  const ch=chapters(u.b);
  if(ch.length){const D=domain(ch),x=scale(D);h+=`<h3>When each chapter happened</h3><div class="tl one">${head(D,x)}${ch.map(c=>row(`${esc(title(U.ch(u.b,c.c)))}<small>${esc(c.what)}</small>`,'H:'+u.b+'.'+c.c,[['h',[c]]],x,D)).join('')}</div>`}
  const T=dates(u.b,'then'),W=dates(u.b,'written'),D=domain([...T,...W]);
  if(D){const x=scale(D),ln=(ps,c)=>ps.map(p=>row(`<span class="lb" title="${esc(p.label)}">${esc(shortLabel(p.label))}</span><small>${esc(years(p.a,p.b))}</small>`,'',[[c,[p]]],x,D)).join('');
   h+=`<div class="tl one bk">${head(D,x)}${T.length?`<h3 class="h">When it happened</h3>${ln(T,'h')}`:''}${W.length?`<h3 class="w">When it was written: the recorded dates</h3>${ln(W,'w')}`:''}</div>`}
  return h}
 const groups=u.t==='all'?TESTS.map(t=>[t[1],'T:'+t[0],t[2].map(U.corp)]):[['','',kids(u)]];
 const bs=k=>k.t==='corp'?GB(k.k):[k.b],all=groups.flatMap(g=>g[2]).flatMap(bs),D=domain(all.flatMap(b=>[...covers(b),...dates(b,'written')]));if(!D)return'';const x=scale(D);
 h=KEY+`<div class="tl">${head(D,x)}`;
 for(const[g,gh,ks]of groups){if(g)h+=`<button type="button" class="tl-g" data-h="${gh}">${esc(g)}</button>`;
  for(const k of ks){const B=bs(k),H=B.flatMap(covers),W=B.flatMap(b=>dates(b,'written'));h+=row(esc(title(k)),k.h,[['h',H],['w',W]],x,D,H.length?'':'no date recorded for the events')}}
 return h+'</div>'}

/* the chapter and below: the strip */
let box=null,now=null,pick=-1,bk=null,X=null,DOM=null,CUT=null;
const $=s=>box.querySelector(s);
function build(bar){box=document.createElement('div');box.id='tstrip';box.setAttribute('role','group');box.setAttribute('aria-label','When these events happened and when the book was written');bar.append(box);
 box.addEventListener('change',e=>{pick=+e.target.value;draw()})}
function setBook(b){
 bk=b;pick=-1;now=null;const W=dates(b,'written'),C=covers(b)[0],dated=WHEN[b];
 // where the passages are dated, the scale is the book's own years and the writing stands past a break at the right
 CUT=dated?74:null;DOM=dated?domain(dated.map(x=>({a:x[1],b:x[2]}))):domain([...(C?[C]:[]),...W]);
 if(!DOM){box.innerHTML='<div class="t-ev"><b>Happened</b> <strong>no date recorded</strong></div><div class="t-wr"><b>Written</b> <strong>no date recorded</strong></div>';return}
 const s=scale(DOM);X=CUT?y=>s(y)*CUT/100:s;
 box.innerHTML=`<div class="t-ev"><b>Happened</b> <strong></strong><span></span></div>
 <div class="t-map">${C?`<i class="book" title="${esc(bname(b))} covers ${esc(years(C.a,C.b))}"></i>`:''}<i class="p-ev"></i>${eras(DOM,X)}${CUT?'<span class="era cut"><u></u></span>':''}<i class="gap"><em></em></i><span class="wrs"></span></div>
 <div class="t-wr"><b>Written</b> <strong></strong><span>${W.length?`<select aria-label="Recorded dates of writing">${W.length>1?`<option value="-1">all recorded dates (${W.length})</option>`:''}${W.map((w,i)=>`<option value="${i}">${esc(shortLabel(w.label))}, ${esc(years(w.a,w.b))}</option>`).join('')}</select>`:''}</span></div>`;
 if(C){const lo=C.a==null?C.lo:C.a,e=$('.book');e.style.left=X(lo)+'%';e.style.width=X(C.b)-X(lo)+'%'}
}
function later(a,b,ps){ // from the events to the writing, in words
 ps=ps.filter(known);if(a==null&&b==null||!ps.length)return'';if(a==null)a=b;if(b==null)b=a;
 const fr=ps.filter(p=>p.a!=null).map(p=>p.a),lo=fr.length===ps.length?gapOf(b,Math.min(...fr)):null,to=ps.filter(p=>p.b!=null).map(p=>p.b),hi=to.length===ps.length?gapOf(a,Math.max(...to)):null;
 if(Math.min(...ps.map(p=>p.a==null?p.b:p.a))<=b)return''; // the writing may fall within the events
 if(lo!=null&&lo>0)return hi==null?`${lo}+ years later`:hi===lo?`${lo} years later`:`${lo}–${hi} years later`;
 return hi!=null&&hi>0?`up to ${hi} years later`:''}
function draw(){
 if(!DOM)return;const[,a,b,what]=now,W=dates(bk,'written'),S=pick<0?W:[W[pick]],K=S.filter(known);
 $('.t-ev strong').textContent=years(a,b);$('.t-ev span').textContent=what;
 const lo=K.length&&K.every(p=>p.a!=null)?Math.min(...K.map(p=>p.a)):null,hi=K.length&&K.every(p=>p.b!=null)?Math.max(...K.map(p=>p.b)):null;
 const ends=K.flatMap(p=>[p.a,p.b]).filter(y=>y!=null),when=lo==null&&hi==null&&ends.length?years(Math.min(...ends),Math.max(...ends)):years(lo,hi);
 $('.t-wr strong').textContent=when;
 const e=$('.p-ev'),p=a==null?b:a,q=b==null?a:b;e.hidden=p==null;if(p!=null){e.style.left=X(p)+'%';e.style.width=X(q)-X(p)+'%'}
 const txt=later(a,b,S),fr=K.map(p=>p.a==null?p.b:p.a),end=CUT?CUT+4:fr.length?X(Math.min(...fr)):0,g=$('.gap'),len=q==null?0:end-X(q);
 g.hidden=!(txt&&len>1);if(!g.hidden){g.style.left=X(q)+'%';g.style.width=len+'%'}
 $('.gap em').textContent=txt;$('.gap em').hidden=len/100*$('.t-map').clientWidth<$('.gap em').scrollWidth+24&&!g.hidden;
 if(CUT){$('.cut u').textContent=when;$('.wrs').innerHTML=`<i class="w" style="left:${CUT+4}%;right:0"></i>`}
 else $('.wrs').innerHTML=S.map(p=>mark(p,'w',X,DOM)).join('');
 const over=(l,r)=>p!=null&&(p===q?p>=l&&p<r:p<r&&q>l),L=(DOM[0]>-60?ERAS_NT:ERAS).filter(e=>e[2]>DOM[0]&&e[1]<DOM[1]);
 box.querySelectorAll('.era:not(.cut)').forEach((el,i)=>el.classList.toggle('ev',over(L[i][1],L[i][2])));fit(box)
}
function follow(){
 if(!box||box.hidden)return;const W=WHEN[bk],C=covers(bk)[0];let w=now;
 if(!W)w=now||['',C?C.a:null,C?C.b:null,'the book as a whole'];
 else{const v=[...document.querySelectorAll('#main .vl[data-k]')];if(!v.length)return;
  const h=document.querySelector('.vhead'),line=Math.max(box.getBoundingClientRect().bottom,h?h.getBoundingClientRect().bottom:0)+30,end=scrollY>0&&innerHeight+scrollY>=document.documentElement.scrollHeight-4,
  e=!end&&v.find(e=>e.getBoundingClientRect().bottom>line)||v[v.length-1],n=num(e.dataset.k);w=W.filter(x=>num(x[0])<=n).pop()||W[0]}
 if(w!==now){now=w;draw()}
}
function sync(){
 const bar=document.getElementById('rdbar'),main=document.getElementById('main');if(!bar||!cur||!main.querySelector('h2')||main.querySelector('#tlpanel'))return;
 const low=['ch','sec','pas'].includes(cur.t);
 if(low&&!box)build(bar);
 if(box)box.hidden=!low;bar.classList.toggle('ts',low);
 document.documentElement.style.setProperty('--vtop',(parseFloat(bar.style.top)||0)+bar.offsetHeight-1+'px');
 if(low){if(bk!==cur.b)setBook(cur.b);now=null;follow()}
 else if(cur.t!=='cmp'){const h=panel(cur);if(h){const d=document.createElement('section');d.id='tlpanel';d.setAttribute('aria-label','Timeline');d.innerHTML=h;const parts=cur.t==='book'&&main.querySelector('.kh');if(parts)parts.before(d);else main.querySelector('h2').after(d);fit(d);RO.disconnect();RO.observe(d)}}
}
const RO=new ResizeObserver(e=>fit(e[0].target));
let wait=0;const soon=()=>{if(!wait)wait=requestAnimationFrame(()=>{wait=0;follow()})};
document.addEventListener('DOMContentLoaded',()=>{new MutationObserver(sync).observe(document.getElementById('main'),{childList:true});addEventListener('scroll',soon,{passive:true});
 const again=()=>{const p=document.getElementById('tlpanel');if(p)fit(p);if(box&&!box.hidden&&now)draw()};addEventListener('resize',again);if(document.fonts)document.fonts.addEventListener('loadingdone',again)});
})();
