import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

TPL = r'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Collectif Murmure — {label}</title>
<meta name="description" content="Collectif Murmure, collectif de DJ à Lausanne. Variante {label}.">
<link rel="icon" href="../shared/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600&family=Silkscreen:wght@400;700&family=Space+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../shared/base.css">
<style>{css}</style>
</head>
<body class="{cls}">
{loader}
<div class="corners" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<div class="side l" aria-hidden="true">CM-26</div><div class="side r" aria-hidden="true">{label}</div>

<header class="nav">
  <span class="tick">Lausanne</span>
  <span class="tick">{tag}</span>
  <div class="menu">
    <img class="mark" src="../shared/logo.png" alt="">
    <ul>
      <li><a class="cur" href="#top">Index</a></li><li><a href="#agenda">Agenda</a></li>
      <li><a href="#collectif">Collectif</a></li><li><a href="#residents">Résidents</a></li>
      <li><a href="#ecouter">Écouter</a></li><li><a href="#contact">Contact</a></li>
    </ul>
    <span class="clock" data-clock>--:--:--</span>
  </div>
</header>

<main id="top">
  <section class="hero">
    <canvas id="fx" aria-label="Logo Collectif Murmure, déformé par la souris"></canvas>
    <div class="h-text">
      <h1>{headline}</h1>
      <p class="bracket">Des DJ sets qui montent doucement et ne redescendent pas. House, minimal, techno : on joue pour les pistes qui restent jusqu'à la fermeture.</p>
    </div>
    <div class="foot"><span>↓ Scroll</span><span>2026 [C]</span></div>
  </section>

  <div class="marquee" aria-hidden="true"><div class="track">{marquee}</div></div>

  <section id="collectif" class="sec">
    <div class="sec-head"><h2>Collectif</h2>
      <p class="reveal">Murmure est né à Lausanne. Un groupe d'amis derrière les platines, quelques soirées qui ont débordé, et l'envie de faire danser la ville à voix basse, puis de plus en plus fort.</p>
    </div>
    <div class="cols">
      <div><h3>Origine</h3><p>[À compléter] Quand et comment le collectif s'est formé, les premières soirées, les premiers lieux.</p></div>
      <div><h3>Le son</h3><p>[À compléter] Les genres joués, les influences, ce qui fait une soirée Murmure.</p></div>
      <div><h3>Aujourd'hui</h3><p>Des soirées dans les bars et clubs lausannois, des collaborations (EHL WaterSport Committee, Le Bleu Lézard), et la suite à venir.</p></div>
    </div>
  </section>

  <section id="agenda" class="sec">
    <div class="sec-head"><h2>Agenda</h2><p class="reveal">Les prochaines dates tombent d'abord sur Instagram. Restez près des enceintes.</p></div>
    <div class="events">
      <article class="ev next"><time>À venir</time><div><h3>Prochaine date</h3><p>Lieu et line-up bientôt annoncés</p></div><a class="btn st" href="https://www.instagram.com/collectifmurmure/" target="_blank" rel="noopener">Me prévenir</a></article>
      <article class="ev past"><time>15.05.25</time><div><h3>Le Bleu Lézard</h3><p>Thirsty Thursday · 22:00 – 02:00 · entrée libre · Rue Enning 10, Lausanne</p></div><span class="st">Archive</span></article>
      <article class="ev past"><time>01.05.25</time><div><h3>La Rincette</h3><p>Murmure × EHL WaterSport Committee · Pyramides de Vidy, Lausanne</p></div><span class="st">Archive</span></article>
    </div>
  </section>

  <section id="residents" class="sec light">
    <div class="sec-head"><h2>Résidents</h2><p>[À compléter] Noms, photos et styles des DJ du collectif.</p></div>
    <div class="crew">
      <figure><div class="ph">R1</div><figcaption><b>DJ 1</b><span>R-01 · House / Minimal</span></figcaption></figure>
      <figure><div class="ph">R2</div><figcaption><b>DJ 2</b><span>R-02 · Techno</span></figcaption></figure>
      <figure><div class="ph">R3</div><figcaption><b>DJ 3</b><span>R-03 · Disco / Edits</span></figcaption></figure>
      <figure><div class="ph">R4</div><figcaption><b>DJ 4</b><span>R-04 · Breaks</span></figcaption></figure>
    </div>
  </section>

  <section id="ecouter" class="sec">
    <div class="sec-head"><h2>Écouter</h2><p class="reveal">Les sets et playlists de nos artistes, en attendant la prochaine soirée.</p></div>
    <div class="player">
      <span class="play">▶</span>
      <div class="wave" aria-hidden="true">{wave}</div>
      <span class="btn" aria-disabled="true">SoundCloud [bientôt]</span>
    </div>
  </section>

  <section id="contact" class="sec">
    <div class="sec-head"><h2>Contact</h2><p></p></div>
    <div class="links">
      <a href="mailto:info@collectifmurmure.ch"><small>Bookings</small><b>info@collectifmurmure.ch</b><small>↗</small></a>
      <a href="https://www.instagram.com/collectifmurmure/" target="_blank" rel="noopener"><small>Instagram</small><b>@collectifmurmure</b><small>↗</small></a>
      <a aria-disabled="true"><small>Billetterie</small><b>Bientôt</b><small>—</small></a>
    </div>
  </section>
