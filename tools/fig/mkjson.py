import json,os
F=json.load(open('/home/claude/fig/figs4.json'))
S={}
if os.path.exists('/home/claude/fig/simp'):
    for f in os.listdir('/home/claude/fig/simp'):
        if f.endswith('.svg'):S[f[:-4]]=open('/home/claude/fig/simp/'+f).read().strip()
CF=json.load(open('/home/claude/fig/cropfix.json')) if os.path.exists('/home/claude/fig/cropfix.json') else {}
for o in F:o.update(CF.get(o['kind']+str(o['n']),{}))
NOTE=json.load(open('/home/claude/fig/notes.json')) if os.path.exists('/home/claude/fig/notes.json') else {}
TB=json.load(open('/home/claude/fig/tb/final.json')) if os.path.exists('/home/claude/fig/tb/final.json') else {}
items=[]
for o in F:
    k=o['kind']+str(o['n'])
    it={'k':k,'kind':o['kind'],'n':o['n'],'t':o['t'],'rk':o['rk'],'lp':o['p'],'r':[round(o['x0'],4),round(max(0,o['top']),4),round(o['x1']-o['x0'],4),round(min(1,o['bot'])-max(0,o['top']),4)]}
    if k in S:it['s']=S[k]
    if k in NOTE:it['note']=NOTE[k]
    if k in TB and o['kind']=='표':it['h']=TB[k]
    items.append(it)
ks=[i['k'] for i in items];assert len(ks)==len(set(ks)),[k for k in ks if ks.count(k)>1]
json.dump({'v':1,'items':items},open('/home/claude/insa-hoedok/figs.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(items),sum(1 for i in items if 's' in i),sum(1 for i in items if 'h' in i),os.path.getsize('/home/claude/insa-hoedok/figs.json'))
