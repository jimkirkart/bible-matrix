/* Reader reports, on computers only: a right-click opens a menu with three kinds of report (text issue, website
   bug, feature request), each with its own short form. The report is sent to a Google Form (report-config.js);
   the script attached to that form opens the GitHub issue (integrations/report-relay/). Shift + right-click opens the
   browser's own menu. Phones and tablets are unaffected. */
(function () {
  const NAMES = {Gen:'Genesis',Exod:'Exodus',Lev:'Leviticus',Num:'Numbers',Deut:'Deuteronomy',Josh:'Joshua',Judg:'Judges',Ruth:'Ruth','1Sam':'1 Samuel','2Sam':'2 Samuel','1Kgs':'1 Kings','2Kgs':'2 Kings','1Chr':'1 Chronicles','2Chr':'2 Chronicles',Ezra:'Ezra',Neh:'Nehemiah',Esth:'Esther',Job:'Job',Ps:'Psalms',Prov:'Proverbs',Eccl:'Ecclesiastes',Song:'Song of Songs',Isa:'Isaiah',Jer:'Jeremiah',Lam:'Lamentations',Ezek:'Ezekiel',Dan:'Daniel',Hos:'Hosea',Joel:'Joel',Amos:'Amos',Obad:'Obadiah',Jonah:'Jonah',Mic:'Micah',Nah:'Nahum',Hab:'Habakkuk',Zeph:'Zephaniah',Hag:'Haggai',Zech:'Zechariah',Mal:'Malachi',
    Matt:'Matthew',Mark:'Mark',Luke:'Luke',John:'John',Acts:'Acts',Rom:'Romans','1Cor':'1 Corinthians','2Cor':'2 Corinthians',Gal:'Galatians',Eph:'Ephesians',Phil:'Philippians',Col:'Colossians','1Thess':'1 Thessalonians','2Thess':'2 Thessalonians','1Tim':'1 Timothy','2Tim':'2 Timothy',Titus:'Titus',Phlm:'Philemon',Heb:'Hebrews',Jas:'James','1Pet':'1 Peter','2Pet':'2 Peter','1John':'1 John','2John':'2 John','3John':'3 John',Jude:'Jude',Rev:'Revelation',
    Tob:'Tobit',Jdt:'Judith',EsthGk:'Esther (Greek)',Wis:'Wisdom',Sir:'Sirach',Bar:'Baruch',EpJer:'Letter of Jeremiah',PrAzar:'Prayer of Azariah',Sus:'Susanna',Bel:'Bel and the Dragon','1Macc':'1 Maccabees','2Macc':'2 Maccabees','1Esd':'1 Esdras',PrMan:'Prayer of Manasseh',Ps151:'Psalm 151','3Macc':'3 Maccabees','4Macc':'4 Maccabees','2Esd':'2 Esdras','1En':'1 Enoch',Jub:'Jubilees'};
  const KINDS = {
    text: {menu: 'Report a text issue', title: 'Report a text issue'},
    bug: {menu: 'Report a website bug', title: 'Report a website bug'},
    feature: {menu: 'Request a feature', title: 'Request a feature'}
  };
  const desktop = () => matchMedia('(hover: hover) and (pointer: fine) and (min-width: 761px)').matches;
  const json = u => fetch(u).then(r => { if (!r.ok) throw new Error(u); return r.json(); });
  const clean = s => String(s || '').replace(/\s+/g, ' ').trim();
  const el = (tag, props, ...kids) => { const e = Object.assign(document.createElement(tag), props || {}); e.append(...kids); return e; };

  const css = `
#rpm{position:fixed;z-index:2147483000;min-width:220px;padding:4px;background:var(--bg,#fff);color:var(--ink,#16181d);border:1px solid var(--rule,var(--line,#ccc));border-radius:6px;box-shadow:0 6px 22px rgba(0,0,0,.2);font:15px 'Source Sans 3',system-ui,sans-serif}
#rpm button{display:block;width:100%;padding:8px 12px;border:0;border-radius:4px;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}
#rpm button:hover,#rpm button:focus{background:color-mix(in srgb,var(--acc,#2b3a67) 14%,transparent);outline:none}
#rpm small{display:block;margin-top:4px;padding:6px 12px 4px;border-top:1px solid var(--rule,var(--line,#ccc));color:var(--mute,#5d626b);font-size:12px}
#rpd{box-sizing:border-box;width:min(620px,94vw);max-height:92vh;overflow:auto;padding:20px 24px;background:var(--bg,#fff);color:var(--ink,#16181d);border:1px solid var(--rule,var(--line,#ccc));border-radius:8px;font:15px/1.45 'Source Sans 3',system-ui,sans-serif}
#rpd::backdrop{background:rgba(0,0,0,.4)}
#rpd h2{margin:0 0 4px;font:600 22px/1.25 'Source Serif 4',Georgia,serif}
#rpd p{margin:4px 0}
#rpd label,#rpd .rpl{display:block;margin:14px 0 4px;font-weight:600}
#rpd textarea{box-sizing:border-box;width:100%;padding:8px;border:1px solid var(--rule,var(--line,#ccc));border-radius:4px;background:var(--bg,#fff);color:inherit;font:inherit;resize:vertical}
#rpd textarea:focus-visible,#rpd button:focus-visible,#rpx:focus-visible{outline:2px solid var(--acc,#2b3a67);outline-offset:1px}
#rpx{max-height:190px;overflow:auto;padding:8px 12px;border:1px solid var(--rule,var(--line,#ccc));border-radius:4px;font:16px/1.55 'Source Serif 4',Georgia,serif;user-select:text;cursor:text}
#rpx p{margin:0 0 6px}#rpx .o{font-family:'Source Serif 4','Noto Serif','Noto Serif Hebrew',serif}
#rpx i{font:600 11px 'Source Sans 3',sans-serif;color:var(--mute,#5d626b);user-select:none;margin-inline-end:4px}
#rpd [hidden]{display:none!important}#rpq{display:flex;gap:10px;align-items:baseline;margin-top:6px}#rpq span{flex:1;min-width:0;overflow-wrap:anywhere;max-height:90px;overflow:auto}
#rpd .rpn{margin-top:14px;color:var(--mute,#5d626b);font-size:14px}
#rpd .rpe{color:var(--flag,#9b2c2c);font-weight:600}
#rpd .rpb{display:flex;justify-content:flex-end;gap:8px;margin-top:14px}
#rpd button{min-height:36px;padding:0 14px;border:1px solid var(--acc,#2b3a67);border-radius:4px;background:none;color:var(--acc,#2b3a67);font:600 15px 'Source Sans 3',system-ui,sans-serif;cursor:pointer}
#rpd button[type=submit]{background:var(--acc,#2b3a67);color:var(--bg,#fff)}
#rpd button[disabled]{opacity:.5;cursor:default}
#rpq button{min-height:28px;padding:0 10px;font-size:13px}`;

  // ---------- which passage, verse and block of text lie under the pointer
  function locate(t) {
    const near = s => t.closest && t.closest(s);
    let book = '', verse = '', id = '', m;
    const isId = s => /^\w+\.\d+\.\d+[a-z]*$/.test(s || '');
    const w = near('[data-eng]') || (near('.vl') && near('.vl').querySelector('[data-eng]'));
    if (w) [book, verse] = w.dataset.eng.split('|');
    else if (m = near('.w[data-v]')) { book = m.dataset.b; verse = m.dataset.v; }
    const vl = near('.vl');
    if (vl && vl.dataset.k) verse = vl.dataset.k;
    if (vl && isId(vl.dataset.mx)) { id = vl.dataset.mx; book = id.split('.')[0]; }
    if (vl && !verse && near('a.rec')) verse = clean((vl.querySelector('.vn') || {}).textContent).replace(':', '.');
    if (!id) for (let e = t; e && e.getAttribute; e = e.parentNode) {
      const A = n => e.getAttribute(n) || '', h = A('href').split('#')[1] || '';
      const c = [A('data-id'), A('data-k'), ...[A('data-h'), A('data-go'), h].map(x => x.replace(/^P:/, '').replace(/^e-(.+)$/, (_, y) => y.replace(/-/g, '.')))].find(isId);
      if (c) { id = c; break; }
    }
    const side = near('#cmpv section');
    if (side) { // the two columns below the graph
      const a = side.querySelector('header a[href*="#P:"]'); if (a) id = a.getAttribute('href').split('#P:')[1];
      const p = near('.bd p'); if (p) { let h = p; while (h && h.tagName !== 'H4') h = h.previousElementSibling; book = id.split('.')[0]; if (h) verse = h.textContent.split(' ').pop() + '.' + clean(p.firstElementChild.textContent); if (!p.classList.contains('hit')) id = ''; }
    }
    const page = location.pathname.split('/').pop() || 'index.html', hash = decodeURIComponent(location.hash.slice(1));
    const vt = near('#det .vt > *');
    if (vt) verse = clean((vt.classList.contains('n') ? vt : vt.previousElementSibling).textContent).replace(':', '.');
    if (!id && near('#det') && (m = hash.match(/^e-(.+)$/))) id = m[1].replace(/-/g, '.');
    let place = '';
    if (!id && !book && /^(read|graph)\.html$/.test(page) && window.lkPlace) {
      place = (near('#main [data-h]') || {dataset: {}}).dataset.h || window.lkPlace(); // a part listed on the page, else the unit shown
      if (m = place.match(/^P:(.+)$/)) id = m[1];
    }
    if (id && !book) book = id.split('.')[0];
    const heading = document.querySelector('#main > h2') || document.querySelector('main h1, header h1');
    let where = '';
    if (m = place.match(/^H:(.+)\.(\d+)$/)) where = (NAMES[m[1]] || m[1]) + ' ' + m[2];
    else if (m = place.match(/^B:(.+)$/)) where = NAMES[m[1]] || m[1];
    else if (!id && !verse) where = clean(heading ? heading.textContent : document.title);
    const entry = near('section[id],li[id]'), eh = entry && entry.querySelector('h2,h3'); // a glossary entry
    if (where && eh) where += ': ' + clean(eh.textContent);
    const b = !vl && !vt && !near('button.w') && near('.kid,.pm,.syn,.claim,.xw,.gl,.row,.rec,.occ,.vtx,dd,li,p,td,blockquote,h1,h2,h3');
    return {book, verse, id, where, block: b && !near('svg') ? clean(b.innerText).replace(/^[+\u2212] /, '').slice(0, 3000) : '', original: !!near('.xw,.he,.gr')};
  }

  // The verses of the passage, and its reference in words.
  async function passage(at) {
    if (!at.book) return {label: at.where, verses: []};
    const name = NAMES[at.book] || at.book;
    const [M, T] = await Promise.all([json('data/navmap.json'), json('data/text/' + at.book + '.json')]);
    const all = []; for (const c of Object.keys(M[at.book] || {})) for (const [v, id] of M[at.book][c]) all.push([c + '.' + v, id]);
    if (!at.id && at.verse) at.id = (all.find(x => x[0] === at.verse) || [])[1] || '';
    let keys = all.filter(x => x[1] === at.id).map(x => x[0]);
    if (at.verse && !keys.includes(at.verse)) keys = [at.verse];
    const c = k => k.replace('.', ':'), a = keys[0], z = keys[keys.length - 1];
    const range = !a ? '' : a === z ? c(a) : a.split('.')[0] === z.split('.')[0] ? c(a) + '–' + z.split('.')[1] : c(a) + '–' + c(z);
    const label = at.verse ? `${name} ${c(at.verse)}` + (range && a !== z ? ` (passage ${range})` : '') : `${name} ${range}`.trim();
    return {label, verses: keys.map(k => [c(k), ...(T[k] || [])])};
  }

  // ---------- the menu
  let menu = null;
  function closeMenu() { if (menu) { menu.remove(); menu = null; } }
  function openMenu(x, y, target) {
    closeMenu();
    const back = document.activeElement, picked = clean(getSelection());
    menu = el('div', {id: 'rpm'}); menu.setAttribute('role', 'menu'); menu.setAttribute('aria-label', 'Report to the project');
    const at = locate(target);
    for (const k in KINDS) {
      const b = el('button', {type: 'button', textContent: KINDS[k].menu});
      b.setAttribute('role', 'menuitem');
      b.onclick = () => { closeMenu(); openForm(k, at, picked); };
      menu.append(b);
    }
    menu.append(el('small', {textContent: 'Shift + right-click: browser menu'}));
    document.body.append(menu);
    const r = menu.getBoundingClientRect();
    menu.style.left = Math.max(4, Math.min(x, innerWidth - r.width - 4)) + 'px';
    menu.style.top = Math.max(4, Math.min(y, innerHeight - r.height - 4)) + 'px';
    const items = [...menu.querySelectorAll('button')];
    items[0].focus({preventScroll: true});
    menu.addEventListener('keydown', ev => {
      const i = items.indexOf(document.activeElement);
      if (ev.key === 'ArrowDown') items[(i + 1) % items.length].focus();
      else if (ev.key === 'ArrowUp') items[(i + items.length - 1) % items.length].focus();
      else if (ev.key === 'Escape' || ev.key === 'Tab') { closeMenu(); if (back && back.focus) back.focus({preventScroll: true}); }
      else return;
      ev.preventDefault(); ev.stopPropagation();
    });
  }

  // ---------- the forms
  const draft = {}; // what was typed into a form that was closed without sending
  async function openForm(kind, at, picked) {
    const old = document.getElementById('rpd'); if (old) old.remove();
    const d = el('dialog', {id: 'rpd'}), form = el('form', {noValidate: true});
    d.setAttribute('aria-labelledby', 'rph');
    form.append(el('h2', {id: 'rph', textContent: KINDS[kind].title}));
    const saved = draft[kind] || {}, areas = {};
    const area = (key, label, rows, max, hint) => {
      const t = el('textarea', {id: 'rp-' + key, rows, maxLength: max, placeholder: hint || '', value: saved[key] || ''});
      form.append(el('label', {htmlFor: t.id, textContent: label}), t); areas[key] = t; return t;
    };
    let selected = '', label = '', off = () => {};
    if (kind === 'text') {
      const ref = el('p', {textContent: 'Finding the passage…'}), box = el('div', {id: 'rpx', tabIndex: 0}), q = el('div', {id: 'rpq', hidden: true}), qs = el('span'), qb = el('button', {type: 'button', textContent: 'Clear'});
      const title = el('div', {className: 'rpl', id: 'rpxl', textContent: 'Select the wording that is at fault, if it can be singled out'});
      box.setAttribute('role', 'group'); box.setAttribute('aria-labelledby', 'rpxl');
      q.append(qs, qb); form.append(ref, title, box, q);
      const set = s => { selected = clean(s).slice(0, 1000); q.hidden = !selected; qs.textContent = 'Selected: “' + selected + '”'; };
      qb.onclick = () => { getSelection().removeAllRanges(); set(''); };
      const sel = () => { const s = getSelection(); if (s.rangeCount && !s.isCollapsed && box.contains(s.anchorNode) && box.contains(s.focusNode)) set(s.toString()); };
      document.addEventListener('selectionchange', sel); off = () => document.removeEventListener('selectionchange', sel);
      set(picked);
      passage(at).catch(() => ({label: at.where || at.id || clean(document.title), verses: []})).then(p => {
        label = p.label; ref.textContent = label;
        const row = (n, t, o) => { const x = el('p', {className: o ? 'o' : '', dir: 'auto'}, el('i', {textContent: n}), t); return x; };
        if (at.block) box.append(el('p', {dir: 'auto', textContent: at.block}));
        const en = p.verses.filter(v => v[2]).map(v => row(v[0], v[2])), or = p.verses.filter(v => v[1]).map(v => row(v[0], v[1], true));
        box.append(...(at.original ? [...or, ...en] : [...en, ...or]));
        if (!box.childNodes.length) box.hidden = title.hidden = true;
        const v = at.verse && [...box.querySelectorAll('i')].find(i => i.textContent === at.verse.replace('.', ':'));
        if (v) box.scrollTop = v.parentNode.offsetTop - box.offsetTop - 8;
      });
      area('what', 'What is wrong with the text?', 5, 5000);
    } else if (kind === 'bug') {
      area('what', 'What went wrong, and what should have happened?', 4, 5000);
      area('steps', 'Steps that make it happen again', 5, 3000, '1. Open …\n2. Select …\n3. …');
    } else area('what', 'What should the website be able to do, and how would it help?', 6, 5000);
    form.append(el('p', {className: 'rpn', textContent: 'The report is published on the project’s public issue list on GitHub. No account is needed. Please leave out names, addresses and other personal details.' + (kind === 'bug' ? ' The page address, browser version and window size are included.' : ' The page address is included.')}));
    const msg = el('p', {className: 'rpe'}); msg.setAttribute('role', 'alert');
    const cancel = el('button', {type: 'button', textContent: 'Cancel'}), send = el('button', {type: 'submit', textContent: 'Send'});
    form.append(msg, el('div', {className: 'rpb'}, cancel, send));
    d.append(form); document.body.append(d);
    let sent = false;
    d.addEventListener('close', () => { off(); if (!sent) { draft[kind] = {}; for (const k in areas) draft[kind][k] = areas[k].value; } d.remove(); });
    d.addEventListener('keydown', ev => ev.stopPropagation());
    cancel.onclick = () => d.close();
    form.onsubmit = async ev => {
      ev.preventDefault(); msg.textContent = '';
      if (!areas.what.value.trim()) { msg.textContent = 'Please describe the ' + (kind === 'feature' ? 'feature' : 'problem') + ' before sending.'; areas.what.focus(); return; }
      const cfg = window.REPORT_FORM || {};
      if (!cfg.action) { msg.textContent = 'This copy of the website is not connected to the report form, so nothing was sent.'; return; }
      const values = {kind, passage: label, id: kind === 'text' ? at.id : '', selected, description: areas.what.value.trim(), steps: areas.steps ? areas.steps.value.trim() : '',
        page: (location.pathname.split('/').pop() || 'index.html') + location.hash, browser: kind === 'bug' ? `${navigator.userAgent}; window ${innerWidth} × ${innerHeight}` : ''};
      const body = new URLSearchParams(); for (const k in values) if (values[k] && cfg.fields[k]) body.append(cfg.fields[k], values[k]);
      send.disabled = true; send.textContent = 'Sending…';
      try { await fetch(cfg.action, {method: 'POST', mode: 'no-cors', body}); }
      catch (_) { send.disabled = false; send.textContent = 'Send'; msg.textContent = 'The report could not be sent. Check the internet connection and try again.'; return; }
      sent = true; delete draft[kind];
      const ok = el('button', {type: 'button', textContent: 'Close'}); ok.onclick = () => d.close();
      const done = el('p', {textContent: 'The report has been sent. Thank you.'}); done.setAttribute('role', 'status');
      form.replaceChildren(el('h2', {id: 'rph', textContent: KINDS[kind].title}), done, el('div', {className: 'rpb'}, ok)); ok.focus();
    };
    d.showModal(); areas.what.focus();
  }

  document.head.append(el('style', {textContent: css}));
  document.addEventListener('contextmenu', ev => {
    if (menu && menu.contains(ev.target)) { ev.preventDefault(); return; }
    if (ev.shiftKey || !desktop() || !(ev.target instanceof Element) || ev.target.closest('input,textarea,select,[contenteditable],#rpd')) { closeMenu(); return; }
    ev.preventDefault();
    let x = ev.clientX, y = ev.clientY;
    if (!x && !y) { const r = ev.target.getBoundingClientRect(); x = r.left + 8; y = r.top + 8; }
    openMenu(x, y, ev.target);
  });
  document.addEventListener('pointerdown', ev => { if (menu && !menu.contains(ev.target)) closeMenu(); }, true);
  addEventListener('wheel', closeMenu, {passive: true});
  addEventListener('blur', closeMenu); addEventListener('resize', closeMenu); addEventListener('hashchange', closeMenu);
})();
