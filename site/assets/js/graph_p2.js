/* Graph additions: the text of each passage; selecting the text of a linked passage shows it beside the passage it is linked with, full chapters, below the graph. */
(function () {
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  let MAP = null; const TXT = {};
  const getMap = async () => MAP || (MAP = await fetch('data/navmap.json').then(r => r.json()));
  const getTxt = async b => TXT[b] || (TXT[b] = await fetch('data/text/' + b + '.json').then(r => r.json()).catch(() => ({})));
  async function verses(id) { const b = id.split('.')[0], M = (await getMap())[b] || {}, out = [];
    for (const c of Object.keys(M)) for (const [v, p] of M[c]) if (p === id) out.push(c + '.' + v); return out; }
  const SP = {}; const getSp = async b => SP[b] || (SP[b] = await fetch('data/speech/' + b + '.json').then(r => r.json()).catch(() => ({})));
  // Speaker colours: the same text colours as the matrix (narration stays uncoloured).
  const COL = {god:'#7a1426', jesus:'#c62f30', prophet:'#00745d', apostle:'#865a00', human:'#1b64be', collective:'#012147', other_being:'#a23db8', collective_spirit:'#4d049b'};
  const coloured = (t, sp) => { if (!sp || !sp.length) return esc(t); const col = new Array(t.length).fill(null);
    for (const [a, z, ty] of sp) for (let i = a; i < z && i < t.length; i++) col[i] = COL[ty] || null;
    let h = '', i = 0; while (i < t.length) { let j = i; while (j < t.length && col[j] === col[i]) j++; const seg = esc(t.slice(i, j)); h += col[i] ? `<span style="color:${col[i]}">${seg}</span>` : seg; i = j; } return h; };
  const label = id => { const m = id.match(/^(\w+)\.(\d+)\.(\d+)/); return m ? m[1] + ' ' + m[2] + ':' + m[3] : id; };
  const st = document.createElement('style');
  st.textContent = `.vtx{display:block;margin:2px 0 4px;cursor:pointer;border-radius:4px;padding:2px 4px}.vtx:hover{background:#e4e8f4}.vtx.on{background:#e4e8f4;outline:2px solid #2b3a67}
  .vtxt{display:block;margin:2px 0 4px}#tip .vtxt{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:8;overflow:hidden}
  .vtx .n,.vtxt .n{font:600 11px 'Source Sans 3',sans-serif;color:#5d626b;vertical-align:super;padding-right:3px}.vtx::after{content:' ⇆ side by side';font:600 11px 'Source Sans 3',sans-serif;color:#2b3a67}
  #cmpv{position:fixed;left:0;right:0;bottom:0;height:50vh;z-index:49;background:#fff;border-top:2px solid #2b3a67;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  #cmpv>section{display:flex;flex-direction:column;min-height:0;border-right:1px solid #dcdde0}
  #cmpv header{display:flex;justify-content:space-between;gap:6px;padding:6px 10px;background:#f1f2f6;font:600 14px 'Source Sans 3',sans-serif}
  #cmpv .bd{overflow-y:auto;padding:8px 12px;font:16px/1.6 'Source Serif 4',Georgia,serif}#cmpv .bd p{margin:2px 0}
  #cmpv .bd p.hit{background:#e4e8f4;border-left:3px solid #2b3a67;padding-left:6px}#cmpv h4{margin:10px 0 2px;font:600 13px 'Source Sans 3',sans-serif;color:#5d626b}
  #cmpx{position:absolute;right:8px;top:-34px;font:600 13px 'Source Sans 3',sans-serif;background:#2b3a67;color:#fff;border:0;border-radius:4px 4px 0 0;padding:6px 12px;cursor:pointer}
  body.cmpopen{padding-bottom:52vh}
  @media (max-width:760px){#cmpv{top:50px;height:auto;display:flex;overflow-x:auto;scroll-snap-type:x mandatory;border-top:0;grid-template-columns:none;scrollbar-width:none}
   #cmpv>section{flex:0 0 100%;scroll-snap-align:start;border-right:0}#cmpv header{padding:12px 14px;font-size:16px;position:relative}
   #cmpv header::after{content:attr(data-pg);position:absolute;right:14px;bottom:-22px;font:12px 'Source Sans 3',sans-serif;color:#5d626b}
   #cmpv .bd{font-size:18px;padding:12px 16px 80px}#cmpx{position:fixed;top:auto;bottom:16px;right:16px;border-radius:22px;padding:12px 18px;box-shadow:0 4px 14px rgba(0,0,0,.25);z-index:60}
   body.cmpopen{padding-bottom:0;overflow:hidden}}`;
  document.head.appendChild(st);
  function closeView() { const v = document.getElementById('cmpv'); if (v) v.remove(); document.body.classList.remove('cmpopen'); for (const x of document.querySelectorAll('.vtx.on')) x.classList.remove('on'); }
  async function column(id) {
    const b = id.split('.')[0], vs = await verses(id), T = await getTxt(b), S = await getSp(b), chs = [...new Set(vs.map(x => x.split('.')[0]))];
    let h = '';
    for (const c of chs) { h += `<h4>${esc(b)} ${esc(c)}</h4>`; for (const k of Object.keys(T)) if (k.split('.')[0] === c) h += `<p class="${vs.includes(k) ? 'hit' : ''}"><span style="font:600 11px sans-serif;color:#5d626b;vertical-align:super">${esc(k.split('.')[1])}</span> ${coloured((T[k] || [])[1] || '', S[k])}</p>`; }
    const s = document.createElement('section');
    s.innerHTML = `<header><span>${esc(label(id))}</span><span><a href="read.html#P:${esc(id)}">Read by unit</a> · <a href="index.html#e-${esc(id.replace(/\./g, '-'))}">Matrix</a></span></header><div class="bd">${h || '<p>No text found.</p>'}</div>`;
    return s;
  }
  async function openView(cur, other, from) {
    closeView(); const v = document.createElement('div'); v.id = 'cmpv'; document.body.appendChild(v); document.body.classList.add('cmpopen');
    v.innerHTML = '<button id="cmpx" aria-label="Close the side-by-side view">× Close side by side</button>';
    for (const [ix, id] of [cur, other].entries()) { const s = await column(id); s.querySelector('header').dataset.pg = ix ? '‹ swipe back to ' + label(cur) : 'swipe for ' + label(other) + ' ›'; v.appendChild(s); const hit = s.querySelector('.hit'); if (hit) s.querySelector('.bd').scrollTop = hit.offsetTop - 60; }
    for (const x of document.querySelectorAll('.vtx')) x.classList.toggle('on', x === from);
  }
  async function fill() {
    for (const e of document.querySelectorAll('.vtx:not([data-done]),.vtxt:not([data-done])')) {
      e.dataset.done = 1; const id = e.dataset.id, b = id.split('.')[0], vs = await verses(id), T = await getTxt(b);
      if (vs.length) e.innerHTML = vs.map(k => `<span class="n">${esc(k.replace('.', ':'))}</span>${esc((T[k] || [])[1] || '')}`).join(' ');
    }
  }
  let lastHash = location.hash;
  addEventListener('hashchange', () => { if (location.hash !== lastHash) { lastHash = location.hash; closeView(); } });
  document.addEventListener('click', ev => {
    const x = ev.target.closest('.vtx'); if (x) { ev.preventDefault(); ev.stopPropagation(); openView(x.dataset.with, x.dataset.id, x); return; }
    if (ev.target.closest('#cmpx')) closeView();
  }, true);
  new MutationObserver(() => fill()).observe(document.documentElement, { childList: true, subtree: true });
})();
