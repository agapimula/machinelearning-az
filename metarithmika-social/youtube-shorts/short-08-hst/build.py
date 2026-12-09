#!/usr/bin/env python3
"""Builds index.html for Short #8 from timing.json (sentence timings of narration.wav)."""
import json, html, re

T = json.load(open('timing.json'))
S = {s['i']: s for s in T['sentences']}
TOTAL = round(T['total'] + 0.05, 2)

# Scene boundaries (crossfade overlap 0.4 s)
B = [0, 5.25, 13.55, 22.75, 31.75, TOTAL]

def st(i): return S[i]['start']

# ---- captions: chunks of up to 4 words, timed by character share ----
caps = []
for s in T['sentences']:
    words = s['text'].replace('"', '').split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 4 or re.search(r'[.,:?!]$', w):
            chunks.append(' '.join(cur)); cur = []
    if cur: chunks.append(' '.join(cur))
    total_chars = sum(len(c) for c in chunks)
    t = s['start']; span = s['end'] - s['start']
    for c in chunks:
        d = span * len(c) / total_chars
        caps.append((round(t, 3), round(t + d, 3), c)); t += d
cap_html = '\n'.join(
    f'    <div class="cap" id="c{n}">{html.escape(c)}</div>' for n, (_, _, c) in enumerate(caps))
cap_js = json.dumps([[a, b] for a, b, _ in caps])

