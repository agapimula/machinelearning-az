#!/usr/bin/env python3
"""Short #12: 'Just write it off' is not free money. Run from this folder."""
import sys; sys.path.insert(0, '../kit')
from shortkit import Short, cta, cta_js, prep_broll
k = Short('.', 'short-12-write-off-math'); st = k.st
k.scene(1, '''<div class="onband"><div class="quote" id="qt">&ldquo;Just write it off.&rdquo;</div></div>
<div class="panel"><div class="h2 serif" id="p1">The most expensive sentence <span class="red">in small business</span></div></div>''', broll=[15914], offsets=[0.5])
k.scene(2, '''<div class="content" style="gap:28px">
<div class="badge" id="b2">ONTARIO SMALL CORPORATION</div>
<div class="kinds"><div class="kd ok" id="kd1"><b>11.2%</b><span>Income tax on profit</span></div><div class="kd x" id="kd2"><b>13%</b><span>HST on sales &middot; a different tax</span></div></div>
<div class="paper ledger" id="lg"><h4>THE REAL MATH</h4>
 <div class="ln" id="l1"><span>You spend</span><b class="num" id="n1">$1,000</b></div>
 <div class="ln" id="l2"><span>Income tax saved <em>(11.2%)</em></span><b class="num green" id="n2">&minus;$112</b></div>
 <div class="ln tot" id="l3"><span>Still out of pocket</span><b class="num redd" id="n3">$888</b></div>
</div>
<div class="note" id="nt">Corporate rate: 9% federal + 2.2% Ontario (from July 1, 2026). Sole proprietor? Your personal bracket applies.</div></div>''')
k.scene(7, '''<div class="onband"><div class="vs"><div class="tile ok" id="t1">DISCOUNT<small>&#10003; what a write-off is</small></div><div class="tile x" id="t2">REFUND<small>&#10007; what it isn&rsquo;t</small></div></div></div>
<div class="panel"><div class="h2 serif" id="p3">Only buy it if <span class="gold">the business needs it</span></div></div>''', broll=[47014], offsets=[0.5])
k.scene(9, cta('RATE', 'We&rsquo;ll show you your <span class="gold">real tax rate</span>', 'The cheapest write-off is <span class="gold">the one you didn&rsquo;t need.</span>'))
k.add(f'''
tl.from("#qt",{{opacity:0,scale:1.5,duration:0.45,ease:"power4.out"}},0.1);
tl.to("#qt",{{rotation:-2,duration:0.08,repeat:5,yoyo:true,ease:"none"}},0.7);
tl.from("#p1",{{opacity:0,y:40,duration:0.6,ease:"power3.out"}},{st(1,0.4)});
tl.from("#b2",{{opacity:0,scale:0.6,duration:0.5,ease:"back.out(2)"}},{st(2)});
tl.from("#kd1",{{opacity:0,x:-80,duration:0.5,ease:"expo.out"}},{st(2,0.5)});
tl.from("#kd2",{{opacity:0,x:80,duration:0.5,ease:"expo.out"}},{st(3,0.45)});
tl.to("#kd2",{{opacity:0.45,scale:0.92,duration:0.4}},{st(3,0.95)});
tl.from("#lg",{{opacity:0,y:80,duration:0.6,ease:"expo.out"}},{st(4)});
tl.from("#l1",{{opacity:0,x:-60,duration:0.4,ease:"power3.out"}},{st(4,0.1)});
tl.fromTo("#n1",{{textContent:0}},{{textContent:1000,duration:0.9,ease:"power2.out",snap:{{textContent:1}},modifiers:{{textContent:v=>"$"+Math.round(v).toLocaleString("en-CA")}},immediateRender:false}},{st(4,0.1)});
tl.from("#l2",{{opacity:0,x:-60,duration:0.4,ease:"power3.out"}},{st(5)});
tl.from("#l3",{{opacity:0,x:-60,duration:0.4,ease:"power3.out"}},{st(6)});
tl.fromTo("#n3",{{scale:1}},{{scale:1.18,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{st(7,0.5)});
tl.from("#nt",{{opacity:0,y:20,duration:0.5,ease:"power2.out"}},{st(6,0.2)});
tl.from("#t1",{{opacity:0,x:-120,duration:0.5,ease:"expo.out"}},{st(7,0.2)});
tl.from("#t2",{{opacity:0,x:120,duration:0.5,ease:"expo.out"}},{st(6,0.5)});
tl.to("#t2",{{opacity:0.35,scale:0.9,duration:0.4,ease:"power2.out"}},{st(7,0.95)});
tl.from("#p3",{{opacity:0,y:40,duration:0.6,ease:"power3.out"}},{st(8)});''')
k.add(cta_js(4, st(9), st(10)))
k.build('''
.quote{position:absolute;left:70px;right:70px;top:190px;background:rgba(17,26,34,.82);border:3px solid #D9B86F;border-radius:30px;padding:30px 20px;text-align:center;font-family:"Playfair Display",Georgia,serif;font-weight:600;font-size:104px;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.8)}
.kinds{display:flex;gap:20px;width:900px}.kd{flex:1;border-radius:22px;padding:18px;border:4px solid;display:flex;flex-direction:column;align-items:center;background:#19232C}
.kd b{font-size:64px;font-weight:900}.kd span{font-size:26px;font-weight:700}.kd.ok{border-color:#D9B86F;color:#EFD397}.kd.x{border-color:#C2492E;color:#F0A08A}
.ledger{width:900px;display:flex;flex-direction:column;gap:0;padding:20px 40px}
.ledger h4{margin:6px 0 4px;font-size:28px;letter-spacing:5px;color:#5a6470;text-align:left}
.ln{display:flex;justify-content:space-between;align-items:center;padding:20px 0;border-top:2px solid #e2ddd0;font-size:44px;font-weight:600}
.ln em{font-style:normal;color:#5a6470;font-size:34px}
.ln b{font-size:64px;font-weight:800}.ln.tot{border-top:4px solid #111A22}
.green{color:#2e7d43}.redd{color:#B23B22}
.note{font-size:30px;color:#A9B2BA;max-width:820px}
.vs{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:40px}
.tile{width:400px;height:260px;border-radius:30px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:62px;font-weight:900;letter-spacing:4px;background:rgba(17,26,34,.85);border:8px solid}
.tile small{font-size:28px;letter-spacing:1px;font-weight:600;margin-top:12px}
.tile.ok{border-color:#D9B86F;color:#EFD397}.tile.x{border-color:#C2492E;color:#F0A08A}
''')
if '--prep' in sys.argv: prep_broll('.')
