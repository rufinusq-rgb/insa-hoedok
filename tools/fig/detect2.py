import pickle,re,json,os
import numpy as np
from PIL import Image
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
LAB={}
for k in range(1,12):
    rk=f'r{k:02d}';d=json.load(open(f'/home/claude/dm/data/{rk}.json'))
    for pg in d['pages']:LAB[(rk,pg['i'])]=pg.get('label')
BY={}
for l in L:BY.setdefault((l['rk'],l['p']),[]).append(l)
OLD={(o['n'],o['rk'],o['p']):o for o in json.load(open('/home/claude/fig/figs0_old.json'))}
CAP=re.compile(r'^(그림|표)\s*(\d+)(.*)$')
caps=[]
for l in L:
    m=CAP.match(l['t'])
    if not m:continue
    num=m.group(2);rest=m.group(3).strip()
    FIX={'178360':('178','360°'),'2233':('223','3'),'2312018':('231','2018')}
    if num in FIX: num,pre=FIX[num];rest=pre+rest
    if len(num)<=3: caps.append((l,m.group(1),int(num),rest))
IMC={}
def img(rk,p):
    f=f'/home/claude/dmimg/pages/{rk}/p{p:02d}.jpg'
    if not os.path.exists(f):return None
    if f not in IMC:
        a=np.asarray(Image.open(f).convert('RGB')).astype(int);IMC.clear();IMC[f]=a
    return IMC[f]
def analyze(a,x0,x1,y0,y1):
    H,W=a.shape[:2];sub=a[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]
    r,g,b=sub[...,0],sub[...,1],sub[...,2]
    blue=((b-r)>25)&(b>110)&((b-g)>5)
    dark=(r<150)&(g<150)&(b<150)
    bl=blue.sum(1);hl=dark.sum(1)/max(1,sub.shape[1])
    gr=(bl>=4)|(hl>0.35)
    return gr
out=[]
for l,kind,n,title in caps:
    rk,p=l['rk'],l['p'];ls=sorted(BY[(rk,p)],key=lambda q:q['y'])
    if not title:
        same=sorted([q for q in ls if q is not l and abs(q['y']-l['y'])<0.006 and q['x']>l['x']],key=lambda q:q['x'])
        title=''.join(q['t'] for q in same)
    cy=l['y'];cx=l['x']
    others=[c for c in caps if c[0]['rk']==rk and c[0]['p']==p and c[0] is not l]
    side=[c for c in others if abs(c[0]['y']-cy)<0.012]
    x0,x1=0.08,0.94
    if side:
        o=side[0][0]
        if o['x']>cx: x1=o['x']-0.012
        else: x0=cx-0.015
    if cx>0.55 and not side: x0=cx-0.015
    lim=min([c[0]['y']-0.01 for c in others if c[0]['y']>cy+0.01 and not (abs(c[0]['y']-cy)<0.012)]+[0.955])
    HEADRE=re.compile(r'^(\(?\d+\)|[①-⑳]|[ⅰ-ⅻ]+\)|[a-z]\.|[Ⅰ-Ⅹ]+\.|\d+\.|제\d+[장절편])')
    bot=lim;src='text'
    for q in ls:
        if q['y']<=cy+0.025 or q is l:continue
        if q['y']>lim:break
        if not (x0-0.02<=q['x']<=x1):continue
        wide=q['w']>=0.48 and len(q['t'])>=18
        head=bool(HEADRE.match(q['t'])) and q['x']<0.26 and len(q['t'])>=4
        if re.match(r'^참고',q['t']):bot=q['y']-0.012;break
        if (wide and not re.match(r'^(자료|출처|※)',q['t'])) or head:
            bot=q['y']-0.008;break
    out.append(dict(kind=kind,n=n,title=title,rk=rk,p=p,label=LAB[(rk,p)],cx=round(cx,4),cy=round(cy,4),top=round(cy-0.006,4),bot=round(bot,4),x0=round(x0,4),x1=round(x1,4),src=src))
out.sort(key=lambda o:(o['rk'],o['p'],o['cy']))
json.dump(out,open('/home/claude/fig/figs1.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(out),collections.Counter(o['kind'] for o in out),collections.Counter(o['src'] for o in out))
