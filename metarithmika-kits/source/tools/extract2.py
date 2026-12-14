import re,html,json
def num(s): return float(s.replace('$','').replace(',',''))
def thr(s):
    s=s.strip()
    if s.startswith('first'): return 0.0
    m=re.match(r'over \$([\d,]+)',s); return num(m.group(1))
out={}
for p in "ab bc mb nb nl ns nt nu on pe qc sk yt".split():
    t=open(f"rate_{p}.html",encoding='utf-8',errors='ignore').read()
    t=re.sub(r'(?s)<(script|style).*?</\1>','',t)
    t=re.sub(r'</(td|th)>',' | ',t); t=re.sub(r'</tr>|<br\s*/?>|</p>','\n',t)
    t=html.unescape(re.sub(r'<[^>]+>','',t))
    lines=[l.strip().lstrip('﻿') for l in t.split('\n') if l.strip()]
    d={'2026':{'comb':[],'prov':[]},'2027':{'comb':[],'prov':[]}}
    for r in lines:
        if not re.match(r'^(first|over) \$',r): continue
        c=[x.strip() for x in r.split('|') if x.strip()]
        if len(c)==4:
            d['2027']['prov'].append((thr(c[0]),float(c[1].rstrip('%'))/100)); d['2026']['prov'].append((thr(c[2]),float(c[3].rstrip('%'))/100))
        elif len(c)>=10:
            d['2027']['comb'].append((thr(c[0]),float(c[1].rstrip('%'))/100)); d['2026']['comb'].append((thr(c[5]),float(c[6].rstrip('%'))/100))
    out[p.upper()]=d
fed={'2026':[(0,.14),(58523,.205),(117045,.26),(181440,.29),(258482,.33)],'2027':[(0,.14),(60044,.205),(120088,.26),(186157,.29),(265203,.33)]}
out['FED']=fed
json.dump(out,open('../brackets.json','w'),indent=0)
for k,v in out.items():
    if k!='FED': print(k,len(v['2026']['comb']),len(v['2027']['comb']),v['2027']['comb'][:2])
