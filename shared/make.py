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
  draw(c, w, h, t) {{
{draw}
  }}
}});
</script>
</body>
</html>
'''

WAVE = ''.join(f'<i style="animation-delay:-{(i*37)%120/100:.2f}s"></i>' for i in range(48))

HOLO_BANDS = "const bands = ['#9fd8ff', '#c8a6ff', '#ff9fd6', '#ffe3a8', '#9fffe0', '#b7c4ff'];"

def fit_word(fill, k=.84, y=.36, extra=''):
    return f'''    c.font = '600 100px Montserrat'; const fs = Math.min(100 * w * {k} / c.measureText('murmure').width, h * .42);
    c.font = '600 ' + Math.round(fs) + 'px Montserrat';
    c.textAlign = 'center'; c.textBaseline = 'middle';
{extra}    c.fillStyle = {fill}; c.fillText('murmure', w / 2, h * {y});'''

HOLO_BG = f'''    {HOLO_BANDS}
    const g = c.createLinearGradient(0, 0, w, h);
    bands.forEach((b, i) => g.addColorStop(i / (bands.length - 1), b));
    c.fillStyle = g; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 7; i++) {{
      const x = w * ((i * 0.37 + .1 + Math.sin(t * .23 + i) * .08 * (t > 0)) % 1), y = h * ((i * 0.53 + .2 + Math.cos(t * .19 + i * 2) * .1 * (t > 0)) % 1), r = Math.max(w, h) * (.25 + (i % 3) * .1);
      const rg = c.createRadialGradient(x, y, 0, x, y, r);
      rg.addColorStop(0, bands[(i + 2) % bands.length] + 'cc'); rg.addColorStop(1, bands[(i + 2) % bands.length] + '00');
      c.fillStyle = rg; c.fillRect(0, 0, w, h);
    }}
