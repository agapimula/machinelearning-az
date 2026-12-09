#!/usr/bin/env python3
"""Builds index.html for Short #6 (price anchoring) from timing.json."""
import json, html, re
T = json.load(open('timing.json')); S = {s['i']: s for s in T['sentences']}
TOTAL = round(T['total'] + 0.05, 2)
def st(i, frac=0.0): s = S[i]; return round(s['start'] + (s['end'] - s['start']) * frac, 3)
B = [0, round(S[3]["start"]-0.2,2), round(S[4]["start"]-0.2,2), round(S[7]["start"]-0.2,2), round(S[9]["start"]-0.2,2), round(S[12]["start"]-0.2,2), TOTAL]

caps = []
for s in T['sentences']:
    words = s['text'].split(); chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 4 or re.search(r'[.,:?!]$', w): chunks.append(' '.join(cur)); cur = []
    if cur: chunks.append(' '.join(cur))
    tc = sum(len(c) for c in chunks); t = s['start']; span = s['end'] - s['start']
    for c in chunks:
        d = span * len(c) / tc; caps.append((round(t, 3), round(t + d, 3), c)); t += d
cap_html = '\n'.join(f'    <div class="cap" id="c{n}">{html.escape(c)}</div>' for n, (_, _, c) in enumerate(caps))
cap_js = json.dumps([[a, b] for a, b, _ in caps])

css = """
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#111A22}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#111A22;font-family:"Inter",sans-serif;color:#E9E6DE}
.scene{position:absolute;inset:0;overflow:hidden;background:radial-gradient(ellipse 80% 45% at 50% 28%,#1d2a36 0%,#111A22 70%)}
.content{display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;height:100%;padding:220px 90px 700px;gap:44px;text-align:center}
.serif{font-family:"Playfair Display",Georgia,serif;font-weight:600}
.gold{color:#EFD397}
.eyebrow{font-size:30px;font-weight:600;letter-spacing:6px;color:#D9B86F}
.h{font-size:78px;line-height:1.1;margin:0;max-width:900px}
#caps{position:absolute;left:90px;right:150px;top:1300px;height:170px;z-index:20}
.cap{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-size:58px;font-weight:800;line-height:1.15;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6);opacity:0}
/* S1 */
.big{font-size:150px;font-weight:800;color:#E9E6DE;font-variant-numeric:tabular-nums;letter-spacing:-4px;line-height:1}
.big small{font-size:48px;font-weight:600;color:#A9B2BA;letter-spacing:0}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:20px;max-width:900px}
.chip{background:#2a1f1c;border:2px solid #C2492E;color:#F0A08A;font-size:40px;font-weight:700;padding:16px 30px;border-radius:999px}
.src{font-size:24px;color:#8d98a2}
/* S2 */
.strike{position:relative;display:inline-block;font-size:120px;font-weight:800;color:#8d98a2;letter-spacing:-3px}
.strike i{position:absolute;left:-10px;right:-10px;top:52%;height:12px;background:#C2492E;border-radius:6px;transform-origin:left center}
/* S3 */
.list{display:flex;flex-direction:column;gap:26px;width:900px}
.item{display:flex;align-items:center;gap:30px;background:#19232C;border:1px solid #2c3a47;border-radius:24px;padding:30px 36px;font-size:42px;font-weight:600;text-align:left}
.item svg{flex:none;width:54px;height:54px}
.item path{stroke:#D9B86F;stroke-width:6;fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:60;stroke-dashoffset:0}
/* S4 */
.diagram{position:relative;width:860px;height:470px}
.node{position:absolute;display:flex;flex-direction:column;align-items:center;gap:12px;font-size:30px;font-weight:600;width:220px;margin-left:-110px}
.node .c{width:130px;height:130px;border-radius:50%;background:#19232C;border:4px solid #D9B86F;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:800;color:#EFD397}
.node.main .c{width:170px;height:170px;background:#D9B86F;color:#111A22;font-size:40px}
.links{position:absolute;inset:0}
.links line{stroke:#D9B86F;stroke-width:4;stroke-dasharray:8 10}
.months{display:flex;gap:8px}
.months span{width:62px;padding:12px 0;border-radius:12px;background:#19232C;border:1px solid #2c3a47;font-size:22px;font-weight:700;color:#A9B2BA}
/* S5 */
.bars{display:flex;align-items:flex-end;justify-content:center;gap:70px;height:600px}
.small{font-size:34px;color:#A9B2BA;border-top:2px solid #2c3a47;padding-top:26px;max-width:860px}
.bar{display:flex;flex-direction:column;align-items:center;gap:18px}
.bar .v{font-size:56px;font-weight:800;font-variant-numeric:tabular-nums}
.bar .col{width:240px;border-radius:22px 22px 0 0;transform-origin:bottom center}
.bar.a .col{height:420px;background:#3a4753}
.bar.b .col{height:302px;background:linear-gradient(#D9B86F 0 17%,#c4a058 17%)}
.bar.a .v{color:#A9B2BA}.bar.b .v{color:#D9B86F}
.bar .l{font-size:32px;font-weight:600;color:#A9B2BA}
.note{font-size:36px;color:#E9E6DE}
/* S6 */
.cta{display:flex;align-items:center;gap:22px;background:#D9B86F;color:#111A22;font-size:46px;font-weight:800;padding:30px 54px;border-radius:999px}
.cta svg{width:46px;height:46px}
.logo{width:260px;height:260px}
.url{font-size:36px;font-weight:600;letter-spacing:2px}
.q{font-size:72px;line-height:1.12;margin:0;max-width:920px}
"""
chk = '<svg viewBox="0 0 56 56"><path d="M12 29 L24 41 L45 16"/></svg>'
def sc(n, z, track, extra=''):
    a = B[n-1]; d = (B[n] - a) + (0.4 if n < 6 else 0)
    op = '' if n == 1 else ';opacity:0'
    return f'<div id="s{n}" class="scene clip" data-start="{a}" data-duration="{d:.2f}" data-track-index="{track}" style="z-index:{z}{op}">'

