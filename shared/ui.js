/* Shared page behaviours: word-by-word reveal on scroll, Lausanne clock, loader. */
(function () {
  // Split .reveal paragraphs into words that light up as the block scrolls past.
  const blocks = [...document.querySelectorAll('.reveal')];
  blocks.forEach(b => {
    b.innerHTML = b.textContent.trim().split(/\s+/).map(w => '<span class="w">' + w + '</span>').join(' ');
  });
  function onScroll() {
    const vh = innerHeight;
    blocks.forEach(b => {
      const r = b.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (r.height + vh * .35)));
      const ws = b.querySelectorAll('.w'), lit = Math.round(p * ws.length);
      ws.forEach((w, i) => w.classList.toggle('on', i < lit));
    });
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Clock, Lausanne time.
  const clk = document.querySelectorAll('[data-clock]');
  const fmt = new Intl.DateTimeFormat('fr-CH', { timeZone: 'Europe/Zurich', hour: '2-digit', minute: '2-digit', second: '2-digit' });
  const tick = () => clk.forEach(c => c.textContent = fmt.format(new Date()));
  if (clk.length) { tick(); setInterval(tick, 1000); }

  // Loader: counts to 100 % then lifts.
  const ld = document.querySelector('.loader');
  if (ld) {
    const n = ld.querySelector('.pct'); let v = 0;
    const t = setInterval(() => {
      v = Math.min(100, v + Math.ceil(Math.random() * 9));
      n.textContent = String(v).padStart(3, '0') + '%';
      ld.style.setProperty('--p', v + '%');
      if (v === 100) { clearInterval(t); setTimeout(() => ld.classList.add('done'), 250); }
    }, 45);
  }
})();
