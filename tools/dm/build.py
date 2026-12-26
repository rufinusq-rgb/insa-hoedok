import pickle,json
from final import F
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
PG={}
for k in range(1,12):
    rk=f'r{k:02d}';d=json.load(open(f'/home/claude/dm/data/{rk}.json'))
    for pg in d['pages']:PG[(rk,str(pg.get('label')))]=pg['i']
def chars(l):
    if l['cb']:return [(a,b,y,h) for a,b,y,h in l['cb']]
    n=len(l['t']);w=l['w']/n
    return [(l['x']+i*w,l['x']+(i+1)*w,l['y'],l['h']) for i in range(n)]
def rect(cs):
    x0=min(c[0] for c in cs);x1=max(c[1] for c in cs);y0=min(c[2] for c in cs);y1=max(c[2]+c[3] for c in cs)
    return [round(x0-.002,4),round(y0-.0012,4),round(x1-x0+.004,4),round(y1-y0+.0024,4)]
out=[];bad=[]
for n,(dm,cue,items) in enumerate(F,1):
    T=[];A=[];letters=''
    for rk,lab,y,kw,ci,c in items:
        p=PG[(rk,lab)]
        cand=[l for l in L if l['rk']==rk and l['p']==p and kw in l['t'] and abs(l['y']-y)<.02]
        if not cand:bad.append((dm,rk,lab,kw));continue
        l=min(cand,key=lambda l:abs(l['y']-y))
        j=l['t'].index(kw);cs=chars(l)
        ch=l['t'][j+ci]
        t={'rk':rk,'p':p,'r':rect([cs[j+ci]])}
        if c:t['c']=c
        T.append(t);letters+=(c or ch)
        a={'rk':rk,'p':p,'r':rect(cs[j:j+len(kw)])}
        if a not in A:A.append(a)
        if not l['cb']:bad.append(('uniform',dm,kw))
    if letters!=dm:bad.append(('letters',dm,letters))
    out.append({'id':'bhs-%02d'%n,'rk':T[0]['rk'],'p':T[0]['p'],'t':T,'ans':A,'cueText':cue,'src':'BHS'})
json.dump(out,open('/home/claude/dmtool/dm_out.json','w'),ensure_ascii=False)
print(len(out));print(*bad,sep='\n')
