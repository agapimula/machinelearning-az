const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [,, mode, out, fpsArg, durArg, only] = process.argv;  // mode: alpha|preview
  const fps = +fpsArg || 25, dur = +durArg || 28;
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve('overlay.html') + (mode === 'preview' ? '?preview=1' : ''));
  await p.waitForLoadState('networkidle');
  const frames = only ? only.split(',').map(Number).map(x => Math.round(x * fps)) : [...Array(Math.round(fps * dur)).keys()];
  for (const f of frames) {
    await p.evaluate(t => window.render(t), f / fps);
    await p.screenshot({ path: `${out}/f${String(f).padStart(5, '0')}.png`, omitBackground: mode !== 'preview' });
  }
  await b.close();
})();
