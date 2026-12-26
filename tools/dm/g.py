import pickle,json,sys,re
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
LAB={}
for k in range(1,12):
    rk=f'r{k:02d}';d=json.load(open(f'/home/claude/dm/data/{rk}.json'))
    for pg in d['pages']:LAB[(rk,pg['i'])]=pg.get('label')
rks=sys.argv[1].split(',');lo,hi=(int(x) for x in sys.argv[2].split('-'))
for pat in sys.argv[3:]:
    print('##',pat)
    for l in L:
        if l['rk'] in rks and lo<=int(LAB[(l['rk'],l['p'])] or 0)<=hi and re.search(pat,l['t']):
            print(f"  {l['rk']} {LAB[(l['rk'],l['p'])]} {l['y']:.3f} {l['t'][:80]}")
