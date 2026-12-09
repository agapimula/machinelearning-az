#!/usr/bin/env python3
"""Builds index.html for Short #1 (one bank account) from timing.json."""
import json, html, re
T = json.load(open('timing.json')); S = {s['i']: s for s in T['sentences']}
TOTAL = round(T['total'] + 0.05, 2)
def st(i, f=0.0): s = S[i]; return round(s['start'] + (s['end'] - s['start']) * f, 3)
B = [0, round(st(2) - 0.2, 2), round(st(5) - 0.25, 2), round(st(7) - 0.2, 2), round(st(10) - 0.2, 2), round(st(11) - 0.2, 2), TOTAL]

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

ROWS = [("1", "STAPLES #214", "84.20"), ("2", "UBER TRIP", "23.50"), ("3", "COSTCO WHOLESALE", "212.67"), ("4", "NETFLIX.COM", "16.99")]
def rows(prefix, q=False):
    return ''.join(f'<div class="tx" id="{prefix}{n}"><span class="no">{n}</span><span class="nm">{nm}</span><b>-${amt}</b>'
                   + (f'<span class="qm" id="{prefix}q{n}">?</span>' if q else '') + '</div>' for n, nm, amt in ROWS)

css = """
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#111A22}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#111A22;font-family:"Inter",sans-serif;color:#E9E6DE}
.scene{position:absolute;inset:0;overflow:hidden;background:radial-gradient(ellipse 80% 45% at 50% 28%,#1d2a36 0%,#111A22 70%)}
.content{display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;height:100%;padding:210px 90px 700px;gap:40px;text-align:center}
.serif{font-family:"Playfair Display",Georgia,serif;font-weight:600}
.gold{color:#EFD397}.red{color:#F0A08A}
.h{font-size:78px;line-height:1.1;margin:0;max-width:900px}
.badge{display:inline-flex;align-items:center;gap:14px;background:#D9B86F;color:#111A22;font-size:30px;font-weight:800;letter-spacing:5px;padding:14px 28px;border-radius:999px}
#caps{position:absolute;left:90px;right:150px;top:1300px;height:170px;z-index:20}
.cap{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-size:58px;font-weight:800;line-height:1.15;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6);opacity:0}
/* S1 */
.flow{position:relative;width:860px;height:470px}
.flow > svg{position:absolute;inset:0}
.flow > svg path{stroke:#D9B86F;stroke-width:6;fill:none;stroke-dasharray:400;stroke-dashoffset:0}
.src{position:absolute;top:0;width:250px;display:flex;flex-direction:column;align-items:center;gap:12px;font-size:32px;font-weight:600}
.src .ic{width:120px;height:120px;border-radius:30px;background:#19232C;border:3px solid #2c3a47;display:flex;align-items:center;justify-content:center}
.src.a{left:40px}.src.b{right:40px}
.acct{position:absolute;left:230px;bottom:0;width:400px;height:200px;border-radius:26px;background:linear-gradient(135deg,#D9B86F,#8A6A23);color:#111A22;padding:30px;text-align:left;box-shadow:0 30px 70px rgba(0,0,0,.5)}
.acct b{display:block;font-size:36px}.acct span{font-size:26px;font-weight:600;letter-spacing:3px}
.acct i{position:absolute;right:30px;bottom:28px;width:70px;height:50px;border-radius:8px;background:rgba(17,26,34,.35)}
/* statement */
.stmt{width:880px;background:#F7F6F2;color:#111A22;border-radius:26px;padding:30px 36px;display:flex;flex-direction:column;gap:6px;box-shadow:0 30px 70px rgba(0,0,0,.5);text-align:left}
.stmt h4{margin:0 0 10px;font-size:28px;letter-spacing:3px;color:#5a6470}
.tx{position:relative;display:flex;align-items:center;gap:24px;padding:20px 6px;border-top:2px solid #e2ddd0;font-size:38px;font-weight:600}
.tx .no{flex:none;width:58px;height:58px;border-radius:50%;background:#111A22;color:#EFD397;font-size:32px;font-weight:800;display:flex;align-items:center;justify-content:center}
.tx .nm{flex:1;font-family:"Courier New",monospace;font-weight:700;font-size:34px;white-space:nowrap}
.tx b{font-variant-numeric:tabular-nums}
.qm{flex:none;width:60px;height:60px;border-radius:50%;background:#C2492E;color:#fff;font-size:44px;font-weight:800;display:flex;align-items:center;justify-content:center}
.ask{font-size:46px;font-weight:700;max-width:900px;line-height:1.25}
.row2{display:flex;align-items:center;gap:40px}
.timer{position:relative;width:150px;height:150px}
.timer svg{position:absolute;inset:0;transform:rotate(-90deg)}
.timer circle{fill:none;stroke-width:12}
.timer .bg{stroke:#2c3a47}.timer .fg{stroke:#D9B86F;stroke-dasharray:408;stroke-dashoffset:0;stroke-linecap:round}
.timer .num{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:72px;font-weight:800;color:#EFD397;opacity:0}
.chip{background:#19232C;border:2px solid #D9B86F;color:#EFD397;font-size:38px;font-weight:700;padding:20px 32px;border-radius:999px}
.chip.bad{border-color:#C2492E;color:#F0A08A;background:#2a1f1c}
.chips{display:flex;gap:20px;flex-wrap:wrap;justify-content:center}
/* S4 split */
.split{display:flex;gap:30px;width:900px}
.col{flex:1;background:#19232C;border:1px solid #2c3a47;border-radius:26px;padding:28px;display:flex;flex-direction:column;gap:18px}
.col h5{margin:0;font-size:32px;letter-spacing:4px;color:#D9B86F}
.col.p h5{color:#A9B2BA}
.pill{background:#F7F6F2;color:#111A22;border-radius:16px;padding:20px 22px;font-family:"Courier New",monospace;font-weight:700;font-size:28px;text-align:left}
.cards{display:flex;gap:24px}
.card{width:300px;height:180px;border-radius:22px;padding:24px;text-align:left;color:#111A22;font-weight:800;font-size:28px;display:flex;flex-direction:column;justify-content:space-between}
.card.b{background:linear-gradient(135deg,#D9B86F,#8A6A23)}.card.p{background:linear-gradient(135deg,#d6dbe0,#8d98a2)}
.card small{font-size:22px;letter-spacing:3px;font-weight:700}
/* S5 */
.ben{display:flex;flex-direction:column;gap:26px;width:900px}
.bn{display:flex;align-items:center;gap:30px;background:#19232C;border:1px solid #2c3a47;border-radius:24px;padding:30px 36px;font-size:42px;font-weight:600;text-align:left}
.bn .e{flex:none;width:80px;height:80px;border-radius:50%;background:#D9B86F;display:flex;align-items:center;justify-content:center}
.bn svg{width:44px;height:44px}
/* S6 */
.bubble{position:relative;background:#F7F6F2;color:#111A22;border-radius:36px;padding:36px 56px;display:flex;align-items:center;gap:30px;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.bubble:after{content:"";position:absolute;left:70px;bottom:-30px;border:18px solid transparent;border-top:24px solid #F7F6F2;border-bottom:0}
.bubble small{font-size:32px;color:#5a6470;font-weight:600}
.bubble b{font-size:96px;font-weight:800;letter-spacing:4px;color:#8A6A23}
.get{font-size:40px;font-weight:600}
.logo{width:240px;height:240px}
.url{font-size:36px;font-weight:600;letter-spacing:2px}
"""
ICON_BRIEF = '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#EFD397" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/></svg>'
ICON_HOME = '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#EFD397" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>'
CHK = '<svg viewBox="0 0 24 24" fill="none" stroke="#111A22" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L19 7"/></svg>'

