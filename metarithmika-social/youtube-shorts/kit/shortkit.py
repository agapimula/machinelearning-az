"""Shared builder for Metarithmika b-roll Shorts (HyperFrames).
Layout: stock clip as a sharp 16:9 band (y 240-848) over a blurred, darkened copy of itself;
graphics go on the band (stamps) and in the panel below (y 880-1270); captions sit at y 1300."""
import html, json, os, re, subprocess
BAND_Y, BAND_H = 240, 608
STOCK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'stock')

BASE_CSS = """
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#111A22}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#111A22;font-family:"Inter",sans-serif;color:#E9E6DE}
.scene{position:absolute;inset:0;overflow:hidden}
.scene.plain{background:radial-gradient(ellipse 80% 45% at 50% 30%,#1d2a36 0%,#111A22 70%)}
.vw{position:absolute;inset:0}
.vw video{width:1080px;height:1920px;object-fit:cover;display:block}
.bandline{position:absolute;left:0;right:0;top:848px;height:6px;background:#D9B86F}
.shade{position:absolute;left:0;right:0;top:848px;bottom:0;background:linear-gradient(180deg,rgba(17,26,34,.92),rgba(17,26,34,.75) 60%,rgba(17,26,34,.9))}
.content{display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;height:100%;padding:200px 90px 680px;gap:36px;text-align:center}
.panel{position:absolute;left:70px;right:70px;top:880px;height:400px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;text-align:center}
.onband{position:absolute;left:0;right:0;top:240px;height:608px}
.serif{font-family:"Playfair Display",Georgia,serif;font-weight:600}
.gold{color:#EFD397}.red{color:#F0A08A}.mute{color:#A9B2BA}
.h{font-size:76px;line-height:1.1;margin:0;max-width:920px}
.h2{font-size:58px;line-height:1.15;margin:0;max-width:920px}
.badge{display:inline-flex;align-items:center;gap:14px;background:#D9B86F;color:#111A22;font-size:30px;font-weight:800;letter-spacing:5px;padding:14px 28px;border-radius:999px}
.kicker{position:absolute;top:120px;left:0;right:0;display:flex;justify-content:center}
.stamp{position:absolute;left:50%;top:50%;width:420px;margin-left:-210px;margin-top:-110px;height:220px;border:12px solid;border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;font-size:110px;letter-spacing:6px;line-height:1;background:rgba(17,26,34,.55);transform:rotate(-8deg)}
.stamp small{font-size:30px;letter-spacing:4px;margin-top:8px}
.stamp.yes{border-color:#7FCB8E;color:#9BE0A8}.stamp.no{border-color:#C2492E;color:#F0A08A}.stamp.half{border-color:#D9B86F;color:#EFD397}
.chip{background:#19232C;border:2px solid #D9B86F;color:#EFD397;font-size:36px;font-weight:700;padding:18px 30px;border-radius:999px}
.chip.bad{border-color:#C2492E;color:#F0A08A;background:#2a1f1c}
.chips{display:flex;gap:18px;flex-wrap:wrap;justify-content:center}
.card{background:#19232C;border:1px solid #2c3a47;border-radius:26px;padding:28px 34px}
.paper{background:#F7F6F2;color:#111A22;border-radius:24px;padding:28px 36px;box-shadow:0 30px 70px rgba(0,0,0,.5)}
.num{font-variant-numeric:tabular-nums}
#caps{position:absolute;left:90px;right:150px;top:1300px;height:170px;z-index:90}
.cap{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-size:58px;font-weight:800;line-height:1.15;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.7);opacity:0}
.cta{display:flex;flex-direction:column;align-items:center;gap:34px}
.bubble{position:relative;background:#F7F6F2;color:#111A22;border-radius:36px;padding:34px 56px;display:flex;align-items:center;gap:30px;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.bubble:after{content:"";position:absolute;left:70px;bottom:-30px;border:18px solid transparent;border-top:24px solid #F7F6F2;border-bottom:0}
.bubble small{font-size:32px;color:#5a6470;font-weight:600}
.bubble b{font-size:92px;font-weight:800;letter-spacing:4px;color:#8A6A23}
.logo{width:220px;height:220px}
.url{font-size:36px;font-weight:600;letter-spacing:2px}
"""

