import json,zipfile,io
import numpy as np
from PIL import Image
C=json.load(open('cand.json'))
def img(rk,p):
    k=int(rk[1:])
    try:
        if k==1: return Image.open(f'/home/claude/dl/r01/pages/r01/p{p:02d}.jpg').convert('RGB')
        if k<=5:
            z=zipfile.ZipFile(f'/home/claude/dl/{rk}/b.zip');return Image.open(io.BytesIO(z.read(f'pages/{rk}/p{p:02d}.jpg'))).convert('RGB')
        return Image.open(f'/home/claude/work/{rk}/pkg/pages/{rk}/p{p:02d}.jpg').convert('RGB')
    except Exception: return None
cache={}
for c in C:
    rk,p,x,y,w,h,t,bg=c
    if (rk,p) not in cache: cache[(rk,p)]=img(rk,p)
    im=cache[(rk,p)]
    if im is None: c.append(None);c.append(None);continue
    W,H=im.size
    a=np.array(im.crop((int(x*W),int(y*H),int((x+min(w,0.12))*W),int((y+h)*H)))).astype(int)
    ink=(a.max(axis=2)<150)|((a[:,:,2]-a[:,:,0])>70)
    blue=((a[:,:,2]-a[:,:,0])>70)&(a[:,:,2]>120)
    c.append(round(float(blue.sum())/max(1,ink.sum()),2))
    c.append(round(float(ink.mean()),3))  # 굵기 대용
json.dump(C,open('cand2.json','w'),ensure_ascii=False)
import collections
nb=[c for c in C if not(c[7] is not None and c[7]<=242)]
print(len(nb),collections.Counter(round(c[8],1) if c[8] is not None else None for c in nb))
