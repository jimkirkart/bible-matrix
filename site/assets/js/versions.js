/* The English versions of the reading view: which one is shown, which others stand beside it, and the controls for both.

   The site's own English text (data/text) is the JPS Tanakh 1917 in the Old Testament and the American Standard Version
   in the New, with the speakers coloured. The other versions come from data/v/<version>/<book>.json (tools/versions.py
   describes the format) and stay uncoloured until their colouring has been prepared.

   Storage: lkVer is the version last chosen and lkVerDefault the one set in the settings of the version list, both kept on the
   device. lkVerOpen marks an opening of the app that is under way: when it is missing, the app has just been opened and
   the default, if one is set, replaces the version last chosen. lkVerWith holds the texts side by side; it lasts until
   the app is closed. */
(function(){
const LIST=[
 ['bsb','BSB','Berean Standard Bible',''],
 ['web','WEB','World English Bible',''],
 ['kjv','KJV','King James Version','1769'],
 ['asv','ASV','American Standard Version','1901'],
 ['ylt','YLT','Young’s Literal Translation','1898'],
 ['jps','JPS','JPS Tanakh','1917'],
 ['brenton','LXX','Brenton’s Septuagint in English','1851']];
const NAME={},SHORT={};for(const[id,s,n,y]of LIST){NAME[id]=y?n+' '+y:n;SHORT[id]=s}
const FIRST='jps';
const get=(S,k)=>{try{return window[S].getItem(k)}catch(_){return null}};
const put=(S,k,v)=>{try{v==null?window[S].removeItem(k):window[S].setItem(k,v)}catch(_){}};
const known=v=>NAME[v]?v:null;

let main=known(get('localStorage','lkVer'))||FIRST,beside=[],book=null;
if(!get('sessionStorage','lkVerOpen')){main=known(get('localStorage','lkVerDefault'))||main;put('sessionStorage','lkVerOpen','1')}
else beside=(get('sessionStorage','lkVerWith')||'').split(',').filter(v=>NAME[v]||v==='orig');

const isOT=b=>lang(b)==='he',isNT=b=>lang(b)==='nt';
const has=(v,b)=>v==='orig'?!ENGONLY[b]:isOT(b)||(isNT(b)&&v!=='jps'&&v!=='brenton');
// The site's own English text of a book: jps, asv, or '' for the Apocrypha and Pseudepigrapha, which have no other version here.
const site=b=>isOT(b)?'jps':isNT(b)?'asv':'';
const shown=b=>has(main,b)?main:site(b);
const others=b=>beside.filter(v=>v!==shown(b)&&has(v,b));
const label=(v,b)=>v==='orig'?(isOT(b)?'Hebrew':'Greek'):SHORT[v]||'English';

async function load(b,o){
 o.V=o.V||{};if(!o.own)[o.own,o.notes]=await Promise.all([J('data/v/own.json'),J('data/v/notes.json')]);
 for(;;){
  const need=[shown(b),...others(b)].filter(v=>v&&v!=='orig'&&v!==site(b)&&!o.V[v]);
  if(!need.length)break;
  await Promise.all(need.map(async v=>{o.V[v]=await J(`data/v/${v}/${b}.json`)}));
 }
}

// Words can be selected to study the Hebrew or Greek under them. Brenton translates the Greek, so his words are not matched to the Hebrew.
function words(v,b,o,k,t){
 if(v==='brenton'||!o.W[k])return esc(t);
 return t.replace(/([A-Za-zÀ-ɏ'’]+)([^\sA-Za-zÀ-ɏ'’]*)|[^A-Za-zÀ-ɏ'’]+/g,(m,w,after)=>{
  if(!w)return esc(m);
  const bt=`<button class="w" data-eng="${b}|${k}">${esc(w)}</button>`;
  return after?`<span style="white-space:nowrap">${bt}${esc(after)}</span>`:bt});
}
// Verses that only some versions have. Their Greek is not in the site's text, so their words are not matched to it.
const shares=(b,k,n)=>!isNT(b)||n===k||['2Cor.13.12','2Cor.13.13','Acts.19.40'].includes(b+'.'+k);
// The verses of version v at the site's verse k, as [the version's own number, html]; none where the version has none.
// Where the version leaves a verse out of its text and gives it in a footnote, the footnote stands at that number.
function verses(v,b,o,k){
 const out=text(v,b,o,k),f=(((o.notes||{})[v]||{})[b]||{})[k];
 return f?[...out,...f.map(([n,t])=>[n,`<span class="vfn"><b>Footnote:</b> ${esc(t)}</span>`])].sort((x,y)=>order(x[0],y[0])):out;
}
function text(v,b,o,k){
 if(v==='orig')return[[k,`<span class="${isOT(b)?'he':'gr'}"${isOT(b)?' dir="rtl" style="display:block"':''}>${wordsHTML(b,o,k)}</span>`]];
 const out=[],add=(n,h)=>{const l=out[out.length-1];if(l&&(l[0]===n||/\.0$/.test(l[0]))){l[0]=n;l[1]+=' '+h}else out.push([n,h])};
 if(v===site(b)){const w=((o.own||{})[b]||{})[k];if(!w)return[[k,engHTML(b,o,k)]];
  for(const p of w)add(p[0],p.length===2?esc(p[1]):engHTML(b,o,p[1],p[2],p[3]));return out}
 const x=o.V[v][k];if(!x)return out;
 // a psalm's title (number 0) stands before verse 1 without a number
 for(const[n,t]of typeof x==='string'?[[k,x]]:x)add(n,shares(b,k,n)?words(v,b,o,k,t):esc(t));
 return out;
}
const num=n=>/\.0$/.test(n)?'':esc(n.replace('.',':'));
const order=(a,b)=>{const[c,v]=a.split('.').map(Number),[d,w]=b.split('.').map(Number);return c-d||v-w};
// The rows of the page at the site's verse k: [{n: the number shown, html, own: false for a verse that has no Greek here}].
// One version gives its own verses. Side by side, each row holds the same verse of every version; where a version does not
// have it, its column stays empty. The New Testament rows follow the English numbers, the Old Testament rows the Hebrew.
function rows(b,o,k){
 const main=shown(b),w=others(b),own=n=>!isNT(b)||shares(b,k,n);
 if(!w.length)return verses(main,b,o,k).map(([n,html])=>({n:num(n),id:n,html,own:own(n)}));
 const cols=[main,...w],P=cols.map(v=>verses(v,b,o,k));if(!P.some((p,i)=>p.length&&cols[i]!=='orig')&&!cols.includes('orig'))return[];
 const cell=(v,ps,at)=>!ps.length?'<div class="vc none">&#8203;</div>':`<div class="vc"><span class="vt">${label(v,b)}</span>${ps.map(([n,h])=>(n===at||!num(n)?'':`<span class="vo" title="The number of this verse in this version">${num(n)}</span>`)+h).join(' ')}</div>`;
 const row=(n,at)=>({n:num(n),id:n,own:own(n),html:`<div class="vcs">${cols.map((v,i)=>cell(v,at(i),n)).join('')}</div>`});
 if(!isNT(b)){const m=P[0][0]||P.find(p=>p.length)[0];return[row(m[0],i=>P[i])]}
 const ns=[...new Set(P.flatMap((p,i)=>cols[i]==='orig'?[]:p.map(x=>x[0])))].sort(order);if(!ns.length)ns.push(k);
 const g=ns.includes(k)?k:ns.find(n=>shares(b,k,n));
 if(cols.includes('orig')&&!g)ns.unshift(k);
 return ns.map(n=>row(n,i=>cols[i]==='orig'?(n===(g||k)?P[i]:[]):P[i].filter(x=>x[0]===n)));
}
const heading=b=>[NAME[shown(b)]||'English as in the matrix',...others(b).map(v=>NAME[v]||label(v,b))].join('; ');

// The controls. The name of the version and a + stand in the reading bar at all times, beside the name of the unit: the
// name changes the version and + adds another beside it. Side by side, each column also has its own head above the text:
// its name changes that column and × closes it.
const cols=b=>b?[shown(b),...others(b)]:[main];
const full=(v,b)=>NAME[v]||label(v,b)+' text';
const names=(v,b)=>`<span class="vl1">${full(v,b)}</span><span class="vs1">${label(v,b)}</span> ▾`;
const plus=b=>cols(b).length<LIST.length+1?`<button type="button" class="vadd" data-vm="add" aria-haspopup="true" title="Read another version beside this one" aria-label="Read another version beside this one">+</button>`:'';
const pick=(v,i,b)=>`<button type="button" class="vpick" data-vm="${i}" aria-haspopup="true" title="${full(v,b)}: select to change the version">${names(v,b)}</button>`;
function head(b){
 const c=cols(b);if(c.length<2)return '';
 return `<div class="vhead" data-n="${Math.min(c.length,5)}" data-c="${c.length}"><div class="vcs">${c.map((v,i)=>`<div class="vc">${pick(v,i,b)}${i||c.some((x,j)=>j&&x!=='orig')?`<button type="button" class="vx" data-vx="${i}" title="Close this column" aria-label="Close ${full(v,b)}">×</button>`:''}</div>`).join('')}</div></div>`;
}
let bar=null,menu=null,from=null;
// b: the book whose verses are on the page, or null; pair: the page shows two linked passages
function sync(b,pair){
 book=b||null;if(!bar)return;
 bar.hidden=!!book&&!site(book);
 bar.innerHTML=bar.hidden?'':pick(cols(book)[0],0,book)+(pair||!book?'':plus(book));
 const r=document.getElementById('rdbar');if(r)document.documentElement.style.setProperty('--vtop',(parseFloat(r.style.top)||0)+r.offsetHeight-1+'px');
 const t=document.getElementById('trail');t.scrollLeft=t.scrollWidth;
}
function draw(at){
 const b=book,c=cols(b),now=at==='add'?null:c[at];
 const row=(id,note)=>{
  if(+at!==0&&id!==now&&c.includes(id))return '';
  const ok=!b||has(id,b);
  return `<button type="button" class="vs" data-ver="${id}"${id===now?' aria-current="true"':''}${ok?'':' disabled'}>${full(id,b)}${note?`<small>${note}</small>`:''}</button>`};
 const def=known(get('localStorage','lkVerDefault'))||'';
 menu.innerHTML=(at==='add'?'<b class="vh">Read beside it</b>':'')+
  LIST.map(([id])=>row(id,id==='jps'||id==='brenton'?'Old Testament only':'')).join('')+(+at===0||!has('orig',b)?'':row('orig'))+
  (+at===0?`<div class="vset"><b>Settings</b><label for="vdef">Version shown when the app opens</label><select id="vdef"><option value="">The version last used</option>${LIST.map(([id])=>`<option value="${id}"${id===def?' selected':''}>${NAME[id]}</option>`).join('')}</select></div>`:'');
}
function place(){const r=from.getBoundingClientRect(),top=r.bottom+4,w=menu.offsetWidth;
 menu.style.top=top+'px';menu.style.maxHeight=innerHeight-top-12+'px';menu.style.left=Math.max(8,Math.min(r.left,innerWidth-w-8))+'px'}
function open(t){close();from=t;menu.dataset.at=t.dataset.vm;draw(t.dataset.vm);menu.hidden=false;place();t.setAttribute('aria-expanded','true')}
function close(){if(!menu||menu.hidden)return;menu.hidden=true;from.setAttribute('aria-expanded','false')}
const setMain=v=>{main=v;put('localStorage','lkVer',v)};
function change(at,v){
 if(at==='add')beside.push(v);
 else if(+at===0){const old=cols(book)[0];setMain(v);beside=beside.map(x=>x===v?old:x)}
 else{const old=cols(book)[at];beside=beside.map(x=>x===old?v:x)}
 apply();
}
function remove(i){
 const c=cols(book);
 if(i)beside=beside.filter(x=>x!==c[i]);else{setMain(c.find((x,j)=>j&&x!=='orig'));beside=beside.filter(x=>x!==main)}
 apply();
}
function apply(){put('sessionStorage','lkVerWith',beside.join(','));close();book?redraw():sync(null)}
function init(){
 const r=document.getElementById('rdbar'),t=document.getElementById('trail');if(!r||!t)return;
 bar=document.createElement('span');bar.id='vbar';bar.hidden=true;t.after(bar);
 menu=document.createElement('div');menu.id='vmenu';menu.hidden=true;menu.setAttribute('role','group');menu.setAttribute('aria-label','Bible versions');document.body.appendChild(menu);
 document.addEventListener('click',ev=>{
  const m=ev.target.closest('[data-vm]'),x=ev.target.closest('[data-vx]');
  if(m){!menu.hidden&&from===m?close():open(m)}else if(x)remove(+x.dataset.vx);else if(!menu.contains(ev.target))close()});
 menu.addEventListener('click',ev=>{const v=ev.target.closest('[data-ver]');if(v)change(menu.dataset.at,v.dataset.ver)});
 menu.addEventListener('change',ev=>{if(ev.target.id==='vdef')put('localStorage','lkVerDefault',ev.target.value||null)});
 document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&!menu.hidden){close();from.focus()}});
 for(const e of['resize','hashchange'])addEventListener(e,close);
 addEventListener('resize',()=>{if(!document.querySelector('.cmp'))sync(book)});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
window.VERS={load,rows,head,heading,sync,one:(b,o,k)=>verses(shown(b),b,o,k).map(([n,html])=>({n:num(n),html})),isSite:b=>shown(b)===site(b)};
})();
