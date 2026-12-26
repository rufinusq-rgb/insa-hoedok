import pickle,json,sys
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
LAB={}
for k in range(1,12):
    rk=f'r{k:02d}';d=json.load(open(f'/home/claude/dm/data/{rk}.json'))
    for pg in d['pages']:LAB[(rk,pg['i'])]=pg.get('label')
INV={(rk,str(v)):p for (rk,p),v in LAB.items()}
rk=sys.argv[1]
for lab in sys.argv[2].split(','):
    p=INV[(rk,lab)]
    print('=====',rk,lab)
    ls=sorted([l for l in L if l['rk']==rk and l['p']==p],key=lambda l:(round(l['y'],3),l['x']))
    for l in ls:print(f"{l['y']:.3f} {l['x']:.2f} {'' if l['cb'] else '!'}{l['t'][:75]}")
