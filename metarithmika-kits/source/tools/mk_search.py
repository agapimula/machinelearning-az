import re,sys,subprocess,html
for q in sys.argv[1:]:
    out=subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0',f'https://mixkit.co/free-stock-video/{q}/'],capture_output=True,text=True).stdout
    items=re.findall(r'videos/(\d+)/\1-thumb-360-0\.jpg" class="item-grid-video-player__thumb" alt="([^"]*)"',out)
    print(f'== {q}')
    for i,a in items[:14]: print(' ',i,html.unescape(a))
