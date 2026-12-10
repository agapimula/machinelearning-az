#!/usr/bin/env python3
"""Short #14: The 13% that was never yours (HST held in trust). Run from this folder."""
import sys; sys.path.insert(0, '../kit')
from shortkit import Short, cta, cta_js, prep_broll
k = Short('.', 'short-14-hst-trust'); st = k.st
k.scene(1, '''<div class="onband"><div class="big"><span class="num" id="amt">$1,130</span></div></div>
<div class="panel"><div class="bar" id="bar"><div class="y" id="by">$1,000 <small>yours</small></div><div class="n" id="bn">$130 <small>never yours</small></div></div></div>''', broll=[21780], offsets=[1])
k.scene(2, '''<div class="onband"><div class="stamp half" id="tr" style="width:560px;margin-left:-280px;font-size:84px">IN TRUST<small>HST &middot; 13% IN ONTARIO</small></div></div>
<div class="panel"><div class="h2 serif" id="p2">You collect it <span class="gold">for the government</span></div></div>''', broll=[41222], offsets=[2])
k.scene(3, '''<div class="content">
<div class="badge" id="b3" style="background:#C2492E;color:#fff">THE TRAP</div>
<div class="acct" id="ac"><span>CHEQUING &middot; AVAILABLE</span><b class="num" id="bal">$1,130</b></div>
<div class="due" id="due">HST return due &rarr; <span class="red" id="gone">cash is gone</span></div></div>''')
k.scene(5, '''<div class="content">
<div class="badge" id="b4">THE FIX</div>
<div class="two"><div class="ac2" id="op"><span>OPERATING</span><b>$1,000</b></div>
<div class="mv" id="mv">$130</div>
<div class="ac2 sv" id="sv"><span>HST SAVINGS</span><b class="num" id="svb">$130</b></div></div>
<div class="chips"><span class="chip" id="k1">Same day</span><span class="chip bad" id="k2">Don&rsquo;t touch it</span></div>
<div class="ok" id="okk">Return due? <span class="gold">The money is waiting.</span></div></div>''')
k.scene(8, cta('TRUST', 'We&rsquo;ll send you <span class="gold">the setup</span>', '$130 of every $1,130 <span class="gold">was never yours.</span>'), broll=[47415], offsets=[1])
k.add(f'''
tl.from("#amt",{{opacity:0,scale:1.6,duration:0.5,ease:"power4.out"}},0.1);
tl.from("#bar",{{opacity:0,y:40,duration:0.5,ease:"expo.out"}},{st(1,0.35)});
tl.from("#bn",{{xPercent:100,opacity:0,duration:0.6,ease:"power3.out"}},{st(1,0.6)});
tl.to("#bn",{{scale:1.08,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{st(1,0.85)});
tl.fromTo("#tr",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.35,ease:"power4.in",immediateRender:false}},{st(2,0.45)});
tl.from("#p2",{{opacity:0,y:30,duration:0.5,ease:"power3.out"}},{st(2,0.1)});
tl.from("#b3",{{opacity:0,scale:0.6,duration:0.5,ease:"back.out(2)"}},{st(3)});
tl.from("#ac",{{opacity:0,y:60,duration:0.6,ease:"expo.out"}},{st(3,0.25)});
tl.to("#ac",{{boxShadow:"0 0 80px rgba(217,184,111,.6)",duration:0.5,yoyo:true,repeat:1}},{st(3,0.6)});
tl.from("#due",{{opacity:0,y:30,duration:0.4,ease:"power2.out"}},{st(4)});
tl.fromTo("#bal",{{textContent:1130}},{{textContent:0,immediateRender:false,duration:0.9,ease:"power2.in",snap:{{textContent:1}},modifiers:{{textContent:v=>"$"+Math.round(v).toLocaleString("en-CA")}}}},{st(4,0.35)});
tl.to("#ac",{{background:"linear-gradient(135deg,#8a3322,#3a201a)",color:"#FBE4DC",duration:0.5}},{st(4,0.5)});
tl.from("#b4",{{opacity:0,scale:0.6,duration:0.5,ease:"back.out(2)"}},{st(5)});
tl.from("#op, #sv",{{opacity:0,y:50,duration:0.5,stagger:0.15,ease:"expo.out"}},{st(5,0.15)});
tl.from("#mv",{{opacity:0,x:-170,duration:0.7,ease:"power2.inOut"}},{st(5,0.55)});
tl.from("#k1",{{opacity:0,scale:0.6,duration:0.4,ease:"back.out(2)"}},{st(6)});
tl.from("#k2",{{opacity:0,scale:0.6,duration:0.4,ease:"back.out(2)"}},{st(6,0.45)});
tl.from("#okk",{{opacity:0,y:30,duration:0.5,ease:"power3.out"}},{st(7)});''')
k.add(cta_js(5, st(8), st(9)))
k.build('''
.big{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}.big span{font-size:200px;font-weight:900;color:#fff;background:rgba(17,26,34,.8);border:4px solid #D9B86F;border-radius:36px;padding:10px 50px}
.bar{display:flex;width:920px;height:170px;border-radius:24px;overflow:hidden;font-size:52px;font-weight:900}
.bar small{display:block;font-size:26px;font-weight:700;letter-spacing:2px}
.bar .y{flex:1000;background:#D9B86F;color:#111A22;display:flex;flex-direction:column;justify-content:center;padding-left:34px}
.bar .n{flex:430;background:#C2492E;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center}
.acct{width:780px;height:300px;border-radius:30px;background:linear-gradient(135deg,#D9B86F,#8A6A23);color:#111A22;padding:40px;display:flex;flex-direction:column;justify-content:space-between;text-align:left}
.acct span{font-size:28px;font-weight:800;letter-spacing:4px}.acct b{font-size:130px;font-weight:900}
.due{font-size:48px;font-weight:700}
.two{display:flex;align-items:center;gap:24px}
.ac2{width:340px;height:220px;border-radius:26px;background:#19232C;border:2px solid #2c3a47;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:10px}
.ac2 span{font-size:26px;font-weight:800;letter-spacing:3px;color:#A9B2BA}.ac2 b{font-size:70px;font-weight:900}
.ac2.sv{border-color:#D9B86F}.ac2.sv b{color:#EFD397}
.mv{background:#C2492E;color:#fff;font-size:38px;font-weight:900;padding:14px 18px;border-radius:14px}
.ok{font-size:46px;font-weight:700}
''')
if '--prep' in sys.argv: prep_broll('.')
