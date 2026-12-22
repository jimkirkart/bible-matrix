const $=id=>document.getElementById(id),esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const pr=r=>{const m=String(r).match(/^(.+?)\.(\d+)\.(\d+)$/);return m?`${m[1]} ${m[2]}:${m[3]}`:r};
const hid=id=>'e-'+id.replace(/\./g,'-');
const host=u=>{try{const x=new URL(u);return x.hostname.replace(/^www\./,'')+(x.pathname.length>1?x.pathname.split('/').slice(-1)[0].slice(0,40):'')}catch(_){return u}};
const cls=w=>w.test==='ot'?'he':'gk';
function rec(w){const N=[];const fn=(txt,urls)=>{N.push({txt,urls:urls||[]});return `<sup><a href="#${w.id}-n${N.length}">[${N.length}]</a></sup>`};
 const cnt=fn('Occurrence count: analyst search of Swete\'s Septuagint, digital edition (Open Greek and Latin, CC BY-SA), every hit read.'+(w.swete.length?' Location in the digital text: '+w.swete.join('; ')+'.':''),w.countUrls);
 const lex=w.lex.map(l=>fn((l.source?l.source+': ':'')+l.text,l.urls)).join('');
 const ver=(w.nt?`<p><span class="lab">New Testament</span>${esc(w.nt)}</p>`:'')+(w.heb?`<p><span class="lab">Hebrew (Sirach)</span>${esc(w.heb)}</p>`:'');
 const u=w.unc?`<p><span class="lab">Uncertainty</span>${esc(w.unc.note)}</p>${w.unc.proposals.length?'<ul class="unc">'+w.unc.proposals.map(p=>`<li>${esc(p.meaning)}${p.basis?' <span class="d">('+esc(p.basis)+')</span>':''}</li>`).join('')+'</ul>':''}`:'';
 const nt=w.notes.map(n=>`<p><span class="lab">Note</span>${esc(n)}</p>`).join('');
 const occ=w.occ.map(pr).join(', '), ps=w.passages.map(p=>`<a href="index.html#${hid(p)}">${esc(pr(p.replace(/[a-z]+$/,'')))}</a>`).join(', ');
 const h=`<h3><span class="${cls(w)}">${esc(w.lemma)}</span></h3><div class="meta">${esc(w.tr)}${w.pos?' · '+esc(w.pos):''} · occurs ${w.count===1?'once':esc(w.count)+' times'}: ${esc(occ)}${cnt}${w.status!=='entered'?' · left uncertain, reason stated':''}</div>
 <p>${esc(w.meaning)}${lex}</p>${ver}${u}${nt}<p><span class="lab">Passages</span>${ps}</p>`;
 return `<section class="w" id="${w.id}">${h}<ol class="fn">${N.map((n,i)=>`<li id="${w.id}-n${i+1}">${esc(n.txt)} ${n.urls.map(x=>`<a href="${esc(x)}" target="_blank" rel="noopener">${esc(host(x))}</a>`).join(' · ')}</li>`).join('')}</ol></section>`}
fetch('data/words2.json').then(r=>r.json()).then(d=>{const W=d.words;
 $('st').textContent=`${W.length} words.`;
 $('L').innerHTML=W.map(rec).join('')+`<h2 id="appendix" style="font-size:20px;margin:28px 0 10px">Appendix: books without glossary entries</h2><p>1 Enoch, Jubilees and 2 Esdras have no entries in either glossary. The matrix holds these books only in English translation: 1 Enoch and Jubilees in R. H. Charles's translations from the Ge'ez, and 2 Esdras in the King James Version (1611), translated from the Latin. Their key terms are therefore English words and phrases, and no count of rare words in the original language can be made from them. Glossary entries for these books are missing until the Ge'ez and Latin texts are held.</p>`;
 if(location.hash){const t=document.getElementById(location.hash.slice(1));if(t)t.scrollIntoView()}}).catch(e=>{$('st').textContent='The glossary could not be loaded: '+e.message});