css = """
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#111A22}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#111A22;font-family:"Inter",sans-serif;color:#E9E6DE}
.scene{position:absolute;inset:0;overflow:hidden;background:radial-gradient(ellipse 80% 45% at 50% 28%,#1d2a36 0%,#111A22 70%)}
.content{display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;height:100%;padding:230px 90px 720px;gap:44px;text-align:center}
.serif{font-family:"Playfair Display",Georgia,serif;font-weight:600}
.gold{color:#EFD397}
.eyebrow{font-size:30px;font-weight:600;letter-spacing:6px;color:#D9B86F}
.h{font-size:76px;line-height:1.1;margin:0;max-width:900px}

/* captions */
#caps{position:absolute;left:90px;right:150px;top:1300px;height:170px;z-index:20}
.cap{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-size:58px;font-weight:800;line-height:1.15;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6);opacity:0}

/* S1 call */
.call{width:760px;background:#19232C;border:1px solid #2c3a47;border-radius:36px;padding:44px;display:flex;align-items:center;gap:34px;text-align:left}
.avatar{position:relative;flex:none;width:130px;height:130px;border-radius:50%;background:#D9B86F;display:flex;align-items:center;justify-content:center}
.avatar svg{width:64px;height:64px}
.ring{position:absolute;inset:0;border-radius:50%;border:4px solid #D9B86F}
.call b{display:block;font-size:44px}
.call span{font-size:30px;color:#A9B2BA}
.quote{font-size:82px;line-height:1.12;margin:0;max-width:900px}
.quote em{font-style:normal;color:#EFD397}

/* S2 rule */
.total{font-size:130px;font-weight:700;color:#D9B86F;font-variant-numeric:tabular-nums;letter-spacing:-3px}
.track{position:relative;width:880px;height:96px;background:#19232C;border:1px solid #2c3a47;border-radius:20px;display:flex;overflow:visible}
.seg{height:100%;transform-origin:left center;border-right:3px solid #111A22}
.seg:nth-child(1){width:158px;background:#8A6A23}.seg:nth-child(2){width:176px;background:#a8853a}
.seg:nth-child(3){width:198px;background:#c4a058}.seg:nth-child(4){width:230px;background:#D9B86F;border-radius:0 18px 18px 0}
.qlabels{display:flex;width:880px;font-size:28px;color:#A9B2BA;font-weight:600}
.qlabels span:nth-child(1){width:158px}.qlabels span:nth-child(2){width:176px}.qlabels span:nth-child(3){width:198px}.qlabels span:nth-child(4){width:230px}
.limit{position:absolute;left:733px;top:-34px;bottom:-34px;width:0;border-left:5px dashed #EFD397}
.limit i{position:absolute;top:-52px;left:-80px;width:160px;font-style:normal;font-size:30px;font-weight:700;color:#EFD397}
.rulebox{font-size:44px;font-weight:600;max-width:880px;line-height:1.3}

/* S3 story */
.timeline{position:relative;width:860px;height:150px}
.tl-line{position:absolute;left:40px;right:40px;top:44px;height:6px;background:#D9B86F;transform-origin:left center}
.dot{position:absolute;top:24px;width:46px;height:46px;border-radius:50%;background:#111A22;border:6px solid #D9B86F}
.dot.a{left:17px}.dot.b{right:17px;border-color:#E07A5F}
.tl-lab{position:absolute;top:92px;font-size:30px;font-weight:600}
.tl-lab.a{left:0}.tl-lab.b{right:0;color:#F0A08A}
.tl-mid{position:absolute;left:0;right:0;top:-6px;font-size:30px;color:#A9B2BA;font-weight:600}
.invoice{position:relative;width:760px;background:#F7F6F2;color:#111A22;border-radius:22px;padding:44px 48px;text-align:left;display:flex;flex-direction:column;gap:22px;box-shadow:0 30px 70px rgba(0,0,0,.5)}
.invoice h3{margin:0;font-size:40px}
.inv-row{display:flex;justify-content:space-between;font-size:36px;border-bottom:2px solid #e2ddd0;padding-bottom:16px}
.inv-row b{font-variant-numeric:tabular-nums}
.stamp{position:relative;align-self:center;margin-top:10px;border:7px solid #C2492E;color:#C2492E;font-size:54px;font-weight:800;letter-spacing:4px;padding:8px 24px;border-radius:14px;transform:rotate(-12deg);background:rgba(247,246,242,.85)}
.pocket{font-size:46px;max-width:880px;line-height:1.25}

/* S4 fix */
.steps{display:flex;flex-direction:column;gap:30px;width:900px}
.step{display:flex;align-items:center;gap:34px;background:#19232C;border:1px solid #2c3a47;border-radius:26px;padding:34px 38px;text-align:left;font-size:42px;font-weight:600;line-height:1.25}
.num{flex:none;width:84px;height:84px;border-radius:50%;background:#D9B86F;color:#111A22;font-size:44px;font-weight:800;display:flex;align-items:center;justify-content:center}

/* S5 cta */
.bubble{position:relative;background:#F7F6F2;color:#111A22;border-radius:36px;padding:40px 56px;display:flex;align-items:center;gap:30px;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.bubble:after{content:"";position:absolute;left:70px;bottom:-30px;border:18px solid transparent;border-top:24px solid #F7F6F2;border-bottom:0}
.bubble small{font-size:32px;color:#5a6470;font-weight:600}
.bubble b{font-size:96px;font-weight:800;letter-spacing:4px;color:#8A6A23}
.logo{width:300px;height:300px}
.url{font-size:38px;font-weight:600;letter-spacing:2px}
"""

