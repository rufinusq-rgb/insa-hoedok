import json,pickle,re,os
F=json.load(open('/home/claude/fig/figs3.json'))
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
W={}
def words(rk):
    f=f'/home/claude/dm/data/{rk}_words.json'
    if rk not in W:W[rk]=json.load(open(f)) if os.path.exists(f) else {}
    return W[rk]
def spaced(l):
    ws=[q for q in words(l['rk']).get(str(l['p']),[]) if l['x']-.003<=q[0]+q[2]/2<=l['x']+l['w']+.003 and l['y']-.003<=q[1]+q[3]/2<=l['y']+l['h']+.003]
    ws.sort(key=lambda q:q[0])
    if not ws or sum(len(q[5])-1 for q in ws)!=len(l['t']):return l['t']
    out=[];i=0
    for q in ws:n=len(q[5])-1;out.append(l['t'][i:i+n]);i+=n
    return ' '.join(out)
for o in F:
    ls=sorted([l for l in L if l['rk']==o['rk'] and l['p']==o['p'] and abs(l['y']-o['cy'])<0.006 and l['x']>=o['cx']-0.005 and l['x']<o['x1']],key=lambda l:l['x'])
    t=' '.join(spaced(l) for l in ls)
    t=re.sub(r'^\s*(그림|표)\s*\d+\s*','',t).strip()
    for a,b in [('178','360°'),]:pass
    if o['kind']=='그림' and o['n']==178:t='360° feedback'
    if o['kind']=='그림' and o['n']==223:t='3층 보장체계 (three pillar system)'
    if o['kind']=='그림' and o['n']==231:t='2018년 근로기준법 개정안 통과 내용'
    if o['kind']=='그림' and o['n']==132:t='관리층 구분에 따라 요구되는 능력'
    o['t']=t or o['title']
json.dump(F,open('/home/claude/fig/figs4.json','w'),ensure_ascii=False,indent=0)
import random;random.seed(1)
for o in random.sample(F,25):print(o['kind'],o['n'],'|',o['t'])
print([ (o['kind'],o['n'],o['t']) for o in F if o['rk']=='r01'][:10])
