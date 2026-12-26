import json,pickle,re,os,html,sys
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
F={o['kind']+str(o['n']):o for o in json.load(open('figs4.json'))}
def nz(s):return re.sub(r'[\s·ㆍ‧\-–,./()\[\]〈〉<>“”"\'?:;~※↑↓→←①-⑳|=+\*&%]','',s).lower()
def svgtext(k):
    s=open(f'simp/{k}.svg').read();return nz(html.unescape(''.join(re.findall(r'>([^<]+)</text>',s))))
if __name__!="__main__":keys=[]
else:keys=sys.argv[1].split(',') if len(sys.argv)>1 else sorted(f[:-4] for f in os.listdir('simp'))
for k in keys:
    o=F[k];st=svgtext(k)
    ls=[l for l in L if l['rk']==o['rk'] and l['p']==o['p'] and o['cy']+0.012<l['y']<o['bot'] and o['x0']-0.01<=l['x']<=o['x1']]
    miss=[l['t'] for l in sorted(ls,key=lambda l:(l['y'],l['x'])) if nz(l['t']) and nz(l['t']) not in st and not re.match(r'^자료',l['t'])]
    print(k,'|',len(ls),'| 빠짐:',miss[:40])
