import json,numpy as np,os,re,pickle
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
BY={}
for l in L:BY.setdefault((l['rk'],l['p']),[]).append(l)
HEADRE=re.compile(r'^(\(?\d+\)|[①-⑳]|[ⅰ-ⅻ]+\)|[a-z]\.|[Ⅰ-Ⅹ]+\.|\d+\.|제\d+[장절편]|참고|예시|그림\s*\d|표\s*\d)')
from PIL import Image
F=json.load(open('figs1.json'))
def rules(a,x0,x1,y0,y1):
    H,W=a.shape[:2];sub=a[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]
    g=sub.mean(2)<205
    out=[]
    for i,row in enumerate(g):
        # longest run
        r=row.astype(np.int8);d=np.diff(np.concatenate([[0],r,[0]]))
        s=np.where(d==1)[0];e=np.where(d==-1)[0]
        if len(s) and (e-s).max()>=0.35*len(row):out.append((y0*H+i)/H)
    return out
ch=[]
for o in F:
    if o['kind']!='표':continue
    f=f"/home/claude/dmimg/pages/{o['rk']}/p{o['p']:02d}.jpg"
    if not os.path.exists(f):continue
    a=np.asarray(Image.open(f).convert('RGB')).astype(int)
    Hh,Ww=a.shape[:2]
    def isblue(q):
        sub=a[int(q['y']*Hh):int((q['y']+q['h'])*Hh)+1,int(q['x']*Ww):int((q['x']+q['w'])*Ww)+1]
        if sub.size==0:return False
        r,g,b=sub[...,0],sub[...,1],sub[...,2];ink=(sub.mean(2)<170);bl=ink&((b-r)>40)
        return ink.sum()>20 and bl.sum()/max(1,ink.sum())>0.5
    stops=[q['y'] for q in BY[(o['rk'],o['p'])] if q['y']>o['cy']+0.02 and (re.match(r'^(그림|표|참고)\s*',q['t']) or (q['x']<0.3 and len(q['t'])>=3 and isblue(q)))]
    MAN={44:'Myers',57:'심리적계약의증진',77:'장점및단점',102:'제13장'}
    if o['n'] in MAN: stops+= [q['y'] for q in BY[(o['rk'],o['p'])] if MAN[o['n']] in q['t'] and q['y']>o['cy']]
    lim=min(stops+[0.955])-0.006
    R=rules(a,o['x0'],o['x1'],o['cy']+0.012,lim)
    last=None;prev=o['cy']
    for y in R:
        if y-prev>0.13:break
        last=y;prev=y
    if last and last+0.004>o['bot']+0.01:
        ch.append((o['n'],o['bot'],round(last+0.005,4)));o['bot']=round(min(lim,last+0.005),4);o['fix']='rule'
json.dump(F,open('figs2.json','w'),ensure_ascii=False,indent=0)
print(len(ch),ch)
json.dump([o for o in F if o.get('fix')=='rule'],open('tch.json','w'),ensure_ascii=False)
