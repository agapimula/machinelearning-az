#!/usr/bin/env python3
"""Writes thumbnail.html (vertical 1080x1920) for Shorts 11-15 and extracts each background still."""
import subprocess, os
T = {
 'short-11-deductible-or-not': (4672, 4, 'Can you <span class="gold">write this off?</span>', ['Client lunch', 'Gym', 'Parking ticket', 'Laptop'], 'TAKE THE TEST'),
 'short-12-write-off-math': (47014, 4, '&ldquo;Just write it off&rdquo; <span class="red">costs you $888</span>', ['$1,000 spent', '&minus;$112 tax', '= $888 gone'], 'THE REAL MATH'),
 'short-13-platforms-report': (42123, 3, 'The CRA <span class="gold">already knows</span>', ['Selling online', 'Renting a room', 'Driving &amp; delivery'], 'APPS REPORT YOU'),
 'short-14-hst-trust': (21780, 3, '<span class="red">$130</span> of this <span class="gold">was never yours</span>', ['$1,130 paid', '$130 is HST'], 'ONTARIO HST'),
 'short-15-never-do': (45922, 3, '3 things I&rsquo;d <span class="red">never</span> do', ['No-receipt cash', 'Ignored instalments', '60-day invoices'], 'BOOKKEEPER RULES'),
}
CSS = """*{box-sizing:border-box;margin:0}body{background:#111A22;font-family:Inter,sans-serif}
#v{position:relative;width:1080px;height:1920px;overflow:hidden;background:#111A22;color:#E9E6DE}
#v img.bg{position:absolute;left:0;top:0;width:1080px;height:1080px;object-fit:cover;filter:saturate(.9)}
#v .fade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(17,26,34,.15) 0%,rgba(17,26,34,.35) 32%,#111A22 54%)}
.wrap{position:absolute;left:70px;right:70px;top:760px;display:flex;flex-direction:column;align-items:center;gap:44px;text-align:center}
.pill{background:#D9B86F;color:#111A22;font-weight:900;font-size:44px;letter-spacing:5px;padding:20px 44px;border-radius:999px}
.h{font-family:"Playfair Display",serif;font-weight:800;font-size:124px;line-height:1.02;letter-spacing:-1px;color:#fff;text-shadow:0 8px 40px rgba(0,0,0,.6)}
.gold{color:#EFD397}.red{color:#F0866B}
.chips{display:flex;flex-wrap:wrap;gap:18px;justify-content:center}
.chips span{background:#19232C;border:3px solid #D9B86F;color:#EFD397;font-weight:800;font-size:42px;padding:16px 28px;border-radius:999px}
.brand{position:absolute;left:0;right:0;bottom:110px;display:flex;align-items:center;justify-content:center;gap:20px;font-weight:700;font-size:38px;letter-spacing:2px}
.brand img{width:96px;height:96px}"""
for d, (clip, t, h, chips, pill) in T.items():
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f'stock/mk-{clip}.mp4', '-frames:v', '1', '-q:v', '3', f'{d}/thumb-bg.jpg'], check=True)
    open(f'{d}/thumbnail.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><title>Thumbnail</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@700;800;900&family=Playfair+Display:wght@800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div id="v"><img class="bg" src="thumb-bg.jpg" alt=""><div class="fade"></div>
<div class="wrap"><div class="pill">{pill}</div><div class="h">{h}</div><div class="chips">{''.join(f'<span>{c}</span>' for c in chips)}</div></div>
<div class="brand"><img src="logo.png" alt="">metarithmika.ca</div></div><div id="w" style="display:none"></div></body></html>''')
print('ok')
