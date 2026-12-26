import json,pickle,sys
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
F={o['kind']+str(o['n']):o for o in json.load(open('/home/claude/fig/figs4.json'))}
for k in sys.argv[1].split(','):
    o=F[k];print('##',k,o['t'])
    W=o['x1']-o['x0'];H=o['bot']-o['top']
    for l in sorted([l for l in L if l['rk']==o['rk'] and l['p']==o['p'] and o['cy']+0.012<l['y']<o['bot'] and o['x0']-0.01<=l['x']<=o['x1']],key=lambda l:(round(l['y'],3),l['x'])):
        print(f"{int((l['x']-o['x0'])/W*800):4d} {int((l['y']-o['top'])/H*100):3d}  {l['t']}")
