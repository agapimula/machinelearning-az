const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const errs = [];
  for (const [name, opts] of [['desktop', {viewport:{width:1440,height:900}, deviceScaleFactor:1}], ['mobile', {...devices['iPhone 13']}]]) {
    const p = await b.newPage(opts);
    p.on('console', m => m.type()==='error' && errs.push(name+': '+m.text()));
    p.on('pageerror', e => errs.push(name+': '+e.message));
    await p.goto('http://localhost:8765/index.html', {waitUntil:'networkidle'});
    await p.waitForTimeout(1500);
    await p.screenshot({path:`../shot-${name}-hero.png`});
    for (let y=0; y<12000; y+=500){ await p.evaluate(y=>scrollTo(0,y), y); await p.waitForTimeout(120); }
    await p.waitForTimeout(1800);
    await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(400);
    await p.screenshot({path:`../shot-${name}-full.png`, fullPage:true});
    const ov = await p.evaluate(()=>document.documentElement.scrollWidth - innerWidth);
    console.log(name, 'horizontal overflow px:', ov);
  }
  console.log('errors:', errs);
  await b.close();
})();
