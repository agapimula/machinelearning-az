#!/usr/bin/env python3
"""Short #15: 3 things I'd never do as a bookkeeper. Run from this folder."""
import sys; sys.path.insert(0, '../kit')
from shortkit import Short, cta, cta_js, prep_broll
k = Short('.', 'short-15-never-do'); st = k.st
k.scene(1, '''<div class="onband"><div class="ttl"><div id="tt">3 things I&rsquo;d <span class="red">never</span> do<br>as a bookkeeper</div></div></div>
<div class="panel"><div class="lst"><div class="li" id="i1"><b>1</b><i></i></div><div class="li" id="i2"><b>2</b><i></i></div><div class="li hot" id="i3"><b>3</b><i></i><em>most people miss this</em></div></div></div>''', broll=[45922], offsets=[1])
k.scene(2, '''<div class="kicker"><div class="badge">NEVER #1</div></div>
<div class="onband"><div class="stamp no" id="sp1" style="width:520px;margin-left:-260px;font-size:84px">NO PROOF<small>NO RECEIPT</small></div></div>
<div class="panel"><div class="h2 serif" id="p1">Pay cash <span class="red">without a receipt</span></div></div>''', broll=[20847], offsets=[0.5])
k.scene(4, '''<div class="kicker"><div class="badge">NEVER #2</div></div>
<div class="onband"><div class="rulec" id="rc"><div>Owe <b>&gt; $3,000</b> this year</div><div class="pl">+</div><div>in 1 of the last 2 years</div><div class="ar">=</div><div class="gold" style="font-weight:900">Quarterly instalments</div></div></div>
<div class="panel"><div class="h2 serif" id="p2">Ignore a CRA <span class="red">instalment reminder</span></div><div class="chip bad" id="ib">Skip them &rarr; interest builds</div></div>''', broll=[47627], offsets=[1])
k.scene(6, '''<div class="kicker"><div class="badge">NEVER #3</div></div>
<div class="onband"><div class="aging" id="ag"><div class="ax"><span>0</span><span>30</span><span>60</span><span>90 days</span></div><div class="trk"><div class="fill" id="fl"></div><div class="flag" id="fg">Follow up here</div></div><div class="lbl" id="lb">Harder to collect &rarr;</div></div></div>
<div class="panel"><div class="h2 serif" id="p3">Let an unpaid invoice <span class="red">sit 60 days</span></div></div>''', broll=[25595], offsets=[1])
k.scene(8, cta('1, 2 or 3', 'Which one are you <span class="gold">guilty of?</span>', 'Follow for more things <span class="gold">bookkeepers never do</span>'))
k.add(f'''
tl.from("#tt",{{opacity:0,y:40,scale:1.1,duration:0.5,ease:"power4.out"}},0.1);
tl.from(".li",{{opacity:0,x:-80,duration:0.4,stagger:0.18,ease:"expo.out"}},{st(1,0.3)});
tl.fromTo("#i3",{{scale:1}},{{scale:1.06,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{st(1,0.65)});
tl.fromTo("#sp1",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.35,ease:"power4.in",immediateRender:false}},{st(3)});
tl.from("#p1",{{opacity:0,y:30,duration:0.5,ease:"power3.out"}},{st(2,0.1)});
tl.from("#p2",{{opacity:0,y:30,duration:0.5,ease:"power3.out"}},{st(4,0.1)});
tl.from("#rc",{{opacity:0,y:40,duration:0.5,ease:"expo.out"}},{st(5)});
tl.from("#rc > div",{{opacity:0,y:20,duration:0.3,stagger:0.35,ease:"power2.out"}},{st(5,0.05)});
tl.from("#ib",{{opacity:0,scale:0.6,duration:0.4,ease:"back.out(2)"}},{st(5,0.78)});
tl.from("#p3",{{opacity:0,y:30,duration:0.5,ease:"power3.out"}},{st(6,0.1)});
tl.from("#ag",{{opacity:0,y:40,duration:0.5,ease:"expo.out"}},{st(6,0.3)});
tl.fromTo("#fl",{{scaleX:0}},{{scaleX:0.67,duration:1.4,ease:"power1.inOut",immediateRender:false}},{st(6,0.4)});
tl.from("#lb",{{opacity:0,x:-40,duration:0.4,ease:"power2.out"}},{st(7)});
tl.from("#fg",{{opacity:0,y:-30,duration:0.4,ease:"back.out(2)"}},{st(7,0.7)});''')
k.add(cta_js(5, st(8), st(9)))
k.build('''
.ttl{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-family:"Playfair Display",Georgia,serif;font-weight:600;font-size:88px;line-height:1.1;color:#fff}
.ttl > div{background:rgba(17,26,34,.84);border:3px solid #D9B86F;border-radius:32px;padding:30px 50px}
.lst{display:flex;flex-direction:column;gap:18px;width:860px}
.li{position:relative;display:flex;align-items:center;gap:24px;background:#19232C;border:2px solid #2c3a47;border-radius:20px;padding:18px 26px}
.li b{width:64px;height:64px;border-radius:50%;background:#D9B86F;color:#111A22;font-size:36px;display:flex;align-items:center;justify-content:center}
.li i{flex:1;height:22px;border-radius:11px;background:#2c3a47}
.li.hot{border-color:#C2492E}.li.hot b{background:#C2492E;color:#fff}
.li em{position:absolute;right:24px;font-style:normal;font-size:28px;font-weight:800;color:#F0A08A;background:#19232C;padding:4px 10px}
.rulec{position:absolute;inset:40px 60px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;background:rgba(17,26,34,.86);border-radius:28px;font-size:44px;font-weight:600;text-align:center}
.rulec b{color:#EFD397}.rulec .pl,.rulec .ar{font-size:40px;color:#D9B86F;font-weight:900}
.aging{position:absolute;inset:60px 60px;background:rgba(17,26,34,.88);border-radius:28px;padding:50px 50px;display:flex;flex-direction:column;justify-content:center;gap:26px}
.ax{display:flex;justify-content:space-between;font-size:30px;font-weight:700;color:#A9B2BA}
.trk{position:relative;height:48px;border-radius:24px;background:#2c3a47}
.fill{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:24px;background:linear-gradient(90deg,#D9B86F,#C2492E);transform-origin:left center;transform:scaleX(0.67)}
.flag{position:absolute;left:33%;top:-74px;transform:translateX(-50%);background:#D9B86F;color:#111A22;font-size:28px;font-weight:900;padding:8px 16px;border-radius:12px;white-space:nowrap}
.lbl{font-size:38px;font-weight:800;color:#F0A08A;text-align:right}
''')
if '--prep' in sys.argv: prep_broll('.')
