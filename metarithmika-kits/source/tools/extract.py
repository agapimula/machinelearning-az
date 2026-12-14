import re,sys,html,json
out={}
for p in "ab bc mb nb nl ns nt nu on pe qc sk yt".split():
    t=open(f"rate_{p}.html",encoding='utf-8',errors='ignore').read()
    t=re.sub(r'(?s)<(script|style).*?</\1>','',t)
    t=re.sub(r'</(td|th)>',' | ',t); t=re.sub(r'</tr>|<br\s*/?>|</p>','\n',t)
    t=html.unescape(re.sub(r'<[^>]+>','',t))
    lines=[l.strip().lstrip('﻿') for l in t.split('\n') if l.strip()]
    rows=[l for l in lines if re.match(r'^(first|over) \$',l)]
    prov=[];comb=[]
    for r in rows:
        c=[x.strip() for x in r.split('|') if x.strip()]
        if len(c)==4: prov.append((c[2],c[3]))
        elif len(c)>=10: comb.append((c[5],c[6]))
    bpa=[l for l in lines if re.search(r'(basic personal amount|personal amount)',l,re.I) and '$' in l][:6]
    out[p]={'prov':prov,'comb':comb,'bpa':bpa}
json.dump(out,open('../brackets_raw.json','w'),indent=1)
for p,v in out.items():
    print('==',p,'prov',v['prov']); print('  comb',v['comb']); print('  bpa',v['bpa'][:4])
