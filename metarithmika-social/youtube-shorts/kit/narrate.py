#!/usr/bin/env python3
"""Per-sentence Kokoro narration -> narration.wav + timing.json.
Usage: narrate.py <short_dir>  (run with herk-edit-kit available at repo root)
A line may end with [p=SECONDS] to hold a pause after it (default 0.28 s)."""
import json, os, re, subprocess, sys
d = os.path.abspath(sys.argv[1]); kit = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../herk-edit-kit'))
os.makedirs(f'{d}/seg', exist_ok=True)
lines = [l.strip() for l in open(f'{d}/sentences.txt') if l.strip()]
SPEED, LEAD = 1.07, 0.25
items = []
for i, l in enumerate(lines, 1):
    m = re.search(r'\s*\[p=([\d.]+)\]$', l); gap = float(m.group(1)) if m else 0.28
    text = l[:m.start()] if m else l
    items.append((i, text, gap))
    open(f'{d}/seg/{i:02d}.txt', 'w').write(text + '\n')
    raw = f'{d}/seg/r{i:02d}.wav'
    if not os.path.exists(raw):
        subprocess.run(['npx', 'hyperframes', 'tts', f'{d}/seg/{i:02d}.txt', '--voice', 'af_nova', '--output', raw], cwd=kit, check=True, capture_output=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ar', '48000', '-ac', '1', f'{d}/seg/t{i:02d}.wav'], check=True)
t = LEAD; out = []; inputs = ['-f', 'lavfi', '-t', str(LEAD), '-i', 'anullsrc=r=48000:cl=mono']; fc = '[0]'; n = 1
for i, text, gap in items:
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{d}/seg/t{i:02d}.wav']))
    out.append({'i': i, 'text': text, 'start': round(t / SPEED, 3), 'end': round((t + dur) / SPEED, 3)})
    inputs += ['-i', f'{d}/seg/t{i:02d}.wav', '-f', 'lavfi', '-t', str(gap if i < len(items) else 0.6), '-i', 'anullsrc=r=48000:cl=mono']
    fc += f'[{n}][{n+1}]'; n += 2; t += dur + (gap if i < len(items) else 0.6)
fc += f'concat=n={n}:v=0:a=1,atempo={SPEED},loudnorm=I=-16:TP=-1.5[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[a]', '-ar', '48000', f'{d}/narration.wav'], check=True)
total = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{d}/narration.wav']))
json.dump({'total': round(total, 3), 'sentences': out}, open(f'{d}/timing.json', 'w'), indent=1)
print(os.path.basename(d), round(total, 2), 's')