body = f"""
<div id="root" data-composition-id="short-08-hst" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <audio id="vo" src="narration.wav" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-volume="1"></audio>

  <div id="s1" class="scene clip" data-start="{B[0]}" data-duration="{B[1]-B[0]+0.4:.2f}" data-track-index="1" style="z-index:1">
    <div class="content">
      <div class="eyebrow">THE CALL WE GET MOST</div>
      <div class="call">
        <div class="avatar"><div class="ring" id="ring1"></div><div class="ring" id="ring2"></div>
          <svg viewBox="0 0 24 24"><path fill="#111A22" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>
        </div>
        <div><b>Incoming call</b><span>Small business owner</span></div>
      </div>
      <p class="quote serif">&ldquo;I didn&rsquo;t know I had to register for <em>HST</em>.&rdquo;</p>
    </div>
  </div>

  <div id="s2" class="scene clip" data-start="{B[1]}" data-duration="{B[2]-B[1]+0.4:.2f}" data-track-index="2" style="z-index:2;opacity:0">
    <div class="content">
      <div class="eyebrow">THE RULE</div>
      <div class="total">$<span id="count">0</span></div>
      <div class="track"><div class="seg"></div><div class="seg"></div><div class="seg"></div><div class="seg"></div>
        <div class="limit"><i>$30,000</i></div></div>
      <div class="qlabels"><span>Q1</span><span>Q2</span><span>Q3</span><span>Q4</span></div>
      <div class="rulebox">Over <span class="gold">$30,000</span> in 4 consecutive quarters? <span class="gold">Register for GST/HST.</span></div>
    </div>
  </div>

  <div id="s3" class="scene clip" data-start="{B[2]}" data-duration="{B[3]-B[2]+0.4:.2f}" data-track-index="1" style="z-index:3;opacity:0">
    <div class="content">
      <div class="timeline">
        <div class="tl-mid">12 months</div>
        <div class="tl-line"></div><div class="dot a"></div><div class="dot b"></div>
        <div class="tl-lab a">Crossed $30K</div><div class="tl-lab b">Noticed</div>
      </div>
      <div class="invoice">
        <h3 class="serif">A year of invoices</h3>
        <div class="inv-row"><span>Sales</span><b>12 months</b></div>
        <div class="inv-row"><span>HST charged</span><b>$0.00</b></div>
        <div class="stamp">HST OWED</div>
      </div>
      <div class="pocket">Paid out of <span class="gold">their own pocket.</span></div>
    </div>
  </div>

  <div id="s4" class="scene clip" data-start="{B[3]}" data-duration="{B[4]-B[3]+0.4:.2f}" data-track-index="2" style="z-index:4;opacity:0">
    <div class="content">
      <h2 class="h serif">How to <span class="gold">avoid it</span></h2>
      <div class="steps">
        <div class="step" id="st1"><div class="num">1</div>Add up your last 4 quarters</div>
        <div class="step" id="st2"><div class="num">2</div>Close to $30K? Register before you cross it</div>
        <div class="step" id="st3"><div class="num">3</div>Add HST to every invoice</div>
      </div>
    </div>
  </div>

  <div id="s5" class="scene clip" data-start="{B[4]}" data-duration="{B[5]-B[4]:.2f}" data-track-index="1" style="z-index:5;opacity:0">
    <div class="content">
      <h2 class="h serif" id="s5h">Not sure where <span class="gold">you stand?</span></h2>
      <div class="bubble"><small>Comment</small><b>HST</b></div>
      <img class="logo" src="logo.png" alt="Metarithmika logo">
      <div class="url">metarithmika.ca</div>
    </div>
  </div>

  <div id="caps" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3">
{cap_html}
  </div>
</div>
"""

