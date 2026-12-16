/* MUNDO VIVO wiki · comportamiento común. Sin dependencias ni red. [Claude] */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  // menú móvil
  $('.wk-burger')?.addEventListener('click', () => document.body.classList.toggle('nav-open'));
  document.addEventListener('click', e => { if (document.body.classList.contains('nav-open') && !e.target.closest('.wk-side') && !e.target.closest('.wk-burger')) document.body.classList.remove('nav-open'); });
  // tabla de contenidos
  const toc = $('.wk-toc nav');
  if (toc) {
    const hs = $$('.wk-article h2[id]');
    if (hs.length < 2) $('.wk-toc').remove();
    else {
      toc.innerHTML = hs.map(h => `<a href="#${h.id}">${h.textContent}</a>`).join('');
      const links = $$('a', toc);
      const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) links.forEach(l => l.classList.toggle('on', l.getAttribute('href') === '#' + en.target.id)); }), { rootMargin: '-80px 0px -70% 0px' });
      hs.forEach(h => io.observe(h));
    }
  }
  // pestañas
  $$('.tabs').forEach(t => {
    const btns = $$('.tabs-nav button', t), panes = $$('.tabs-pane', t);
    const pick = i => { btns.forEach((b, j) => b.setAttribute('aria-selected', j === i)); panes.forEach((p, j) => p.classList.toggle('on', j === i)); };
    btns.forEach((b, i) => b.addEventListener('click', () => pick(i))); pick(0);
  });
  // filtros de galería
  $$('[data-filters]').forEach(box => {
    const target = $(box.dataset.filters);
    $$('button', box).forEach(b => b.addEventListener('click', () => {
      $$('button', box).forEach(x => x.setAttribute('aria-pressed', x === b));
      $$('.shot', target).forEach(s => s.classList.toggle('hide', b.dataset.f !== '*' && s.dataset.cat !== b.dataset.f));
    }));
  });
  // mapa interactivo
  $$('.mapwrap').forEach(w => {
    const pins = $$('.pin', w), info = $('.mapinfo', w);
    const show = p => {
      pins.forEach(x => x.classList.toggle('on', x === p));
      const d = p.dataset;
      info.innerHTML = `<div class="chips"><span class="chip ${d.tone || 'copper'}">${d.kind || ''}</span>${d.canon ? '<span class="chip warn">nombre del concept, no canónico</span>' : ''}</div><h3 style="margin-top:0">${d.title}</h3><p>${d.text}</p>${d.more ? `<p class="small">${d.more}</p>` : ''}`;
    };
    pins.forEach(p => p.addEventListener('click', () => show(p)));
    $$('[data-pinfilter] button', w).forEach(b => b.addEventListener('click', () => {
      $$('[data-pinfilter] button', w).forEach(x => x.setAttribute('aria-pressed', x === b));
      pins.forEach(p => { const tip = p.nextElementSibling; const hide = b.dataset.f !== '*' && p.dataset.group !== b.dataset.f; p.classList.toggle('hide', hide); if (tip) tip.style.display = hide ? 'none' : ''; });
    }));
    const first = pins.find(p => p.dataset.first); if (first) show(first);
  });
  // búsqueda
  const input = $('.wk-search input'), box = $('.wk-results');
  if (input && box && window.WIKI_INDEX) {
    const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    const idx = window.WIKI_INDEX.map(p => ({ ...p, n: norm(p.t + ' ' + p.d + ' ' + p.x) }));
    let sel = -1;
    const run = () => {
      const q = norm(input.value.trim()); sel = -1;
      if (q.length < 2) { box.classList.remove('on'); return; }
      const words = q.split(/\s+/);
      const hits = idx.map(p => { let sc = 0; for (const w of words) { if (!p.n.includes(w)) return null; sc += norm(p.t).includes(w) ? 8 : 1; } return { p, sc }; }).filter(Boolean).sort((a, b) => b.sc - a.sc).slice(0, 8);
      box.innerHTML = hits.length ? hits.map(({ p }) => {
        const i = norm(p.x).indexOf(words[0]); const snip = i >= 0 ? p.x.slice(Math.max(0, i - 50), i + 90) : p.d;
        return `<a href="${p.u}"><b>${p.i} ${p.t}</b><span>${snip.replace(/</g, '&lt;')}…</span></a>`; }).join('') : '<a><b>Sin resultados</b><span>Prueba con otra palabra.</span></a>';
      box.classList.add('on');
    };
    input.addEventListener('input', run);
    input.addEventListener('keydown', e => {
      const as = $$('a[href]', box);
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + as.length) % Math.max(1, as.length); as.forEach((a, i) => a.classList.toggle('sel', i === sel)); }
      else if (e.key === 'Enter') { (as[sel] || as[0])?.click(); location.href = (as[sel] || as[0])?.href || location.href; }
      else if (e.key === 'Escape') { box.classList.remove('on'); input.blur(); }
    });
    document.addEventListener('click', e => { if (!e.target.closest('.wk-search')) box.classList.remove('on'); });
    document.addEventListener('keydown', e => { if (e.key === '/' && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); input.focus(); } });
  }
})();