class Short:
    def __init__(self, d, comp_id):
        self.d, self.id = d, comp_id
        T = json.load(open(os.path.join(d, 'timing.json')))
        self.T = T; self.S = {s['i']: s for s in T['sentences']}
        self.total = round(T['total'] + 0.05, 2)
        self.scenes = []; self.js = []

    def st(self, i, f=0.0):
        s = self.S[i]; return round(s['start'] + (s['end'] - s['start']) * f, 3)

    def scene(self, first_sentence, inner, broll=None, offsets=None):
        """broll: list of stock ids shown in sequence over the scene (or None for a plain graphic scene)."""
        start = 0 if not self.scenes else round(self.st(first_sentence) - 0.2, 2)
        self.scenes.append({'start': start, 'inner': inner, 'broll': broll, 'offsets': offsets or [1.0] * len(broll or [])})

    def add(self, s): self.js.append(s)

    def _caps(self):
        caps = []
        for s in self.T['sentences']:
            chunks, cur = [], []
            for w in s['text'].split():
                cur.append(w)
                if len(cur) == 4 or re.search(r'[.,:?!]$', w): chunks.append(' '.join(cur)); cur = []
            if cur: chunks.append(' '.join(cur))
            tc = sum(len(c) for c in chunks); t = s['start']; span = s['end'] - s['start']
            for c in chunks:
                dd = span * len(c) / tc; caps.append((round(t, 3), round(t + dd, 3), c)); t += dd
        return caps

    def build(self, css=''):
        n = len(self.scenes); bounds = [s['start'] for s in self.scenes] + [self.total]
        parts = []; prep = []
        for k, sc in enumerate(self.scenes, 1):
            a = bounds[k-1]; dur = round(bounds[k] - a + (0.4 if k < n else 0), 2); sc['dur'] = dur
            hidden = '' if k == 1 else ';opacity:0'
            if sc['broll']:
                parts.append(f'<div class="vw" id="vw{k}" style="z-index:{2*k-1}{hidden}"><video id="v{k}" src="broll/s{k}.mp4" data-start="{a}" data-duration="{dur}" data-track-index="{4 + k % 2}" muted playsinline></video></div>')
                prep.append({'scene': k, 'dur': dur, 'clips': sc['broll'], 'offsets': sc['offsets']})
                cls = 'scene clip'; extra = '<div class="bandline"></div><div class="shade"></div>'
            else:
                cls = 'scene clip plain'; extra = ''
            parts.append(f'<div id="s{k}" class="{cls}" data-start="{a}" data-duration="{dur}" data-track-index="{1 + (k+1) % 2}" style="z-index:{2*k}{hidden}">{extra}{sc["inner"]}</div>')
        caps = self._caps()
        cap_html = '\n'.join(f'<div class="cap" id="c{i}">{html.escape(c)}</div>' for i, (_, _, c) in enumerate(caps))
        fades = ''.join(
            f'tl.fromTo("#s{k}",{{opacity:0}},{{opacity:1,duration:0.4,ease:"power1.inOut"}},{bounds[k-1]});'
            + (f'tl.fromTo("#vw{k}",{{opacity:0}},{{opacity:1,duration:0.4,ease:"power1.inOut"}},{bounds[k-1]});' if self.scenes[k-1]['broll'] else '')
            for k in range(2, n + 1))
        doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920">
<style>{BASE_CSS}{css}</style></head><body>
<div id="root" data-composition-id="{self.id}" data-start="0" data-duration="{self.total}" data-width="1080" data-height="1920">
<audio id="vo" src="narration.wav" data-start="0" data-duration="{self.T['total']}" data-track-index="0" data-volume="1"></audio>
{chr(10).join(parts)}
<div id="caps" class="clip" data-start="0" data-duration="{self.total}" data-track-index="3">
{cap_html}
</div>
</div>
<script src="gsap.min.js"></script>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{fades}
{chr(10).join(self.js)}
const CAPS = {json.dumps([[a, b] for a, b, _ in caps])};
CAPS.forEach(([a,b],n)=>{{ tl.fromTo("#c"+n,{{opacity:0,scale:0.92}},{{opacity:1,scale:1,duration:0.1,ease:"power2.out",immediateRender:false}},a);
  tl.to("#c"+n,{{opacity:0,duration:0.06,ease:"none"}},Math.max(a+0.12,b-0.04)); }});
window.__timelines["{self.id}"] = tl;
</script></body></html>
"""
        open(os.path.join(self.d, 'index.html'), 'w').write(doc)
        json.dump(prep, open(os.path.join(self.d, 'broll.json'), 'w'), indent=1)
        print('built', self.id, 'scenes', [round(b, 2) for b in bounds])

def prep_broll(d):
    """Render each b-roll scene to a 1080x1920 clip: sharp 16:9 band over a blurred, darkened fill."""
    os.makedirs(os.path.join(d, 'broll'), exist_ok=True)
    for p in json.load(open(os.path.join(d, 'broll.json'))):
        seg = (p['dur'] + 0.3) / len(p['clips']); ins = []; fc = ''
        for j, (cid, off) in enumerate(zip(p['clips'], p['offsets'])):
            ins += ['-stream_loop', '-1', '-ss', str(off), '-t', f'{seg:.3f}', '-i', os.path.join(STOCK, f'mk-{cid}.mp4')]
            fc += f'[{j}:v]setpts=PTS-STARTPTS,fps=30,format=yuv420p[i{j}];'
        fc += ''.join(f'[i{j}]' for j in range(len(p['clips']))) + f'concat=n={len(p["clips"])}:v=1:a=0[c];'
        fc += ('[c]split[a][b];[a]scale=3414:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.22:saturation=0.8[bg];'
               f'[b]scale=1080:{BAND_H}[fg];[bg][fg]overlay=0:{BAND_Y}[o]')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '20',
                        '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', os.path.join(d, 'broll', f's{p["scene"]}.mp4')], check=True)
    print('broll ready', d)

CHECK = '<svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="#111A22" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L19 7"/></svg>'

def cta(word, line, closer):
    return f'''<div class="content"><div class="cta">
<div class="bubble" id="bub"><small>Comment</small><b>{word}</b></div>
<div style="font-size:40px;font-weight:600;max-width:880px" id="ctal">{line}</div>
<h2 class="h serif" id="ctah" style="font-size:60px">{closer}</h2>
<img class="logo" id="ctalogo" src="logo.png" alt="Metarithmika logo"><div class="url" id="ctaurl">metarithmika.ca</div></div></div>'''

def cta_js(k, t_bub, t_close):
    return f'''tl.from("#bub",{{opacity:0,scale:0.6,y:40,duration:0.6,ease:"back.out(1.8)"}},{t_bub});
tl.to("#bub",{{scale:1.06,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{t_bub}+0.7);
tl.from("#ctal",{{opacity:0,y:30,duration:0.5,ease:"power2.out"}},{t_bub}+0.4);
tl.from("#ctah",{{opacity:0,y:40,duration:0.6,ease:"power3.out"}},{t_close});
tl.from("#ctalogo, #ctaurl",{{opacity:0,y:30,duration:0.5,stagger:0.12,ease:"power2.out"}},{t_close}+0.3);'''