js = f"""
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
const B = {json.dumps(B)};

/* S1 */
tl.from("#s1 .eyebrow", {{ opacity: 0, y: -20, duration: 0.5, ease: "power2.out" }}, 0.15);
tl.from("#s1 .call", {{ opacity: 0, y: 60, scale: 0.94, duration: 0.6, ease: "expo.out" }}, 0.3);
["#ring1", "#ring2"].forEach((r, i) => tl.fromTo(r, {{ scale: 1, opacity: 0.8 }}, {{ scale: 1.7, opacity: 0, duration: 0.9, repeat: 2, ease: "sine.out" }}, 0.4 + i * 0.45));
tl.to("#s1 .call", {{ x: 6, duration: 0.05, repeat: 9, yoyo: true, ease: "none" }}, 0.9);
tl.from("#s1 .quote", {{ opacity: 0, y: 70, duration: 0.7, ease: "power3.out" }}, {st(2) - 0.05});

/* S2 */
tl.fromTo("#s2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.inOut" }}, B[1]);
tl.from("#s2 .eyebrow", {{ opacity: 0, x: -40, duration: 0.5, ease: "power3.out" }}, B[1] + 0.2);
tl.from("#s2 .total", {{ opacity: 0, scale: 0.9, duration: 0.5, ease: "back.out(1.3)" }}, {st(4)});
tl.from("#s2 .track", {{ opacity: 0, y: 30, duration: 0.5, ease: "power2.out" }}, {st(4)});
tl.from("#s2 .qlabels span", {{ opacity: 0, duration: 0.3, stagger: 0.75, ease: "power1.out" }}, {st(4) + 0.4});
tl.from("#s2 .seg", {{ scaleX: 0, duration: 0.7, stagger: 0.75, ease: "power2.out" }}, {st(4) + 0.4});
const cnt = {{ v: 0 }}; const cEl = document.getElementById("count");
tl.to(cnt, {{ v: 31200, duration: 3.0, ease: "none", onUpdate: () => {{ cEl.textContent = Math.round(cnt.v / 100) * 100 >= 1000 ? (Math.round(cnt.v / 100) * 100).toLocaleString("en-CA") : Math.round(cnt.v); }} }}, {st(4) + 0.4});
tl.from("#s2 .limit", {{ opacity: 0, scaleY: 0, duration: 0.5, ease: "expo.out" }}, {st(4) + 0.2});
tl.from("#s2 .rulebox", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, {st(4) + 3.6});

/* S3 */
tl.fromTo("#s3", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.inOut" }}, B[2]);
tl.from("#s3 .dot.a, #s3 .tl-lab.a", {{ opacity: 0, scale: 0.6, duration: 0.4, ease: "back.out(1.6)" }}, B[2] + 0.3);
tl.from("#s3 .tl-line", {{ scaleX: 0, duration: 1.4, ease: "power2.inOut" }}, B[2] + 0.6);
tl.from("#s3 .tl-mid", {{ opacity: 0, duration: 0.5, ease: "power1.out" }}, B[2] + 1.0);
tl.from("#s3 .dot.b, #s3 .tl-lab.b", {{ opacity: 0, scale: 0.6, duration: 0.4, ease: "back.out(1.6)" }}, B[2] + 1.9);
tl.from("#s3 .invoice", {{ opacity: 0, y: 80, rotation: 2, duration: 0.7, ease: "expo.out" }}, {st(6)});
tl.from("#s3 .stamp", {{ opacity: 0, scale: 2.2, duration: 0.35, ease: "power4.in" }}, {st(6) + 2.2});
tl.from("#s3 .pocket", {{ opacity: 0, y: 30, duration: 0.5, ease: "power2.out" }}, {st(7)});

/* S4 */
tl.fromTo("#s4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.inOut" }}, B[3]);
tl.from("#s4 .h", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, B[3] + 0.2);
tl.from("#st1", {{ opacity: 0, x: -90, duration: 0.55, ease: "expo.out" }}, {st(9)});
tl.from("#st2", {{ opacity: 0, x: -90, duration: 0.55, ease: "expo.out" }}, {st(10)});
tl.from("#st3", {{ opacity: 0, x: -90, duration: 0.55, ease: "expo.out" }}, {st(11)});

/* S5 */
tl.fromTo("#s5", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.inOut" }}, B[4]);
tl.from("#s5h", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, B[4] + 0.2);
tl.from("#s5 .bubble", {{ opacity: 0, scale: 0.6, y: 40, duration: 0.6, ease: "back.out(1.6)" }}, {st(12) + 1.2});
tl.to("#s5 .bubble", {{ scale: 1.06, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {st(12) + 2.2});
tl.from("#s5 .logo", {{ opacity: 0, scale: 0.75, duration: 0.7, ease: "expo.out" }}, {st(13)});
tl.from("#s5 .url", {{ opacity: 0, duration: 0.5, ease: "power1.out" }}, {st(13) + 0.5});

/* captions */
const CAPS = {cap_js};
CAPS.forEach(([a, b], n) => {{
  tl.fromTo("#c" + n, {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.1, ease: "power2.out", immediateRender: false }}, a);
  tl.to("#c" + n, {{ opacity: 0, duration: 0.06, ease: "none" }}, Math.max(a + 0.12, b - 0.04));
}});

window.__timelines["short-08-hst"] = tl;
"""

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Metarithmika Short 8: HST registration</title>
<script src="gsap.min.js"></script>
<style>{css}</style>
</head>
<body>{body}
<script>{js}</script>
</body>
</html>
"""
open('index.html', 'w').write(page)
print('captions', len(caps), 'total', TOTAL)
