import json,pickle,os,sys,html,re
import numpy as np
from PIL import Image
L=pickle.load(open('/home/claude/dmtool/L.pkl','rb'))
F={o['kind']+str(o['n']):o for o in json.load(open('/home/claude/fig/figs4.json'))}
CF=json.load(open('/home/claude/fig/cropfix.json'))
for k,v in CF.items():
    if k in F:F[k].update(v)
W={}
def words(rk):
    f=f'/home/claude/dm/data/{rk}_words.json'
    if rk not in W:W[rk]=json.load(open(f)) if os.path.exists(f) else {}
    return W[rk]
def lwords(l):
    ws=[q for q in words(l['rk']).get(str(l['p']),[]) if l['x']-.003<=q[0]+q[2]/2<=l['x']+l['w']+.003 and l['y']-.003<=q[1]+q[3]/2<=l['y']+l['h']+.003]
    ws.sort(key=lambda q:q[0])
    if not ws or sum(len(q[5])-1 for q in ws)!=len(l['t']):
        return [(l['x'],l['y'],l['w'],l['h'],l['t'])]
    out=[];i=0
    for q in ws:n=len(q[5])-1;out.append((q[0],q[1],q[2],q[3],l['t'][i:i+n]));i+=n
    return out
def runs(b):
    # longest run of True
    best=0;cur=0
    for v in b:
        cur=cur+1 if v else 0;best=max(best,cur)
    return best