</main>

<footer><span>Collectif Murmure © 2026</span><span>Ébauche · {label}</span><span data-clock></span></footer>

<script src="../shared/ui.js"></script>
<script src="../shared/fx.js"></script>
<script>
const logo = new Image(); logo.src = '../shared/logo.png';
const ready = Promise.all([new Promise(r => {{ logo.onload = r; logo.onerror = r; }}), document.fonts.ready]);
MurmureFX(document.getElementById('fx'), {{ ready, {fxopts}
  draw(c, w, h) {{
{draw}
  }}
}});
</script>
</body>
</html>
'''

WAVE = ''.join(f'<i style="animation-delay:-{(i*37)%120/100:.2f}s"></i>' for i in range(48))

V = {
  'v1': dict(
    label='Signal', tag='Dans le noir', cls='v1',
    headline='Le collectif DJ qui murmure à l\'oreille des nuits lausannoises.',
    marquee=' '.join(['<span>murmure</span>'] * 8),
    loader='<div class="loader" aria-hidden="true"><div class="bar"><span class="pct">000%</span></div></div>',
    fxopts='grid: 34,',
    css='',
    draw='''    c.fillStyle = '#0a0a0a'; c.fillRect(0, 0, w, h);
    const s = Math.min(w, h) * .62;
    c.globalAlpha = .9; c.drawImage(logo, (w - s) / 2, (h - s) / 2 - h * .08, s, s); c.globalAlpha = 1;
    const g = c.createRadialGradient(w / 2, h / 2, s * .2, w / 2, h / 2, Math.max(w, h) * .7);
    g.addColorStop(0, 'rgba(10,10,10,0)'); g.addColorStop(1, 'rgba(10,10,10,.85)');
    c.fillStyle = g; c.fillRect(0, 0, w, h);''',
  ),
  'v2': dict(
    label='Holo', tag='Iridescent', cls='v2',
    headline='murmure joue pour celles et ceux qui restent jusqu\'à la fermeture.',
    marquee=' '.join(['<span>murmure</span><span>✶</span>'] * 6),
    loader='', fxopts='grid: 26, amount: .09,',
    css='''
