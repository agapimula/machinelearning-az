// Render an Instagram carousel (1080 x 1350 PNG slides) from a JSON config.
// usage: node carousel.cjs <config.json> <out-dir>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const outDir = path.resolve(process.argv[3]);
fs.mkdirSync(outDir, { recursive: true });
const logo = 'file://' + path.resolve(__dirname, 'shared/logo.png');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const em = (s) => esc(s).replace(/\*(.+?)\*/g, '<em>$1</em>');

const css = `
:root { --bg:#0b1218; --navy:#111a22; --ink:#f7f6f2; --mute:#b9bdc2; --gold:#d9b86f; --gold-2:#efd397; --stroke:rgba(239,211,151,.28);
  --grad:linear-gradient(100deg,#f6e2b3 0%,#d9b86f 55%,#b8923f 100%); }
*{box-sizing:border-box;margin:0;padding:0} html,body{width:1080px;height:1350px;overflow:hidden;background:var(--bg)}
body{font-family:Inter,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;padding:0 88px;display:flex;flex-direction:column;justify-content:center}
.orb{position:absolute;border-radius:50%;filter:blur(110px)} .o1{width:760px;height:760px;left:-260px;top:-240px;background:#b8923f;opacity:.30} .o2{width:700px;height:700px;right:-300px;bottom:-260px;background:#2b4a63;opacity:.55}
.grid{position:absolute;inset:0;background-image:radial-gradient(rgba(239,211,151,.15) 1.5px,transparent 1.5px);background-size:40px 40px;-webkit-mask-image:radial-gradient(ellipse at 50% 50%,#000 15%,transparent 72%)}
.top{position:absolute;top:64px;left:88px;right:88px;display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:16px} .brand img{width:60px;height:60px;border-radius:50%}
.brand b{display:block;font:700 22px/1 Inter;letter-spacing:.22em;color:var(--gold-2)} .brand small{display:block;margin-top:6px;font:500 13px/1 Inter;letter-spacing:.2em;color:var(--mute)}
.count{font:500 24px/1 "JetBrains Mono",monospace;color:var(--mute)}
.content{position:relative}
.kicker{font:500 28px/1 "JetBrains Mono",monospace;color:var(--gold);letter-spacing:.06em;margin-bottom:36px}
h1{font:800 96px/1.03 Inter;letter-spacing:-.035em} h2{font:800 72px/1.06 Inter;letter-spacing:-.03em}
em{font-family:"Playfair Display",serif;font-style:italic;font-weight:600;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:4px}
.sub{margin-top:40px;font:500 38px/1.4 Inter;color:var(--mute);max-width:820px}
.card{border-radius:34px;padding:60px 56px;background:linear-gradient(180deg,rgba(37,50,62,.94),rgba(22,31,40,.94));border:1.5px solid var(--stroke);box-shadow:0 40px 100px -40px rgba(0,0,0,.8),inset 0 1px 0 rgba(255,255,255,.08)}
.num{display:inline-grid;place-items:center;width:92px;height:92px;border-radius:50%;background:var(--grad);color:var(--navy);font:800 44px/1 Inter;margin-bottom:40px}
.body{margin-top:28px;font:500 38px/1.42 Inter;color:var(--mute)}
.pair .item+.item{margin-top:44px;padding-top:44px;border-top:1.5px solid var(--stroke)}
.pair .item h2{font-size:56px} .pair .item .body{font-size:32px;margin-top:16px}
.cta{margin-top:52px;display:inline-flex;padding:28px 44px;border-radius:999px;background:var(--grad);color:var(--navy);font:800 40px/1 Inter}
.url{margin-top:28px;font:500 30px/1 "JetBrains Mono",monospace;color:var(--mute)}
.swipe{position:absolute;bottom:72px;right:88px;display:flex;align-items:center;gap:14px;font:600 28px/1 Inter;color:var(--gold-2)}
.swipe svg{width:44px;height:44px}
.foot{position:absolute;bottom:72px;left:88px;font:600 28px/1 Inter;color:var(--gold-2)}`;

function slideHtml(s, i, n) {
  const top = `<div class="orb o1"></div><div class="orb o2"></div><div class="grid"></div>
    <div class="top"><div class="brand"><img src="${logo}" alt=""><span><b>METARITHMIKA</b><small>YOUR ACCOUNTING DEPARTMENT</small></span></div><span class="count">${i + 1}/${n}</span></div>`;
  let c = '';
  if (s.type === 'cover') c = `<div class="content">${s.kicker ? `<p class="kicker">${esc(s.kicker)}</p>` : ''}<h1>${em(s.title)}</h1>${s.sub ? `<p class="sub">${esc(s.sub)}</p>` : ''}</div>
      <div class="swipe">${esc(s.swipe || 'Swipe')}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div>`;
  if (s.type === 'item') c = `<div class="content card"><span class="num">${esc(s.num)}</span><h2>${em(s.title)}</h2>${s.body ? `<p class="body">${esc(s.body)}</p>` : ''}</div>`;
  if (s.type === 'pair') c = `<div class="content card pair">${s.items.map((it) => `<div class="item"><span class="num" style="width:72px;height:72px;font-size:34px;margin-bottom:24px">${esc(it.num)}</span><h2>${em(it.title)}</h2>${it.body ? `<p class="body">${esc(it.body)}</p>` : ''}</div>`).join('')}</div>`;
  if (s.type === 'end') c = `<div class="content"><h1 style="font-size:84px">${em(s.title)}</h1>${s.sub ? `<p class="sub">${esc(s.sub)}</p>` : ''}<span class="cta">${esc(s.cta)}</span><p class="url">metarithmika.ca</p></div>${s.foot ? `<p class="foot">${esc(s.foot)}</p>` : ''}`;
  return `<!doctype html><html lang="${cfg.lang || 'en'}"><head><meta charset="utf-8">
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,600&family=Inter:wght@500;600;700;800&family=JetBrains+Mono:wght@500&display=block" rel="stylesheet">
    <style>${css}</style></head><body><div class="slide">${top}${c}</div></body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const n = cfg.slides.length;
  for (let i = 0; i < n; i++) {
    await page.setContent(slideHtml(cfg.slides[i], i, n), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const f = path.join(outDir, `${cfg.slug}-${String(i + 1).padStart(2, '0')}.png`);
    await page.screenshot({ path: f });
  }
  await browser.close();
  console.log(`wrote ${n} slides to ${outDir}`);
})();
