import re,sys,html
t=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
t=re.sub(r'(?s)<(script|style|svg|nav|header|footer).*?</\1>','',t)
t=re.sub(r'</(td|th)>',' | ',t); t=re.sub(r'</tr>|<br\s*/?>|</p>|</h\d>|</li>','\n',t)
t=re.sub(r'<[^>]+>','',t); t=html.unescape(t)
print('\n'.join(l.strip() for l in t.split('\n') if l.strip()))
