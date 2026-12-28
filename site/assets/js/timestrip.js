/* Trial of the time strip, in 1 Kings only: when the events on the page took place, when the book was written and who first
   read it, on one scale under the name of the chapter. The events mark follows the verse at the top of the page.

   WHEN dates the events from each verse onward: [first verse, earliest year, latest year, what happens]. The years are BC and
   follow Thiele's chronology of the kings, one of the two positions recorded for the book. Where the text gives no year, the
   mark spans the reign or period in which the text places the event. WROTE holds the positions recorded for the writing of
   the book and its first readers (data/books.json). */
(function(){
const BOOK='1Kgs',FROM=1020,TO=320;
const WHEN=[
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
 ['22.52',853,852,'Ahaziah reigns in Israel']];
const ALL=[null,971,852,'The whole book'];
const WROTE=[
 ['By Jeremiah',627,null,'Judah and the exiles in Jeremiah’s time'],
 ['Under Josiah',622,609,'Judah under Josiah'],
 ['In the exile',561,538,'The exiles in Babylon, and Judah'],
 ['In the Persian period',539,332,'Judah under Persia']];
let pick=2,box=null,now=null;
const at=y=>100*(FROM-y)/(FROM-TO),num=k=>{const[c,v]=k.split('.').map(Number);return c*1000+v};
const years=(a,b)=>b==null?`from ${a} BC`:a===b?`${a} BC`:`${a}–${b} BC`;
const $=s=>box.querySelector(s),put=(e,a,b)=>{e.style.left=at(a)+'%';e.style.width=Math.max(0,at(b)-at(a))+'%'};

function build(bar){
 box=document.createElement('div');box.id='tstrip';box.setAttribute('role','group');box.setAttribute('aria-label','When these events took place, when the book was written and who first read it');
 let ticks='';for(let y=1000;y>=400;y-=100)ticks+=`<span class="tk" style="left:${at(y)}%">${y===1000?'1000 BC':y}</span>`;
 box.innerHTML=`<div class="t-ev"><b></b> <span></span></div>
 <div class="t-wr"><b>Written</b> <select aria-label="Position on when the book was written">${WROTE.map((w,i)=>`<option value="${i}">${w[0].toLowerCase().replace(/jeremiah|josiah|persian/,m=>m[0].toUpperCase()+m.slice(1))}, ${years(w[1],w[2])}</option>`).join('')}</select></div>
 <div class="t-line"><i class="ax"></i>${ticks}${WROTE.map((w,i)=>`<button type="button" class="p-wr${w[2]==null?' open':''}" data-p="${i}" title="Written ${w[0][0].toLowerCase()+w[0].slice(1)}, ${years(w[1],w[2])}" style="left:${at(w[1])}%;width:${at(w[2]==null?TO:w[2])-at(w[1])}%;z-index:${w[2]==null?1:w[1]-w[2]>100?2:3}"></button>`).join('')}<i class="p-rd"></i><i class="gap"><em></em></i><i class="p-ev"></i></div>
 <div class="t-rd"><b>First readers</b> <span></span></div>`;
 bar.append(box);
 $('.t-rd').addEventListener('transitionend',fit);
 $('select').addEventListener('change',e=>{pick=+e.target.value;draw()});
 box.addEventListener('click',e=>{const p=e.target.closest('[data-p]');if(p){pick=+p.dataset.p;draw()}});
}
function draw(){
 const[,a,b,what]=now,w=WROTE[pick],end=w[2]==null?TO:w[2];
 $('.t-ev b').textContent=years(a,b);$('.t-ev span').textContent=what;$('.t-ev').style.setProperty('--x',at(a));
 put($('.p-ev'),a,b);put($('.gap'),b,w[1]);
 const lo=b-w[1],hi=w[2]==null?null:a-w[2];
 $('.gap em').textContent=hi==null?`${lo} years or more`:lo===hi?`${lo} years`:`${lo} to ${hi} years`;
 $('select').value=pick;$('.t-wr').style.setProperty('--x',at(w[1]));
 box.querySelectorAll('.p-wr').forEach((e,i)=>e.setAttribute('aria-pressed',i===pick));
 put($('.p-rd'),w[1],end);$('.p-rd').classList.toggle('open',w[2]==null);
 $('.t-rd').style.setProperty('--x',at(w[1]));$('.t-rd span').textContent=w[3];
 fit();
}
// the years on the scale give way to the name of the readers
function fit(){const r=$('.t-rd').getBoundingClientRect();box.querySelectorAll('.tk').forEach(t=>{t.style.visibility='';const q=t.getBoundingClientRect();t.style.visibility=q.right>r.left-6&&q.left<r.right+6&&q.bottom>r.top+2&&q.top<r.bottom-2?'hidden':''})}
function follow(){
 if(!box||box.hidden)return;
 const v=[...document.querySelectorAll('#main .vl[data-k]')];let w=ALL;
 if(v.length){const h=document.querySelector('.vhead'),line=Math.max(box.getBoundingClientRect().bottom,h?h.getBoundingClientRect().bottom:0)+30;
  const end=scrollY>0&&innerHeight+scrollY>=document.documentElement.scrollHeight-4,e=!end&&v.find(e=>e.getBoundingClientRect().bottom>line)||v[v.length-1],n=num(e.dataset.k);w=WHEN.filter(x=>num(x[0])<=n).pop()||WHEN[0]}
 if(w!==now){now=w;draw()}
}
function sync(){
 const bar=document.getElementById('rdbar');if(!bar)return;
 const on=cur&&cur.b===BOOK&&cur.t!=='cmp';
 if(on&&!box)build(bar);
 if(!box)return;
 box.hidden=!on;bar.classList.toggle('ts',on);
 document.documentElement.style.setProperty('--vtop',(parseFloat(bar.style.top)||0)+bar.offsetHeight-1+'px');
 if(on){now=null;follow()}
}
let wait=0;const soon=()=>{if(!wait)wait=requestAnimationFrame(()=>{wait=0;follow()})};
document.addEventListener('DOMContentLoaded',()=>{new MutationObserver(sync).observe(document.getElementById('main'),{childList:true});addEventListener('scroll',soon,{passive:true});addEventListener('resize',()=>{if(now&&box&&!box.hidden)fit()})});
})();