'''

V2CSS = '''
:root { --bg: #0b0a0f; --bg2: #15131c; --ink: #efeaf7; --mute: #7d7690; --line: #2a2634; --accent: #c8a6ff; --light-bg: #ece6f6; --light-ink: #110e18;
  --holo: linear-gradient(100deg,#9fd8ff,#c8a6ff,#ff9fd6,#ffe3a8); }
body { text-transform: none; letter-spacing: .01em; }
.nav, .side, .hero .foot, footer, .cols h3, .sec-head h2, .ev .st, .btn, .crew figcaption span { text-transform: uppercase; }
.hero h1 { font: 500 clamp(30px, 4.6vw, 72px)/.95 var(--brand); letter-spacing: -.035em; text-indent: 0; text-align: left; text-align-last: left; color: #0b0a0f; }
.reveal { font: 500 clamp(24px, 3.2vw, 46px)/1.02 var(--brand); letter-spacing: -.03em; text-align: left; text-align-last: left; }
.reveal .w { color: #2f2b3a; } .reveal .w.on { background: var(--holo); -webkit-background-clip: text; background-clip: text; color: transparent; }
.ev h3, .ev time, .links b, .crew .ph { font-family: var(--brand); font-weight: 600; letter-spacing: -.02em; }
.ev time { font-size: 20px; }
.ev, .player { border-radius: 14px; }
.marquee .track { color: #2c2836; } .marquee .track span:nth-child(4n+1) { filter: none; color: transparent; -webkit-text-stroke: 1px #8a7fb0; }
.hero .bracket { color: #0b0a0f; } .hero .bracket::before, .hero .bracket::after { border-color: #0b0a0f; }
.hero .foot, .nav > .tick { color: #0b0a0f; }
.menu { background: rgba(11,10,15,.8); color: #efeaf7; border-radius: 10px; }
.crew .ph { background: linear-gradient(140deg,#cfe9ff,#e3d3ff 45%,#ffd3ec 75%,#fff0cf); color: rgba(17,14,24,.35); border-radius: 10px; }
.wave i { background: linear-gradient(#c8a6ff, #ff9fd6); }
'''

V = {
  'v2': dict(
    label='Holo', tag='Iridescent', cls='v2',
    headline='murmure joue pour celles et ceux qui restent jusqu\'à la fermeture.',
    marquee=' '.join(['<span>murmure</span><span>✶</span>'] * 6),
    loader='', fxopts='grid: 26, amount: .09,', css=V2CSS,
    draw=HOLO_BG + fit_word("'rgba(11,10,15,.92)'"),
  ),
  # light, pastel all the way down, frosted-glass cards
  'v2a': dict(
    label='Holo Jour', tag='Pastel', cls='v2a',
    headline='murmure joue pour celles et ceux qui restent jusqu\'à la fermeture.',
    marquee=' '.join(['<span>murmure</span><span>✶</span>'] * 6),
    loader='', fxopts='grid: 26, amount: .09,',
    css=V2CSS + '''
:root { --bg: #f4f1f8; --bg2: rgba(255,255,255,.55); --ink: #15121d; --mute: #8a8398; --line: #ddd6e8; --accent: #8b5cf6; --light-bg: #15121d; --light-ink: #f4f1f8; }
body { background: radial-gradient(60vw 60vw at 90% 30%, #e7dcff 0, transparent 60%), radial-gradient(50vw 50vw at 0% 70%, #ffe0f0 0, transparent 60%), radial-gradient(50vw 50vw at 80% 100%, #d9f3ff 0, transparent 60%), var(--bg); background-attachment: fixed; }
body::after { background: repeating-linear-gradient(to bottom, rgba(0,0,0,.025) 0 1px, transparent 1px 3px); }
.corners i { border-color: #b6aec4; }
.menu { background: rgba(255,255,255,.7); color: var(--ink); } .menu a { color: #8a8398; } .menu a.cur, .menu a:hover { color: var(--ink); }
.reveal .w { color: #d6d0e0; } .reveal .w.on { background: linear-gradient(100deg,#5b8cff,#8b5cf6,#e0559f,#e8a33c); -webkit-background-clip: text; background-clip: text; color: transparent; }
.ev, .player { backdrop-filter: blur(14px); border: 1px solid rgba(255,255,255,.8); box-shadow: 0 10px 40px rgba(80,60,120,.08); }
.marquee .track { color: #e2dcec; } .marquee .track span:nth-child(4n+1) { -webkit-text-stroke: 1px #b4a7d6; }
.crew .ph { color: rgba(255,255,255,.5); }
.light .crew figure::before, .light .crew figure::after { border-color: #555; }
.wave i { background: linear-gradient(#8b5cf6, #e0559f); }
.links a:hover { color: #8b5cf6; }
''',
    draw=HOLO_BG + '''    c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(0, 0, w, h);
''' + fit_word("'#15121d'"),
  ),
  # dark, chrome-holographic type, iridescent outlines
  'v2b': dict(
    label='Holo Chrome', tag='Chrome', cls='v2b',
    headline='murmure joue pour celles et ceux qui restent jusqu\'à la fermeture.',
    marquee=' '.join(['<span>murmure</span>'] * 8),
    loader='', fxopts='grid: 30, amount: .07,',
    css=V2CSS + '''
:root { --bg: #060509; --bg2: #0f0d14; }
.hero h1 { color: var(--ink); }
.hero .foot, .nav > .tick, .hero .bracket { color: var(--ink); } .hero .bracket::before, .hero .bracket::after { border-color: var(--mute); }
.chrome, .reveal .w.on, .links b, .ev h3, .marquee .track span { background: linear-gradient(100deg,#d9d9e0 0%,#9fd8ff 18%,#f4f4f8 30%,#c8a6ff 45%,#ffffff 55%,#ff9fd6 70%,#d0d0d8 85%,#9fffe0 100%); background-size: 300% 100%; -webkit-background-clip: text; background-clip: text; color: transparent; animation: chrome 9s linear infinite; }
@keyframes chrome { to { background-position: 300% 0; } }
.marquee .track span { filter: none !important; -webkit-text-stroke: 0 !important; opacity: .35; }
.marquee .track span:nth-child(3n) { opacity: 1; }
.ev, .player { border: 1px solid transparent; background: linear-gradient(var(--bg2), var(--bg2)) padding-box, linear-gradient(100deg,#9fd8ff,#c8a6ff,#ff9fd6,#ffe3a8,#9fffe0) border-box; }
.ev.past { background: linear-gradient(var(--bg2), var(--bg2)) padding-box, linear-gradient(100deg,#3a3550,#2a2634) border-box; }
.light { background: #0f0d14; color: var(--ink); } .light .sec-head h2 { color: var(--ink); }
.crew .ph { background: #000 center / 80% no-repeat url(../shared/logo.png); color: transparent; border: 1px solid #2a2634; }
.crew figure:nth-child(2) .ph { filter: hue-rotate(60deg); } .crew figure:nth-child(3) .ph { filter: hue-rotate(140deg); } .crew figure:nth-child(4) .ph { filter: hue-rotate(220deg); }
.crew figcaption span { color: var(--mute); }
.crew figure::before, .crew figure::after { border-color: #444; }
''',
    draw='''    c.fillStyle = '#060509'; c.fillRect(0, 0, w, h);
    const s = Math.min(w, h) * .95, cx = w / 2, cy = h * .4;
    const halo = c.createRadialGradient(cx, cy, s * .1, cx, cy, s * .75);
    halo.addColorStop(0, 'rgba(200,166,255,.35)'); halo.addColorStop(.5, 'rgba(159,216,255,.12)'); halo.addColorStop(1, 'rgba(6,5,9,0)');
    c.fillStyle = halo; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 26; i++) {                       // thin light rays
      const a = i / 26 * Math.PI * 2; c.strokeStyle = 'rgba(255,255,255,' + (.03 + (i % 3) * .02) + ')'; c.lineWidth = 1;
      c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.cos(a) * w, cy + Math.sin(a) * w); c.stroke();
    }
''' + fit_word("tg", k=.86, y=.4, extra='''    const tg = c.createLinearGradient(w * .1, 0, w * .9, 0);
    ['#d9d9e0', '#9fd8ff', '#f4f4f8', '#c8a6ff', '#ffffff', '#ff9fd6', '#d0d0d8'].forEach((b, i, a) => tg.addColorStop(i / (a.length - 1), b));
'''),
  ),
  # animated liquid gradient, outlined wordmark, big editorial headings
  'v2c': dict(
    label='Holo Liquide', tag='Liquide', cls='v2c',
    headline='murmure joue pour celles et ceux qui restent jusqu\'à la fermeture.',
    marquee=' '.join(['<span>murmure</span><span>✶</span>'] * 6),
    loader='', fxopts='grid: 22, amount: .11, animate: true,',
    css=V2CSS + '''
.hero h1, .hero .foot, .nav > .tick, .hero .bracket { color: #0b0a0f; }
.sec-head { grid-template-columns: 1fr; gap: 28px; }
.sec-head h2 { font: 600 clamp(56px, 11vw, 170px)/.85 var(--brand); text-transform: lowercase; letter-spacing: -.05em; background: var(--holo); -webkit-background-clip: text; background-clip: text; color: transparent; }
.light .sec-head h2 { background: linear-gradient(100deg,#5b8cff,#8b5cf6,#e0559f); -webkit-background-clip: text; background-clip: text; }
.reveal { max-width: 900px; }
.ev { grid-template-columns: 130px minmax(0, 1fr) auto; background: none; border-radius: 0; border-top: 1px solid var(--line); padding: 30px 0; }
.ev h3 { font-size: clamp(26px, 4vw, 54px); letter-spacing: -.04em; }
.marquee .track { font-size: clamp(90px, 18vw, 280px); }
.crew { gap: 0 8px; } .crew .ph { border-radius: 999px 999px 10px 10px; }
.player { border-radius: 999px; padding: 22px 30px; }
@media (max-width: 760px) { .ev { grid-template-columns: 1fr; } .player { border-radius: 18px; } }
''',
    draw=HOLO_BG + fit_word("'rgba(255,255,255,.18)'", k=.9, y=.38, extra='') + '''
    c.lineWidth = Math.max(1.5, w / 700); c.strokeStyle = '#0b0a0f'; c.strokeText('murmure', w / 2, h * .38);''',
  ),
}

for k, v in V.items():
    out = TPL.format(wave=WAVE, **v)
    (ROOT / k).mkdir(exist_ok=True)
    (ROOT / k / 'index.html').write_text(out)
    print(k, len(out))
