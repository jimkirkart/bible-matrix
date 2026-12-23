/* The English versions of the reading view: which one is shown, which others stand beside it, and the menu for both.

   The site's own English text (data/text) is the JPS Tanakh 1917 in the Old Testament and the American Standard Version
   in the New, with the speakers coloured. The other versions come from data/v/<version>/<book>.json (tools/versions.py
   describes the format) and stay uncoloured until their colouring has been prepared.

   Storage: lkVer is the version last chosen and lkVerDefault the one set in the menu's settings, both kept on the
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
 o.V=o.V||{};
 for(;;){
  const need=[shown(b),...others(b)].filter(v=>v&&v!=='orig'&&v!==site(b)&&!o.V[v]);
  if(!need.length)break;
  await Promise.all(need.map(async v=>{o.V[v]=await J(`data/v/${v}/${b}.json`)}));
 }
 sync(b);
}

// Words can be selected to study the Hebrew or Greek under them. Brenton translates the Greek, so his words are not matched to the Hebrew.
function words(v,b,o,k,t){
 if(v==='brenton'||!o.W[k])return esc(t);
 return t.replace(/([A-Za-zÀ-ɏ'’]+)([^\sA-Za-zÀ-ɏ'’]*)|[^A-Za-zÀ-ɏ'’]+/g,(m,w,after)=>{
  if(!w)return esc(m);
  const bt=`<button class="w" data-eng="${b}|${k}">${esc(w)}</button>`;
  return after?`<span style="white-space:nowrap">${bt}${esc(after)}</span>`:bt});
}
function text(v,b,o,k){
 if(v==='orig')return `<span class="${isOT(b)?'he':'gr'}"${isOT(b)?' dir="rtl" style="display:block"':''}>${wordsHTML(b,o,k)}</span>`;
 if(v===site(b))return engHTML(b,o,k);
 const x=o.V[v][k],note=s=>`<span class="vabs">${s}</span>`;
 if(x===undefined)return note('This verse is not in this version.');
 if(x===null)return note('In this version these words stand in the verse above.');
 if(x===0)return note('In this version these words stand in the verse below.');
 if(typeof x==='string')return words(v,b,o,k,x);
 return x.map(([n,t])=>`${n===k?'':`<span class="vo" title="The number of this verse in this version">${/\.0$/.test(n)?'title':esc(n.replace('.',':'))}</span>`}${words(v,b,o,k,t)}`).join(' ');
}
function verse(b,o,k){
 const w=others(b),v=shown(b);
 if(!w.length)return text(v,b,o,k);
 return `<div class="vcs">${[v,...w].map(x=>`<div class="vc"><span class="vt">${label(x,b)}</span>${text(x,b,o,k)}</div>`).join('')}</div>`;
}
const heading=b=>[NAME[shown(b)]||'English as in the matrix',...others(b).map(v=>NAME[v]||label(v,b))].join('; ');

// The menu
const btn=()=>document.getElementById('gver');
let menu=null;
function sync(b){
 book=b||null;const g=btn();if(!g)return;
 const v=book?shown(book):main,n=book?others(book).length:0;
 g.hidden=!!book&&!v;
 g.textContent=(SHORT[v]||'')+(n?' +'+n:'')+' ▾';
 g.title=(NAME[v]||'')+(n?', with '+others(book).map(x=>NAME[x]||label(x,book)).join(', '):'')+'. Select to change or compare versions.';
 g.setAttribute('aria-label','Bible version: '+g.title);
}
function draw(){
 const b=book,row=([id])=>{
  const ok=!b||has(id,b),on=(b?shown(b):main)===id;
  const sub=id==='jps'||id==='brenton'?'Old Testament only':'';
  return `<div class="vr"><button type="button" class="vs" role="menuitemradio" data-ver="${id}" aria-checked="${on}"${ok?'':' disabled'}>${NAME[id]}${sub?`<small>${sub}</small>`:''}</button>${b&&ok&&!on?pair(id):''}</div>`};
 const pair=id=>`<button type="button" class="vb" data-with="${id}" aria-pressed="${beside.includes(id)}">${beside.includes(id)?'Side by side ✓':'Side by side'}</button>`;
 const def=known(get('localStorage','lkVerDefault'))||'';
 menu.innerHTML=LIST.map(row).join('')+
  (b&&has('orig',b)?`<div class="vr"><span class="vs">${label('orig',b)} text</span>${pair('orig')}</div>`:'')+
  `<div class="vset"><b>Settings</b><label for="vdef">Version shown when the app opens</label><select id="vdef"><option value="">The version last used</option>${LIST.map(([id])=>`<option value="${id}"${id===def?' selected':''}>${NAME[id]}</option>`).join('')}</select></div>`;
}
function place(){const r=btn().getBoundingClientRect(),top=document.getElementById('gbar').getBoundingClientRect().bottom+4;
 menu.style.top=top+'px';menu.style.maxHeight=innerHeight-top-12+'px';menu.style.left=Math.max(8,Math.min(r.left,innerWidth-408))+'px'}
function open(){draw();menu.hidden=false;place();btn().setAttribute('aria-expanded','true')}
function close(){if(!menu||menu.hidden)return;menu.hidden=true;btn().setAttribute('aria-expanded','false')}
function choose(v){
 const was=book&&shown(book);main=v;put('localStorage','lkVer',v);
 // Choosing a version that stands beside the present one exchanges the two.
 if(beside.includes(v)&&was){beside=beside.map(x=>x===v?was:x);keep()}
}
const keep=()=>put('sessionStorage','lkVerWith',beside.join(','));
function apply(){close();book?redraw():sync(null)}
function init(){
 const g=btn();if(!g)return;
 menu=document.createElement('div');menu.id='vmenu';menu.hidden=true;menu.setAttribute('role','group');menu.setAttribute('aria-label','Bible versions');document.body.appendChild(menu);
 g.addEventListener('click',ev=>{ev.stopPropagation();document.body.classList.remove('gm-open');menu.hidden?open():close()});
 menu.addEventListener('click',ev=>{ev.stopPropagation();const t=ev.target.closest('button');if(!t)return;
  if(t.dataset.ver){choose(t.dataset.ver);apply()}
  else if(t.dataset.with){const v=t.dataset.with;beside=beside.includes(v)?beside.filter(x=>x!==v):[...beside,v];keep();apply()}});
 menu.addEventListener('change',ev=>{if(ev.target.id==='vdef')put('localStorage','lkVerDefault',ev.target.value||null)});
 document.addEventListener('click',close);
 document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&!menu.hidden){close();g.focus()}});
 addEventListener('resize',()=>{if(!menu.hidden)place()});addEventListener('hashchange',close);
 sync(null);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
window.VERS={load,verse,heading,sync,isSite:b=>shown(b)===site(b)};
})();