:root { --bg: #0b0a0f; --bg2: #15131c; --ink: #efeaf7; --mute: #7d7690; --line: #2a2634; --accent: #c8a6ff; --light-bg: #ece6f6; --light-ink: #110e18; }
body { text-transform: none; letter-spacing: .01em; }
.nav, .side, .hero .foot, footer, .cols h3, .sec-head h2, .ev .st, .btn, .crew figcaption span { text-transform: uppercase; }
.hero h1 { font: 500 clamp(30px, 4.6vw, 72px)/.95 var(--brand); letter-spacing: -.035em; text-indent: 0; text-align: left; text-align-last: left; color: #0b0a0f; }
.reveal { font: 500 clamp(24px, 3.2vw, 46px)/1.02 var(--brand); letter-spacing: -.03em; text-align: left; text-align-last: left; }
.reveal .w { color: #2f2b3a; } .reveal .w.on { background: linear-gradient(100deg,#9fd8ff,#c8a6ff,#ff9fd6,#ffe3a8); -webkit-background-clip: text; background-clip: text; color: transparent; }
.ev h3, .ev time, .links b, .crew .ph { font-family: var(--brand); font-weight: 600; letter-spacing: -.02em; }
.ev time { font-size: 20px; }
.ev, .player { border-radius: 14px; }
.marquee .track { color: #2c2836; } .marquee .track span:nth-child(4n+1) { filter: none; color: transparent; -webkit-text-stroke: 1px #8a7fb0; }
.hero .bracket { color: #0b0a0f; } .hero .bracket::before, .hero .bracket::after { border-color: #0b0a0f; }
.hero .foot, .nav > .tick { color: #0b0a0f; }
.menu { background: rgba(11,10,15,.8); color: #efeaf7; }
.crew .ph { background: linear-gradient(140deg,#cfe9ff,#e3d3ff 45%,#ffd3ec 75%,#fff0cf); color: rgba(17,14,24,.35); border-radius: 10px; }
.wave i { background: linear-gradient(#c8a6ff, #ff9fd6); }
.menu { border-radius: 10px; }
''',
    draw='''    const bands = ['#9fd8ff', '#c8a6ff', '#ff9fd6', '#ffe3a8', '#9fffe0', '#b7c4ff'];
    const g = c.createLinearGradient(0, 0, w, h);
    bands.forEach((b, i) => g.addColorStop(i / (bands.length - 1), b));
    c.fillStyle = g; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 7; i++) {
      const x = w * ((i * 0.37 + .1) % 1), y = h * ((i * 0.53 + .2) % 1), r = Math.max(w, h) * (.25 + (i % 3) * .1);
      const rg = c.createRadialGradient(x, y, 0, x, y, r);
      rg.addColorStop(0, bands[(i + 2) % bands.length] + 'cc'); rg.addColorStop(1, bands[(i + 2) % bands.length] + '00');
      c.fillStyle = rg; c.fillRect(0, 0, w, h);
    }
    c.fillStyle = 'rgba(11,10,15,.92)';
    c.font = '600 100px Montserrat'; const fs = Math.min(100 * w * .84 / c.measureText('murmure').width, h * .42);
    c.font = '600 ' + Math.round(fs) + 'px Montserrat';
    c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText('murmure', w / 2, h * .36);''',
  ),
  'v3': dict(
    label='Papier', tag='Blanc cassé', cls='v3',
    headline='Murmure. DJ sets, soirées et bruits de fond depuis Lausanne.',
    marquee=' '.join(['<span>murmure</span>'] * 8),
    loader='<div class="loader" aria-hidden="true"><div class="bar"><span class="pct">000%</span></div></div>',
    fxopts='grid: 40, amount: .05,',
    css='''
:root { --bg: #e6e6e3; --bg2: #dcdcd8; --ink: #0d0d0d; --mute: #85857f; --line: #c4c4bf; --accent: #c13243; --light-bg: #0d0d0d; --light-ink: #e6e6e3; }
body::after { background: repeating-linear-gradient(to bottom, rgba(0,0,0,.03) 0 1px, transparent 1px 3px); }
.reveal .w { color: #c2c2bd; } .reveal .w.on { color: var(--ink); }
.marquee .track { color: #c9c9c4; } .marquee .track span:nth-child(2n) { color: var(--ink); }
.menu .mark { filter: grayscale(1) contrast(1.4) invert(1); }
.ev.next { background: var(--ink); color: var(--bg); } .ev.next p { color: #9a9a95; }
.crew .ph { background: #1d1d1d; color: #555; }
.crew figure::before, .crew figure::after { border-color: #555; }
.light .crew figcaption span { color: #8a8a85; }
.loader .pct { color: var(--ink); } .loader .bar::before { background: var(--accent); }
.wave i { background: var(--ink); }
.hero h1 { color: var(--ink); }
''',
    draw='''    c.fillStyle = '#e6e6e3'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#0d0d0d';
    c.font = '600 100px Montserrat'; const fs = Math.min(100 * w * .88 / c.measureText('murmure').width, h * .42);
    c.font = '600 ' + Math.round(fs) + 'px Montserrat';
    c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText('murmure', w / 2, h * .36);
    const s = Math.min(w, h) * .2;
    c.save(); c.filter = 'grayscale(1) contrast(1.3)';
    c.beginPath(); c.arc(w * .86, h * .12 + s / 2, s / 2, 0, 7); c.clip();
    c.drawImage(logo, w * .86 - s / 2, h * .12, s, s); c.restore();
    c.fillStyle = '#c13243'; c.fillRect(w * .06, h * .58, w * .12, 6);''',
  ),
}

for k, v in V.items():
    out = TPL.format(wave=WAVE, **v)
    (ROOT / k).mkdir(exist_ok=True)
    (ROOT / k / 'index.html').write_text(out)
    print(k, len(out))
