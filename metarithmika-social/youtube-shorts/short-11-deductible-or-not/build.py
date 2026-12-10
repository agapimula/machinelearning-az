#!/usr/bin/env python3
"""Short #11: Deductible or not? (4-round guessing game). Run from this folder."""
import sys; sys.path.insert(0, '../kit')
from shortkit import Short, cta, cta_js, prep_broll
k = Short('.', 'short-11-deductible-or-not'); st = k.st

ITEMS = [("Client lunch", '<path d="M7 3v8M5 3v4a2 2 0 0 0 4 0V3M7 11v10M17 3c-2 2-2 6 0 8v10"/>'),
         ("Gym membership", '<path d="M6 7v10M18 7v10M3 10v4M21 10v4M6 12h12"/>'),
         ("Parking ticket", '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M10 16V8h3a2 2 0 0 1 0 4h-3"/>'),
         ("New laptop", '<rect x="4" y="5" width="16" height="11" rx="1"/><path d="M2 19h20"/>')]
def icon(p, c='#EFD397'): return f'<svg viewBox="0 0 24 24" width="80" height="80" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
grid = ''.join(f'<div class="it" id="it{i}">{icon(p)}<span>{n}</span><i id="iq{i}">?</i></div>' for i, (n, p) in enumerate(ITEMS, 1))
k.scene(1, f'''<div class="content">
<div class="badge" id="b0">GAME</div>
<h2 class="h serif" id="h0">Deductible <span class="gold">or not?</span></h2><div class="sub" id="sub0">For your income tax</div>
<div class="grid">{grid}</div></div>''')

def dots(cur): return '<div class="dots">' + ''.join(f'<b class="{"on" if j == cur else ("done" if j < cur else "")}">{j}</b>' for j in range(1, 5)) + '</div>'
ROUNDS = [  # (question sentence, broll, stamp class, stamp text, small, panel html)
 (2, 4672, 'half', '50%', 'DEDUCTIBLE', '<div class="h2 serif">Meals &amp; entertainment: <span class="gold">half is deductible</span></div>'),
 (4, 52079, 'no', 'NO', 'PERSONAL', '<div class="h2 serif">Personal, <span class="red">even if it&rsquo;s &ldquo;for stress&rdquo;</span></div>'),
 (6, 35890, 'no', 'NO', 'NEVER', '<div class="h2 serif">Government fines &amp; penalties: <span class="red">never deductible</span></div>'),
 (8, 1781, 'yes', '100%', 'YEAR ONE', '<div class="h2 serif">Computers: <span class="gold">100% in the first year</span></div><div class="note2">If you start using it before 2027 &middot; income tax deduction</div>')]
for r, (q, clip, cls, txt, small, panel) in enumerate(ROUNDS, 1):
    k.scene(q, f'''<div class="kicker">{dots(r)}</div>
<div class="onband"><div class="qtag" id="q{r}">{r}/4 &middot; {ITEMS[r-1][0]}</div>
<div class="timer" id="tm{r}"><svg viewBox="0 0 150 150"><circle class="bg" cx="75" cy="75" r="62"/><circle class="fg" id="ring{r}" cx="75" cy="75" r="62"/></svg><span>?</span></div>
<div class="stamp {cls}" id="sp{r}">{txt}<small>{small}</small></div></div>
<div class="panel" id="pn{r}">{panel}</div>''', broll=[clip], offsets=[1.5])
k.scene(10, cta('?/4', 'Comment your score out of four', 'Follow for <span class="gold">the next round</span>'))

k.add(f'''
tl.from("#b0",{{opacity:0,scale:0.5,duration:0.5,ease:"back.out(2)"}},0.1);
tl.from("#h0",{{opacity:0,y:50,duration:0.6,ease:"expo.out"}},0.2);
tl.from("#sub0",{{opacity:0,y:20,duration:0.4,ease:"power2.out"}},0.6);
tl.from(".it",{{opacity:0,y:60,scale:0.85,duration:0.5,stagger:0.15,ease:"back.out(1.6)"}},{st(1,0.15)});
tl.from(".it i",{{opacity:0,scale:0.2,duration:0.3,stagger:0.1,ease:"back.out(2.5)"}},{st(1,0.6)});''')
for r, (q, *_rest) in enumerate(ROUNDS, 1):
    a = st(q); pause_end = st(q + 1)
    k.add(f'''tl.from("#q{r}",{{opacity:0,x:-80,duration:0.5,ease:"expo.out"}},{a});
tl.from("#tm{r}",{{opacity:0,scale:0.5,duration:0.4,ease:"back.out(2)"}},{st(q,0.6)});
tl.to("#ring{r}",{{strokeDashoffset:390,duration:{round(pause_end - st(q,0.7), 2)},ease:"none"}},{st(q,0.7)});
tl.to("#tm{r}",{{opacity:0,scale:0.6,duration:0.2,ease:"power2.in"}},{pause_end - 0.1});
tl.fromTo("#sp{r}",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.35,ease:"power4.in",immediateRender:false}},{pause_end});
tl.from("#pn{r}",{{opacity:0,y:40,duration:0.5,ease:"power3.out"}},{st(q+1,0.25)});''')
k.add(cta_js(6, st(10), st(11)))
k.build('''
.grid{display:grid;grid-template-columns:1fr 1fr;gap:26px;width:880px}
.it{position:relative;background:#19232C;border:2px solid #2c3a47;border-radius:28px;height:250px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;font-size:36px;font-weight:700}
.it i{position:absolute;top:-18px;right:-14px;width:64px;height:64px;border-radius:50%;background:#C2492E;color:#fff;font-style:normal;font-size:42px;font-weight:900;display:flex;align-items:center;justify-content:center}
.dots{display:flex;gap:16px}
.dots b{width:64px;height:64px;border-radius:50%;border:3px solid #2c3a47;background:#19232C;color:#A9B2BA;font-size:30px;display:flex;align-items:center;justify-content:center}
.dots b.on{background:#D9B86F;border-color:#D9B86F;color:#111A22}.dots b.done{border-color:#D9B86F;color:#EFD397}
.qtag{position:absolute;left:40px;top:30px;background:rgba(17,26,34,.85);border:2px solid #D9B86F;color:#EFD397;font-size:40px;font-weight:800;padding:14px 26px;border-radius:18px}
.timer{position:absolute;right:40px;bottom:30px;width:150px;height:150px;background:rgba(17,26,34,.8);border-radius:50%}
.timer svg{position:absolute;inset:0;transform:rotate(-90deg)}
.timer circle{fill:none;stroke-width:12}.timer .bg{stroke:#2c3a47}.timer .fg{stroke:#D9B86F;stroke-dasharray:390;stroke-dashoffset:0;stroke-linecap:round}
.timer span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:72px;font-weight:900;color:#EFD397}
.stamp{opacity:0}
.sub{font-size:36px;font-weight:600;color:#A9B2BA;margin-top:-16px}
.note2{font-size:32px;color:#A9B2BA;font-weight:600}
.yrs{display:flex;gap:12px}.yrs i{display:block;width:150px;height:26px;border-radius:13px;background:#D9B86F}
.yrs i:nth-child(2){opacity:.75}.yrs i:nth-child(3){opacity:.5}.yrs i:nth-child(4){opacity:.3}
''')
if '--prep' in sys.argv: prep_broll('.')
