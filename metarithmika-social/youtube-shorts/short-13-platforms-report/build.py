#!/usr/bin/env python3
"""Short #13: Selling or renting through an app? Platforms now report you to the CRA. Run from this folder."""
import sys; sys.path.insert(0, '../kit')
from shortkit import Short, cta, cta_js, prep_broll
k = Short('.', 'short-13-platforms-report'); st = k.st
k.scene(1, '''<div class="onband"><div class="tags"><span class="tg" id="g1">SELL ONLINE</span><span class="tg" id="g2">RENT A ROOM</span><span class="tg" id="g3">DRIVE &amp; DELIVER</span></div></div>
<div class="panel"><div class="h2 serif" id="p1">The CRA may already have <span class="gold">your numbers</span></div></div>''', broll=[42123, 4029, 17293], offsets=[1, 2, 6])
k.scene(2, '''<div class="content">
<div class="badge" id="b2">SINCE 2024 &middot; EVERY YEAR</div>
<div class="flow"><div class="node" id="nd1">Platform</div><div class="arr" id="ar1"></div>
<div class="paper rep" id="rp"><h4>SELLER REPORT</h4><div class="rr" id="r1">Name</div><div class="rr" id="r2">Address</div><div class="rr" id="r3">Earnings</div></div>
<div class="arr" id="ar2"></div><div class="node cra" id="nd2">CRA</div></div></div>''')
k.scene(4, '''<div class="onband"><div class="cal" id="cal"><div class="m">JAN</div><div class="d">31</div><div class="s">platforms report</div></div></div>
<div class="panel"><div class="match"><div class="doc" id="dA">Platform report</div><div class="eq" id="eq">=?</div><div class="doc" id="dB">Your tax return</div></div>
<div class="h2 serif" id="p3" style="font-size:50px">Missing income <span class="red">can be matched</span></div></div>''', broll=[48976], offsets=[2])
k.scene(6, '''<div class="content">
<div class="badge" id="b4">WHO MAY BE EXCLUDED</div>
<div class="card rule" id="ru"><div class="rl" id="rl1"><b>&lt; 30</b><span>sales of goods</span></div><div class="and">AND</div><div class="rl" id="rl2"><b>&le; $2,800</b><span>in a year</span></div></div>
<div class="chip" id="ev">Everyone else: keep records &amp; report it all</div></div>''')
k.scene(8, cta('PLATFORM', 'We&rsquo;ll tell you <span class="gold">what to track</span>', 'The CRA already knows. <span class="gold">Make sure your books do too.</span>'))
k.add(f'''
tl.from(".tg",{{opacity:0,y:-40,scale:0.8,duration:0.4,stagger:{round((st(1,0.6)-0.2)/2,2)},ease:"back.out(2)"}},0.15);
tl.from("#p1",{{opacity:0,y:40,duration:0.6,ease:"power3.out"}},{st(1,0.6)});
tl.from("#b2",{{opacity:0,scale:0.6,duration:0.5,ease:"back.out(2)"}},{st(2)});
tl.from("#nd1",{{opacity:0,x:-60,duration:0.5,ease:"expo.out"}},{st(2,0.2)});
tl.from("#ar1",{{scaleY:0,transformOrigin:"top",duration:0.4,ease:"power2.out"}},{st(2,0.45)});
tl.from("#rp",{{opacity:0,y:40,duration:0.5,ease:"expo.out"}},{st(2,0.6)});
tl.from("#ar2",{{scaleY:0,transformOrigin:"top",duration:0.4,ease:"power2.out"}},{st(2,0.85)});
tl.from("#nd2",{{opacity:0,scale:0.6,duration:0.5,ease:"back.out(2)"}},{st(2,0.95)});
tl.from("#r1",{{opacity:0,x:-40,duration:0.3}},{st(3,0.05)});
tl.from("#r2",{{opacity:0,x:-40,duration:0.3}},{st(3,0.3)});
tl.from("#r3",{{opacity:0,x:-40,duration:0.3}},{st(3,0.62)});
tl.from("#cal",{{opacity:0,y:-80,rotation:-10,duration:0.6,ease:"back.out(1.6)"}},{st(4,0.1)});
tl.from("#dA",{{opacity:0,x:-80,duration:0.5,ease:"expo.out"}},{st(5)});
tl.from("#dB",{{opacity:0,x:80,duration:0.5,ease:"expo.out"}},{st(5,0.2)});
tl.from("#eq",{{opacity:0,scale:0.3,duration:0.4,ease:"back.out(2.5)"}},{st(5,0.45)});
tl.from("#p3",{{opacity:0,y:30,duration:0.5,ease:"power3.out"}},{st(5,0.6)});
tl.from("#b4",{{opacity:0,scale:0.6,duration:0.5,ease:"back.out(2)"}},{st(6)});
tl.from("#ru",{{opacity:0,y:60,duration:0.5,ease:"expo.out"}},{st(6,0.15)});
tl.from("#rl1",{{opacity:0,scale:0.7,duration:0.4,ease:"back.out(2)"}},{st(6,0.35)});
tl.from("#rl2",{{opacity:0,scale:0.7,duration:0.4,ease:"back.out(2)"}},{st(6,0.65)});
tl.from("#ev",{{opacity:0,y:40,duration:0.5,ease:"power3.out"}},{st(7)});''')
k.add(cta_js(5, st(8), st(9)))
k.build('''
.tags{position:absolute;left:0;right:0;top:36px;display:flex;justify-content:center;gap:14px}
.tg{background:rgba(17,26,34,.85);border:2px solid #D9B86F;color:#EFD397;font-size:30px;font-weight:800;letter-spacing:2px;padding:12px 20px;border-radius:14px}
.flow{display:flex;flex-direction:column;align-items:center;gap:18px}
.node{background:#19232C;border:2px solid #2c3a47;border-radius:20px;padding:18px 44px;font-size:42px;font-weight:700}
.node.cra{background:#D9B86F;color:#111A22;border-color:#D9B86F;font-weight:900;letter-spacing:4px}
.arr{width:6px;height:46px;background:#D9B86F;border-radius:3px}
.rep{width:560px;text-align:left;padding:24px 34px}.rep h4{margin:0 0 6px;font-size:26px;letter-spacing:4px;color:#5a6470}
.rr{font-size:40px;font-weight:700;padding:12px 0;border-top:2px solid #e2ddd0}
.cal{position:absolute;left:50%;top:50%;width:300px;margin-left:-150px;margin-top:-190px;background:#F7F6F2;color:#111A22;border-radius:28px;overflow:hidden;text-align:center;box-shadow:0 30px 70px rgba(0,0,0,.55)}
.cal .m{background:#C2492E;color:#fff;font-size:48px;font-weight:900;letter-spacing:8px;padding:12px}
.cal .d{font-size:170px;font-weight:900;line-height:1.05}.cal .s{font-size:26px;font-weight:700;color:#5a6470;padding-bottom:18px}
.match{display:flex;align-items:center;gap:26px}
.doc{background:#F7F6F2;color:#111A22;border-radius:18px;padding:26px 28px;font-size:34px;font-weight:800;width:330px}
.eq{font-size:64px;font-weight:900;color:#EFD397}
.rule{display:flex;align-items:center;gap:30px;padding:34px 40px}
.rl{display:flex;flex-direction:column;align-items:center}.rl b{font-size:84px;color:#EFD397;font-weight:900}.rl span{font-size:32px;color:#A9B2BA;font-weight:600}
.and{font-size:30px;font-weight:900;letter-spacing:4px;color:#111A22;background:#D9B86F;border-radius:999px;padding:10px 18px}
''')
if '--prep' in sys.argv: prep_broll('.')