def grid(k):
    o=F[k];im=Image.open(f"/home/claude/dmimg/pages/{o['rk']}/p{o['p']:02d}.jpg").convert('RGB');PW,PH=im.size
    top=o['cy']+0.012
    x0,y0,x1,y1=int(o['x0']*PW),int(top*PH),int(o['x1']*PW),int(o['bot']*PH)
    a=np.asarray(im.crop((x0,y0,x1,y1))).astype(int);H,Wd=a.shape[:2]
    mn=a.min(2);red=(a[:,:,0]>150)&(a[:,:,1]<130)&(a[:,:,2]<130);line=(mn<200)&~red
    # horizontal rules
    hy=[y for y in range(H) if runs(line[y])>0.35*Wd]
    def cl(v,g=3):
        out=[]
        for t in v:
            if out and t-out[-1][-1]<=g:out[-1].append(t)
            else:out.append([t])
        return [int(np.mean(c)) for c in out]
    hy=cl(hy)
    if len(hy)<2:return None
    ty0,ty1=hy[0],hy[-1]
    # table x extent from horizontal rules
    xs_on=[];
    for y in hy:
        r=np.where(line[y])[0];xs_on+= [r.min(),r.max()]
    tx0,tx1=min(xs_on),max(xs_on)
    th=ty1-ty0
    vx=[]
    for x in range(tx0,tx1+1):
        col=line[:,max(0,x-1):x+2].any(1);n=0;nr=0
        for i in range(len(hy)-1):
            ya,yb=hy[i]+3,hy[i+1]-2
            if yb-ya>6:
                nr+=1
                if col[ya:yb].mean()>0.92:n+=1
        if n>=(1 if nr<=2 else 2):vx.append(x)
    vx=cl(vx,4)
    xs=sorted(set([tx0,tx1]+[x for x in vx if x-tx0>8 and tx1-x>8]))
    xs=cl(xs,8)
    ys=hy
    R,C=len(ys)-1,len(xs)-1
    # line presence
    def vline(x,ya,yb):
        seg=line[ya+2:yb-1,max(0,x-2):x+3].any(1);return seg.mean()>0.85 if len(seg) else False
    def hline(y,xa,xb):
        seg=line[max(0,y-1):y+2,xa+2:xb-1].any(0);return seg.mean()>0.85 if len(seg) else False
    par=list(range(R*C))
    def f(i):
        while par[i]!=i:par[i]=par[par[i]];i=par[i]
        return i
    for r in range(R):
        for c in range(C-1):
            if not vline(xs[c+1],ys[r],ys[r+1]):par[f(r*C+c)]=f(r*C+c+1)
    for r in range(R-1):
        for c in range(C):
            if not hline(ys[r+1],xs[c],xs[c+1]):par[f(r*C+c)]=f((r+1)*C+c)
    grp={}
    for i in range(R*C):grp.setdefault(f(i),[]).append(i)
    cells=[]
    for g in grp.values():
        rs=[i//C for i in g];cs=[i%C for i in g]
        cells.append({'r0':min(rs),'r1':max(rs),'c0':min(cs),'c1':max(cs),'n':len(g)})
    # fill colour
    for ce in cells:
        ya,yb=ys[ce['r0']]+3,ys[ce['r1']+1]-3;xa,xb=xs[ce['c0']]+3,xs[ce['c1']+1]-3
        sub=a[ya:yb,xa:xb].reshape(-1,3) if yb>ya and xb>xa else np.zeros((1,3))
        light=sub[(sub.min(1)>200)]
        m=np.median(light,0) if len(light) else np.array([255,255,255])
        ce['sat']=float(m[2]-m[0]) if m.min()<252 else 0.0
        ce['txt']=[]
    import statistics
    base=statistics.median([ce['sat'] for ce in cells])
    for ce in cells:ce['fill']=ce['sat']>=base+6
    # words
    ls=[l for l in L if l['rk']==o['rk'] and l['p']==o['p'] and top<l['y']<o['bot'] and o['x0']-0.01<=l['x']<=o['x1']]
    def bullet(l):
        ws=lwords(l);wx,wy,ww,wh,_=ws[0]
        px=int(wx*PW)-x0;py0=int(wy*PH)-y0;py1=int((wy+wh)*PH)-y0
        if px<6:return False
        reg=a[max(0,py0):py1+1,max(0,px-int(0.012*PW)):px-2]
        if reg.size==0:return False
        rr=reg[:,:,0]-np.maximum(reg[:,:,1],reg[:,:,2])
        dark=(reg.min(2)<170)&(rr<40)
        colc=dark.sum(0);dark[:,colc>0.6*dark.shape[0]]=False
        if dark.sum()<2:return False
        ys_,xs_=np.where(dark)
        return (ys_.max()-ys_.min())<=0.55*dark.shape[0] and (xs_.max()-xs_.min())<=0.6*dark.shape[1]
    for l in ls:
        bl=bullet(l);first=True
        for (wx,wy,ww,wh,t) in lwords(l):
            if first:
                if re.match(r'^[•・ㆍ\.∙●·]',t):bl=True
                t=re.sub(r'^[•・ㆍ\.∙●·]\s*','',t)
                if not t:continue
                if bl:t='· '+t
                first=False
            cx=(wx+ww/2)*PW-x0;cy=(wy+wh/2)*PH-y0;xe=(wx+ww)*PW-x0
            if not(ty0<=cy<=ty1 and tx0-5<=cx<=tx1+5):continue
            ci=None
            for j,ce in enumerate(cells):
                if xs[ce['c0']]-3<=cx<=xs[ce['c1']+1]+3 and ys[ce['r0']]<=cy<=ys[ce['r1']+1]:ci=j;break
            if ci is not None:cells[ci]['txt'].append((cy,cx,t,xe))
    return {'k':k,'xs':xs,'ys':ys,'R':R,'C':C,'cells':cells,'outside':[l['t'] for l in ls]}
def norm(t):
    t=t.strip()
    t=re.sub(r'^·\s*[•・ㆍ∙●·\.]+\s*','· ',t)
    t=re.sub(r'^(·\s*)+','· ',t)
    return t
def prune(g):
    R,C=g['R'],g['C'];cells=g['cells']
    for c in reversed(range(C)):
        inside=[ce for ce in cells if ce['c0']<=c<=ce['c1']]
        if all((not ce['txt']) and ce['c0']==ce['c1']==c for ce in inside):
            cells=[ce for ce in cells if ce not in inside]
            for ce in cells:
                if ce['c0']>c:ce['c0']-=1
                if ce['c1']>=c and ce['c0']<=c-0 and ce['c1']>c-1 and ce['c0']<c:ce['c1']-=1
                elif ce['c1']>c:ce['c1']-=1
            C-=1
    for r in reversed(range(R)):
        inside=[ce for ce in cells if ce['r0']<=r<=ce['r1']]
        if all((not ce['txt']) and ce['r0']==ce['r1']==r for ce in inside):
            cells=[ce for ce in cells if ce not in inside]
            for ce in cells:
                if ce['r0']>r:ce['r0']-=1
                if ce['r1']>r:ce['r1']-=1
            R-=1
    g['R'],g['C'],g['cells']=R,C,cells
def tohtml(g):
    prune(g)
    R,C=g['R'],g['C'];cells=g['cells']
    start={(c['r0'],c['c0']):c for c in cells};cov=set()
    for c in cells:
        for r in range(c['r0'],c['r1']+1):
            for cc in range(c['c0'],c['c1']+1):cov.add((r,cc))
    rows=[]
    for r in range(R):
        tds=[]
        for c in range(C):
            if (r,c) in start:
                ce=start[(r,c)]
                t=sorted(ce['txt']);lines=[]
                for cy,cx,s,xe in t:
                    xl=2*cx-xe
                    if lines and abs(cy-lines[-1][0])<6:lines[-1][1].append((cx,s));lines[-1][2]=max(lines[-1][2],xe);lines[-1][3]=min(lines[-1][3],xl)
                    else:lines.append([cy,[(cx,s)],xe,xl])
                right=g['xs'][ce['c1']+1];width=right-g['xs'][ce['c0']]
                out=[]
                for _,ws,xe,xl in lines:
                    ln=norm(' '.join(s for _,s in sorted(ws)))
                    if out and out[-1][1]>=right-max(14,0.07*width) and (out[-1][1]-out[-1][2])>=0.72*width and xl>out[-1][2]+5 and xl-g['xs'][ce['c0']]<0.25*width and abs(out[-1][2]-g['xs'][ce['c0']])<0.12*width and not re.match(r'^(·|-|[①-⑳]|[ⅰ-ⅹ]|\d+[.)]|\(\d|[가-힣A-Za-z]{1,6}\s?:|※|→|[A-Za-z]\.)',ln):
                        p=out[-1][0]
                        sep='' if re.search(r'[가-힣]$',p) and re.match(r'^[가-힣]',ln) else ' '
                        out[-1]=[p+sep+ln,xe,out[-1][2]]
                    else:out.append([ln,xe,xl])
                txt='<br>'.join(html.escape(x) for x,*_ in out)
                Ls=txt.split('<br>');nb=sum(x.startswith('· ') for x in Ls);nd=sum(x.startswith('- ') for x in Ls)
                if nb>nd and nd:txt='<br>'.join(('· '+x[2:]) if x.startswith('- ') else x for x in Ls)
                Ls=txt.split('<br>')
                if nb>=2:txt='<br>'.join(re.sub(r'^(?:&quot;|["“\'|]|-)\s*(?:·\s*)?','· ',x) if re.match(r'^(?:&quot;|["“\'|]|-(?!\s*\d))',x) else x for x in Ls)
                tag='th' if ce['fill'] else 'td'
                if tag=='th':txt=re.sub(r'(^|<br>)· ',r'\1',txt)
                sp=(f" rowspan={ce['r1']-ce['r0']+1}" if ce['r1']>ce['r0'] else '')+(f" colspan={ce['c1']-ce['c0']+1}" if ce['c1']>ce['c0'] else '')
                tds.append(f'<{tag}{sp}>{txt}</{tag}>')
        rows.append('<tr>'+''.join(tds)+'</tr>')
    return '<table>'+''.join(rows)+'</table>'
if __name__=='__main__':
    out={}
    keys=sys.argv[1].split(',')
    for k in keys:
        try:g=grid(k)
        except Exception as e:print(k,'ERR',e);continue
        if not g:print(k,'no grid');continue
        out[k]=tohtml(g);print(k,g['R'],'x',g['C'],len(g['cells']))
    json.dump(out,open('/tmp/tb_try.json','w'),ensure_ascii=False)
