/* Pass 2 fields shown in the matrix page's passage record. */
function P2X(e){
  const x = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  if (e.p1only) return '<p class="sans" style="margin:8px 0"><span class="tag" style="border-color:#b0612a;color:#8a4a1c">Pass 1 (not yet revised)</span></p>';
  const P = e.p2 || {}, I = P.intent || {};
  const IL = {withinPassage:'Intent within the passage', towardFirstAudience:'Intent toward the first audience', withinWhole:'Intent within the whole of Scripture', statement:'Intent'};
  let h = '<div style="margin:10px 0;padding:10px 14px;border-left:3px solid #2b3a67;background:#f6f7fa"><p class="sans" style="margin:0 0 6px"><span class="tag">Pass 2</span></p>';
  if (P.synopsis) h += '<p style="margin:0 0 8px"><b class="sans">Synopsis.</b> ' + x(P.synopsis) + '</p>';
  for (const k of Object.keys(I)) if (I[k]) h += '<p style="margin:0 0 6px"><b class="sans">' + x(IL[k] || k) + '.</b> ' + x(I[k]) + '</p>';
  if (P.change && P.change !== 'unchanged') h += '<p style="margin:0 0 6px"><b class="sans">Boundary in Pass 2.</b> ' + x(P.change) + (P.from && P.from.length ? ' of ' + x(P.from.join(', ')) : '') + '. ' + x(P.changeReason || '') + '</p>';
  if ((P.uncertainty || []).length) h += '<p style="margin:0 0 6px"><b class="sans">Uncertainty.</b> ' + P.uncertainty.map(u => typeof u === 'string' ? x(u) : x(u.doubt) + ' (' + x(u.outcome || '') + ')').join(' ') + '</p>';
  if ((P.observations || []).length) h += '<p style="margin:0 0 6px"><b class="sans">Observations.</b> ' + P.observations.map(x).join(' ') + '</p>';
  if ((P.terms || []).length) h += '<details><summary class="sans" style="cursor:pointer">Term log (' + P.terms.length + ')</summary>' + P.terms.map(t => '<p style="margin:4px 0">' + x(t.ref || '') + ' <b>' + x(t.form) + '</b> “' + x(t.gloss || '') + '”: ' + x(t.sense || '') + '</p>').join('') + '</details>';
  return h + '</div>';
}
/* Words in the full text open the reading view with that word selected. */
(function () {
  const RE = /[A-Za-zÀ-ɏ'’]+/g;
  function wrap(div, k, id) {
    let n = 0; const walk = document.createTreeWalker(div, NodeFilter.SHOW_TEXT); const nodes = [];
    while (walk.nextNode()) nodes.push(walk.currentNode);
    for (const t of nodes) {
      const s = t.nodeValue; let last = 0, m, frag = document.createDocumentFragment(); RE.lastIndex = 0;
      while ((m = RE.exec(s))) {
        if (m.index > last) frag.appendChild(document.createTextNode(s.slice(last, m.index)));
        const a = document.createElement('a'); a.className = 'iw'; a.textContent = m[0];
        a.href = 'read.html#' + encodeURIComponent('P:' + id + '~' + k + '~' + n++); a.title = 'Study this word';
        frag.appendChild(a); last = m.index + m[0].length;
      }
      if (last < s.length) frag.appendChild(document.createTextNode(s.slice(last)));
      t.replaceWith(frag);
    }
  }
  function run() {
    const ft = document.getElementById('ft-body'); if (!ft || ft.dataset.w === location.hash) return;
    const vt = ft.querySelector('.vt'); if (!vt) return;
    ft.dataset.w = location.hash; const id = location.hash.replace(/^#e-/, '').replace(/-/g, '.');
    for (const n of vt.querySelectorAll('span.n')) { const d = n.nextElementSibling; if (d && !d.querySelector('.empty')) wrap(d, n.textContent.replace(':', '.'), id); }
  }
  new MutationObserver(run).observe(document.documentElement, { childList: true, subtree: true });
  const st = document.createElement('style'); st.textContent = 'a.iw{color:inherit;text-decoration:none;border-radius:3px}a.iw:hover{background:#e4e8f4;text-decoration:underline}';
  document.head.appendChild(st);
})();