body = f"""
<div id="root" data-composition-id="short-06-price" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <audio id="vo" src="narration.wav" data-start="0" data-duration="{T['total']}" data-track-index="0" data-volume="1"></audio>
  {sc(1,1,1)}<div class="content">
    <div class="eyebrow">FULL-TIME BOOKKEEPER · OTTAWA</div>
    <div class="big">$<span id="n1">0</span>+<small> /year</small></div>
    <div class="chips"><span class="chip" id="ch1">+ CPP</span><span class="chip" id="ch2">+ EI</span><span class="chip" id="ch3">+ Vacation pay</span><span class="chip" id="ch4">+ Training</span></div>
    <div class="src">Job Bank median wage, Ottawa: $28/hour</div>
  </div></div>
  {sc(2,2,2)}<div class="content">
    <div class="strike">$50,000<i></i></div>
    <h2 class="h serif" id="s2a">Same work.</h2>
    <h2 class="h serif gold" id="s2b">For less.</h2>
  </div></div>
  {sc(3,3,1)}<div class="content">
    <h2 class="h serif" id="s3h">You don&rsquo;t need a <span class="gold">full&#8209;time hire.</span></h2>
    <div class="eyebrow" id="s3e">YOU NEED, EVERY MONTH:</div>
    <div class="list">
      <div class="item" id="it1">{chk}Reconciliations</div>
      <div class="item" id="it2">{chk}Sales tax filing</div>
      <div class="item" id="it3">{chk}Monthly statements</div>
      <div class="item" id="it4">{chk}CRA deadline reminders</div>
    </div>
  </div></div>
  {sc(4,4,2)}<div class="content">
    <h2 class="h serif" id="s4h">A virtual <span class="gold">accounting department</span></h2>
    <div class="diagram">
      <svg class="links" viewBox="0 0 860 470"><line id="l1" x1="430" y1="300" x2="130" y2="95"/><line id="l2" x1="430" y1="300" x2="430" y2="75"/><line id="l3" x1="430" y1="300" x2="730" y2="95"/></svg>
      <div class="node" id="nd1" style="left:130px;top:20px"><div class="c">B</div>Bookkeeper</div>
      <div class="node" id="nd2" style="left:430px;top:0px"><div class="c">A</div>Accountant</div>
      <div class="node" id="nd3" style="left:730px;top:20px"><div class="c">CFO</div>CFO support</div>
      <div class="node main" id="nd0" style="left:430px;top:220px"><div class="c">YOU</div>Your business</div>
    </div>
    <div class="months">{''.join(f'<span class="m">{m}</span>' for m in 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}</div>
  </div></div>
  {sc(5,5,1)}<div class="content">
    <div class="bars">
      <div class="bar a"><div class="v">$4,167+</div><div class="col"></div><div class="l">In-house, per month</div></div>
      <div class="bar b"><div class="v">$2,500&ndash;3,000</div><div class="col"></div><div class="l">Metarithmika team</div></div>
    </div>
    <div class="note">No CPP · No EI · No vacation pay · <span class="gold">No contract</span></div>
    <div class="small">Smaller business? Plans from <span class="gold">$250/month</span></div>
  </div></div>
  {sc(6,6,2)}<div class="content">
    <div class="cta" id="cta">See the plans <svg viewBox="0 0 24 24"><path d="M12 4v14m0 0-6-6m6 6 6-6" stroke="#111A22" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    <p class="q serif" id="q"><span>A full-time salary,</span> <span class="gold">or a whole team for less?</span></p>
    <img class="logo" src="logo.png" alt="Metarithmika logo">
    <div class="url">metarithmika.ca</div>
  </div></div>
  <div id="caps" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3">
{cap_html}
  </div>
</div>
"""

