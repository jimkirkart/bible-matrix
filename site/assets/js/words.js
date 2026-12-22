const $=id=>document.getElementById(id),esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const pr=r=>{const m=String(r).match(/^(.+?)\.(\d+)\.(\d+)$/);return m?`${m[1]} ${m[2]}:${m[3]}`:r};
const hid=id=>'e-'+id.replace(/\./g,'-');
const host=u=>{try{const x=new URL(u);return x.hostname.replace(/^www\./,'')+(x.pathname.length>1?x.pathname.split('/').slice(-1)[0].slice(0,40):'')}catch(_){return u}};
const cls=w=>w.test==='ot'?'he':'gk';
function rec(w){const N=[];const fn=(txt,urls)=>{N.push({txt,urls:urls||[]});return `<sup><a href="#${w.id}-n${N.length}">[${N.length}]</a></sup>`};
 const cnt=w.countUrls.length?fn(w.test==='ot'?'Occurrence count: Open Scriptures Hebrew Bible morphology (lemma).':'Occurrence count: MorphGNT, SBL Greek New Testament (lemma).',w.countUrls):'';
 const lex=w.lex.map(l=>fn((l.source?l.source+': ':'')+l.text,l.urls)).join('');
 const ver=w.ver.map(v=>`<p><span class="lab">Ancient versions</span>${esc(v.text)}${v.urls.length?fn('Greek Old Testament: Brenton\'s Septuagint (1851).',v.urls):''}</p>`).join('');
 const u=w.unc?`<p><span class="lab">Uncertainty</span>${esc(w.unc.note)}</p>${w.unc.proposals.length?'<ul class="unc">'+w.unc.proposals.map(p=>`<li>${esc(p.meaning)}${p.basis?' <span class="d">('+esc(p.basis)+')</span>':''}</li>`).join('')+'</ul>':''}`:'';
 const nt=w.notes.map(n=>`<p><span class="lab">Note</span>${esc(n)}</p>`).join('');
 const occ=w.occ.map(pr).join(', '), ps=w.passages.map(p=>`<a href="index.html#${hid(p)}">${esc(pr(p.replace(/[a-z]+$/,'')))}</a>`).join(', ');
 const h=`<h3><span class="${cls(w)}">${esc(w.lemma)}</span></h3><div class="meta">${esc(w.tr)}${w.pos?' · '+esc(w.pos):''} · occurs ${w.count===1?'once':esc(w.count)+' times'}: ${esc(occ)}${cnt}${w.status!=='entered'?' · left uncertain, reason stated':''}</div>
 <p>${esc(w.meaning)}${lex}</p>${ver}${u}${nt}<p><span class="lab">Passages</span>${ps}</p>`;
 return `<section class="w" id="${w.id}">${h}<ol class="fn">${N.map((n,i)=>`<li id="${w.id}-n${i+1}">${esc(n.txt)} ${n.urls.map(x=>`<a href="${esc(x)}" target="_blank" rel="noopener">${esc(host(x))}</a>`).join(' · ')}</li>`).join('')}</ol></section>`}
fetch('data/words.json').then(r=>r.json()).then(d=>{const W=d.words,ot=W.filter(w=>w.test==='ot'),nt=W.filter(w=>w.test==='nt');
 $('st').textContent=`${W.length} words: ${ot.length} in the Hebrew Bible, ${nt.length} in the New Testament.`;
 $('L').innerHTML=`<h2 style="font-size:20px;margin:22px 0 10px">Hebrew Bible</h2>`+ot.map(rec).join('')+`<h2 style="font-size:20px;margin:22px 0 10px">New Testament</h2>`+nt.map(rec).join('');
 if(location.hash){const t=document.getElementById(location.hash.slice(1));if(t)t.scrollIntoView()}}).catch(e=>{$('st').textContent='The glossary could not be loaded: '+e.message});
