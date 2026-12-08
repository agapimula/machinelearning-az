# Metarithmika 3D logo intro (Blender)

`intro.py` builds and renders a 5-second 1080x1920 logo intro in Blender (tested on Blender 4.0, CPU, Cycles):
a gold three-bar emblem with a rising arrow, the METARITHMIKA wordmark and subtitle, a slow camera push-in and a light sweep.

Render: `blender -b -P intro.py -- <frames_dir> --samples 40`, then encode the PNG frames with ffmpeg.
Test one frame: `blender -b -P intro.py -- test --test 140 --samples 48`.

Fonts: Cinzel (Natanael Gama), SIL Open Font License 1.1, from Google Fonts.