def sc(n, z, track):
    a = B[n-1]; d = (B[n] - a) + (0.4 if n < 6 else 0)
    op = '' if n == 1 else ';opacity:0'
    return f'<div id="s{n}" class="scene clip" data-start="{a}" data-duration="{d:.2f}" data-track-index="{track}" style="z-index:{z}{op}">'

body = f"""
<div id="root" data-composition-id="short-01-one-account" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
  <audio id="vo" src="narration.wav" data-start="0" data-duration="{T['total']}" data-track-index="0" data-volume="1"></audio>
  {sc(1,1,1)}<div class="content">
    <h2 class="h serif" id="s1h">One bank account <span class="red">for everything?</span></h2>
    <div class="flow">
      <svg viewBox="0 0 860 470"><path id="p1" d="M165 170 C165 260, 330 260, 380 300"/><path id="p2" d="M695 170 C695 260, 530 260, 480 300"/></svg>
      <div class="src a" id="sa"><div class="ic">{ICON_BRIEF}</div>Business</div>
      <div class="src b" id="sb"><div class="ic">{ICON_HOME}</div>Personal</div>
      <div class="acct" id="acct"><span>CHEQUING</span><b>1 account</b><i></i></div>
    </div>
  </div></div>
  {sc(2,2,2)}<div class="content">
    <div class="badge" id="qbadge">QUICK TEST</div>
    <div class="stmt" id="stmt2"><h4>BANK STATEMENT · CHEQUING</h4>{rows('a')}</div>
    <div class="ask" id="ask">Which can you <span class="gold">prove</span> is a business expense?</div>
    <div class="row2" id="r2"><div class="timer"><svg viewBox="0 0 150 150"><circle class="bg" cx="75" cy="75" r="65"/><circle class="fg" id="ring" cx="75" cy="75" r="65"/></svg>
      <div class="num" id="n3">3</div><div class="num" id="n2">2</div><div class="num" id="n1">1</div></div>
      <div class="chip" id="cm">Comment: 1, 2, 3 or 4</div></div>
  </div></div>
  {sc(3,3,1)}<div class="content">
    <div class="stmt" id="stmt3"><h4>BANK STATEMENT · CHEQUING</h4>{rows('b', True)}</div>
    <h2 class="h serif" id="s3h">You can&rsquo;t tell. <span class="gold">Neither can the CRA.</span></h2>
    <div class="chips"><span class="chip bad" id="bd1">Missed deductions</span><span class="chip bad" id="bd2">No proof</span></div>
  </div></div>
  {sc(4,4,2)}<div class="content">
    <div class="badge" id="fbadge">THE 10-MINUTE FIX</div>
    <div class="cards"><div class="card b" id="cb"><small>BUSINESS</small>Account + card</div><div class="card p" id="cp"><small>PERSONAL</small>Account + card</div></div>
    <div class="split">
      <div class="col b"><h5>BUSINESS</h5><div class="pill" id="pb1">STAPLES #214</div><div class="pill" id="pb2">UBER TRIP</div></div>
      <div class="col p"><h5>PERSONAL</h5><div class="pill" id="pp1">COSTCO WHOLESALE</div><div class="pill" id="pp2">NETFLIX.COM</div></div>
    </div>
  </div></div>
  {sc(5,5,1)}<div class="content">
    <h2 class="h serif" id="s5h">Then <span class="gold">everything gets easier</span></h2>
    <div class="ben">
      <div class="bn" id="bn1"><div class="e">{CHK}</div>Faster bookkeeping</div>
      <div class="bn" id="bn2"><div class="e">{CHK}</div>Deductions you can prove</div>
      <div class="bn" id="bn3"><div class="e">{CHK}</div>A smaller accountant bill</div>
    </div>
  </div></div>
  {sc(6,6,2)}<div class="content">
    <div class="bubble" id="bub"><small>Comment</small><b>SPLIT</b></div>
    <div class="get" id="get">Get our free checklist for <span class="gold">separating your finances</span></div>
    <h2 class="h serif" id="s6h" style="font-size:64px">The most expensive account <span class="gold">you&rsquo;ll ever have.</span></h2>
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

/* S1 hook */
tl.from("#s1h", {{ opacity: 0, y: 50, duration: 0.6, ease: "expo.out" }}, 0.15);
tl.from("#sa", {{ opacity: 0, x: -60, duration: 0.5, ease: "power3.out" }}, 0.6);
tl.from("#sb", {{ opacity: 0, x: 60, duration: 0.5, ease: "power3.out" }}, 0.8);
tl.from("#p1, #p2", {{ strokeDashoffset: 400, duration: 1.0, stagger: 0.15, ease: "power2.inOut" }}, 1.3);
tl.from("#acct", {{ opacity: 0, scale: 0.7, y: 40, duration: 0.6, ease: "back.out(1.6)" }}, 2.2);
tl.to("#acct", {{ rotation: -3, duration: 0.08, repeat: 7, yoyo: true, ease: "none" }}, {st(1, 0.75)});

/* S2 quiz */
fade("#s2", B[1]);
tl.from("#qbadge", {{ opacity: 0, scale: 0.5, duration: 0.5, ease: "back.out(2)" }}, B[1] + 0.2);
tl.to("#qbadge", {{ scale: 1.08, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, B[1] + 0.8);
tl.from("#stmt2", {{ opacity: 0, y: 70, duration: 0.6, ease: "expo.out" }}, {st(3)});
tl.from("#stmt2 .tx", {{ opacity: 0, x: -50, duration: 0.4, stagger: 0.25, ease: "power3.out" }}, {st(3, 0.12)});
tl.from("#ask", {{ opacity: 0, y: 30, duration: 0.5, ease: "power2.out" }}, {st(3, 0.4)});
tl.from("#r2", {{ opacity: 0, y: 30, duration: 0.5, ease: "power2.out" }}, {st(3, 0.85)});
tl.to("#ring", {{ strokeDashoffset: 408, duration: {round(st(4,1)-st(4,0.35)+0.3,2)}, ease: "none" }}, {st(4, 0.35)});
[["#n3", 0.42], ["#n2", 0.64], ["#n1", 0.84]].forEach(([id, f], i, arr) => {{
  const a = {S[4]['start']} + ({S[4]['end']} - {S[4]['start']}) * f;
  tl.fromTo(id, {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.15, ease: "power2.out", immediateRender: false }}, a);
  if (i < 2) tl.to(id, {{ opacity: 0, duration: 0.08, ease: "none" }}, {S[4]['start']} + ({S[4]['end']} - {S[4]['start']}) * arr[i + 1][1] - 0.05);
}});

/* S3 reveal */
fade("#s3", B[2]);
[1, 2, 3, 4].forEach(n => tl.from("#bq" + n, {{ opacity: 0, scale: 0.3, duration: 0.3, ease: "back.out(2.4)" }}, {st(5, 0.05)} + n * 0.12));
tl.from("#s3h", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, {st(5, 0.3)});
tl.from("#bd1", {{ opacity: 0, y: 30, duration: 0.4, ease: "expo.out" }}, {st(6, 0.45)});
tl.from("#bd2", {{ opacity: 0, y: 30, duration: 0.4, ease: "expo.out" }}, {st(6, 0.8)});

/* S4 fix */
fade("#s4", B[3]);
tl.from("#fbadge", {{ opacity: 0, scale: 0.5, duration: 0.5, ease: "back.out(2)" }}, B[3] + 0.2);
tl.from("#cb", {{ opacity: 0, x: -120, rotation: -8, duration: 0.6, ease: "expo.out" }}, {st(8, 0.4)});
tl.from("#cp", {{ opacity: 0, x: 120, rotation: 8, duration: 0.6, ease: "expo.out" }}, {st(8, 0.55)});
tl.from("#s4 .col", {{ opacity: 0, y: 40, duration: 0.5, stagger: 0.1, ease: "power2.out" }}, {st(9)});
tl.from("#pb1, #pb2", {{ opacity: 0, x: 220, duration: 0.5, stagger: 0.2, ease: "power3.out" }}, {st(9, 0.15)});
tl.from("#pp1, #pp2", {{ opacity: 0, x: -220, duration: 0.5, stagger: 0.2, ease: "power3.out" }}, {st(9, 0.55)});

/* S5 benefits */
fade("#s5", B[4]);
tl.from("#s5h", {{ opacity: 0, y: 40, duration: 0.5, ease: "power3.out" }}, B[4] + 0.15);
[["#bn1", 0.05], ["#bn2", 0.33], ["#bn3", 0.68]].forEach(([id, f]) => tl.from(id, {{ opacity: 0, x: -90, duration: 0.5, ease: "expo.out" }}, {S[10]['start']} + ({S[10]['end']} - {S[10]['start']}) * f));

/* S6 CTA */
fade("#s6", B[5]);
tl.from("#bub", {{ opacity: 0, scale: 0.6, y: 40, duration: 0.6, ease: "back.out(1.6)" }}, B[5] + 0.2);
tl.to("#bub", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut" }}, B[5] + 1.0);
tl.from("#get", {{ opacity: 0, y: 24, duration: 0.5, ease: "power2.out" }}, {st(11, 0.5)});
tl.from("#s6h", {{ opacity: 0, y: 40, duration: 0.6, ease: "power3.out" }}, {st(12, 0.2)});
tl.from("#s6 .logo", {{ opacity: 0, scale: 0.8, duration: 0.6, ease: "expo.out" }}, {st(12, 0.55)});
tl.from("#s6 .url", {{ opacity: 0, duration: 0.5, ease: "power1.out" }}, {st(12, 0.7)});

const CAPS = {cap_js};
CAPS.forEach(([a, b], n) => {{
  tl.fromTo("#c" + n, {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.1, ease: "power2.out", immediateRender: false }}, a);
  tl.to("#c" + n, {{ opacity: 0, duration: 0.06, ease: "none" }}, Math.max(a + 0.12, b - 0.04));
}});
window.__timelines["short-01-one-account"] = tl;
"""
open('index.html', 'w').write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Metarithmika Short 1: one bank account</title>
<script src="gsap.min.js"></script><style>{css}</style></head>
<body>{body}<script>{js}</script></body></html>
""")
print('captions', len(caps), 'total', TOTAL, 'B', B)