js = f"""
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
const B = {json.dumps(B)};
function fade(id, at) {{ tl.fromTo(id, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.inOut" }}, at); }}
function count(el, to, at, dur, fmt) {{ const o = {{ v: 0 }}; const e = document.getElementById(el);
  tl.to(o, {{ v: to, duration: dur, ease: "power2.out", onUpdate: () => {{ e.textContent = fmt(o.v); }} }}, at); }}
const money = v => Math.round(v).toLocaleString("en-CA");

/* S1 */
tl.from("#s1 .eyebrow", {{ opacity: 0, y: -20, duration: 0.5, ease: "power2.out" }}, 0.15);
tl.from("#s1 .big", {{ opacity: 0, scale: 0.85, duration: 0.6, ease: "expo.out" }}, 0.3);
count("n1", 50000, 0.4, 3.0, v => money(Math.round(v / 500) * 500));
tl.from("#s1 .src", {{ opacity: 0, duration: 0.6, ease: "power1.out" }}, 2.6);
[[1, 0.22], [2, 0.38], [3, 0.55], [4, 0.82]].forEach(([n, f]) => {{
  tl.from("#ch" + n, {{ opacity: 0, scale: 0.5, y: 20, duration: 0.4, ease: "back.out(2)" }}, {S[2]['start']} + ({S[2]['end']} - {S[2]['start']}) * f - 0.1);
}});

/* S2 */
fade("#s2", B[1]);
tl.from("#s2 .strike", {{ opacity: 0, y: -30, duration: 0.5, ease: "power3.out" }}, B[1] + 0.2);
tl.from("#s2 .strike i", {{ scaleX: 0, duration: 0.5, ease: "expo.out" }}, {st(3, 0.45)});
tl.from("#s2a", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, {st(3, 0.4)});
tl.from("#s2b", {{ opacity: 0, y: 40, duration: 0.6, ease: "expo.out" }}, {st(3, 0.72)});

/* S3 */
fade("#s3", B[2]);
tl.from("#s3h", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, B[2] + 0.2);
tl.from("#s3e", {{ opacity: 0, x: -40, duration: 0.5, ease: "power2.out" }}, {st(5, 0.3)});
[[1, 0.0], [2, 0.24], [3, 0.47], [4, 0.72]].forEach(([n, f]) => {{
  const at = {S[6]['start']} + ({S[6]['end']} - {S[6]['start']}) * f;
  tl.from("#it" + n, {{ opacity: 0, x: -90, duration: 0.5, ease: "expo.out" }}, at);
  tl.from("#it" + n + " path", {{ strokeDashoffset: 60, duration: 0.4, ease: "power2.out" }}, at + 0.15);
}});

/* S4 */
fade("#s4", B[3]);
tl.from("#s4h", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, B[3] + 0.2);
tl.from("#nd0", {{ opacity: 0, scale: 0.6, duration: 0.6, ease: "back.out(1.6)" }}, B[3] + 0.5);
["#l1", "#l2", "#l3"].forEach((l, i) => tl.from(l, {{ opacity: 0, duration: 0.4, ease: "power1.out" }}, B[3] + 0.9 + i * 0.2));
["#nd1", "#nd2", "#nd3"].forEach((n, i) => tl.from(n, {{ opacity: 0, y: 30, duration: 0.5, ease: "expo.out" }}, B[3] + 1.0 + i * 0.2));
tl.from("#s4 .months", {{ opacity: 0, y: 20, duration: 0.4, ease: "power2.out" }}, {st(8)});
tl.to("#s4 .m", {{ backgroundColor: "#D9B86F", color: "#111A22", duration: 0.15, stagger: 0.18, ease: "none" }}, {st(8, 0.1)});

/* S5 */
fade("#s5", B[4]);
tl.from("#s5 .bar.a .col", {{ scaleY: 0, duration: 0.8, ease: "power3.out" }}, B[4] + 0.2);
tl.from("#s5 .bar.a .v, #s5 .bar.a .l", {{ opacity: 0, duration: 0.4, ease: "power1.out" }}, B[4] + 0.6);
tl.from("#s5 .bar.b .col", {{ scaleY: 0, duration: 0.8, ease: "power3.out" }}, {st(9, 0.45)});
tl.from("#s5 .bar.b .v, #s5 .bar.b .l", {{ opacity: 0, duration: 0.4, ease: "power1.out" }}, {st(9, 0.55)});
tl.from("#s5 .note", {{ opacity: 0, y: 24, duration: 0.5, ease: "power2.out" }}, {st(10)});
tl.from("#s5 .small", {{ opacity: 0, y: 24, duration: 0.5, ease: "power2.out" }}, {st(11)});

/* S6 */
fade("#s6", B[5]);
tl.from("#cta", {{ opacity: 0, y: 50, duration: 0.6, ease: "back.out(1.5)" }}, B[5] + 0.2);
tl.to("#cta svg", {{ y: 8, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, B[5] + 0.8);
tl.from("#q span", {{ opacity: 0, y: 40, duration: 0.6, stagger: 1.0, ease: "power3.out" }}, {st(13)});
tl.from("#s6 .logo", {{ opacity: 0, scale: 0.8, duration: 0.6, ease: "expo.out" }}, {st(13, 0.6)});
tl.from("#s6 .url", {{ opacity: 0, duration: 0.5, ease: "power1.out" }}, {st(13, 0.75)});

const CAPS = {cap_js};
CAPS.forEach(([a, b], n) => {{
  tl.fromTo("#c" + n, {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.1, ease: "power2.out", immediateRender: false }}, a);
  tl.to("#c" + n, {{ opacity: 0, duration: 0.06, ease: "none" }}, Math.max(a + 0.12, b - 0.04));
}});
window.__timelines["short-06-price"] = tl;
"""
open('index.html', 'w').write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Metarithmika Short 6: price</title>
<script src="gsap.min.js"></script><style>{css}</style></head>
<body>{body}<script>{js}</script></body></html>
""")
print('captions', len(caps), 'total', TOTAL)
