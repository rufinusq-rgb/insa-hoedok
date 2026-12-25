import json,re,zipfile,io,os,sys
import numpy as np
from PIL import Image
CIRC='①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳ⓐ'
PAT=re.compile(r'^\s*(?:[ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ]|(?:IⅣ|VⅥ|VII|VIII|III|II|IV|VI|IX|I|V|X)\s*[\.,]|\d{1,2}\s*[\.,](?!\d)|\(\d{1,2}\)|\d{1,2}\)|['+CIRC+'])')
def src(rk):
    k=int(rk[1:])
    if k<=5: return f'/home/claude/dl/{rk}/data/{rk}.json'
    return f'/home/claude/work/{rk}/pkg/data/{rk}.json'
def img(rk,p):
    k=int(rk[1:])
    try:
        if k==1: return Image.open(f'/home/claude/dl/r01/pages/r01/p{p:02d}.jpg').convert('L')
        if k<=5:
            z=zipfile.ZipFile(f'/home/claude/dl/{rk}/b.zip');return Image.open(io.BytesIO(z.read(f'pages/{rk}/p{p:02d}.jpg'))).convert('L')
        return Image.open(f'/home/claude/work/{rk}/pkg/pages/{rk}/p{p:02d}.jpg').convert('L')
    except Exception: return None
out=[]
for k in range(1,12):
    rk=f'r{k:02d}';X=json.load(open(src(rk)))
    HF=[f for f in json.load(open('/home/claude/work/gz/headfix.json')) if f['rk']==rk]
    hs=X['heads']
    cache={}
    for s in X['search']:
        p,x,y,w,h,t=s[0],s[1],s[2],s[3],s[4],str(s[5])
        if not PAT.match(t): continue
        if x>0.45: continue
        # already a head?
        if any(hh['p']==p and abs((hh['y']+hh['h']/2)-(y+h/2))<0.012 for hh in hs): continue
        if any(hh['p']==p and any(abs((r[1]+r[3]/2)-(y+h/2))<0.012 for r in (hh.get('r2') or [])) for hh in hs): continue
        if p not in cache: cache[p]=img(rk,p)
        im=cache[p];bg=None
        if im is not None:
            W,H=im.size;xx=int((x-0.012)*W);yy0=int(y*H);yy1=int((y+h)*H)
            reg=np.array(im.crop((max(0,xx-8),yy0,max(1,xx),max(yy0+1,yy1))))
            bg=int(np.median(reg)) if reg.size else None
        out.append([rk,p,x,y,w,h,t[:40],bg])
print(len(out))
json.dump(out,open('cand.json','w'),ensure_ascii=False)
import collections
print(collections.Counter((o[0]) for o in out))
print(collections.Counter((o[7] is not None and o[7]<=242) for o in out))
