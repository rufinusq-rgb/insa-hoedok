import json,zipfile,io,sys
import numpy as np
from PIL import Image
from scipy import ndimage
import pymupdf as fitz
DOCS={}
def img(rk,p):
    k=int(rk[1:])
    if k>=6:
        d=DOCS.setdefault(k,fitz.open(f'/home/claude/in/b{k:02d}.pdf'))
        pix=d[p].get_pixmap(dpi=110,annots=False);return Image.frombytes('RGB',(pix.w,pix.h),pix.samples)
    return img0(rk,p)
def img0(rk,p):
    k=int(rk[1:])
    try:
        if k==1: return Image.open(f'/home/claude/dl/r01/pages/r01/p{p:02d}.jpg').convert('RGB')
        if k<=5:
            z=zipfile.ZipFile(f'/home/claude/dl/{rk}/b.zip');return Image.open(io.BytesIO(z.read(f'pages/{rk}/p{p:02d}.jpg'))).convert('RGB')
        return Image.open(f'/home/claude/work/{rk}/pkg/pages/{rk}/p{p:02d}.jpg').convert('RGB')
    except Exception: return None
res=[]
for k in range(1,12):
    rk=f'r{k:02d}';X=json.load(open(f'/home/claude/dl/{rk}/data/{rk}.json' if k<=5 else f'/home/claude/work/{rk}/pkg/data/{rk}.json'))
    by={}
    for s in X['search']: by.setdefault(s[0],[]).append(s)
    for p in range(len(X['pages'])):
        im=img(rk,p)
        if im is None: continue
        im=im.resize((640,int(640*im.height/im.width)));a=np.array(im).astype(int);H,W,_=a.shape
        r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
        ink=((a.max(axis=2)<110)&(np.abs(r-b)<40))|((b-r>70)&(b>110)&(r<120))   # 검정·파랑 인쇄 글자
        cov=np.zeros((H,W),bool)
        for s in by.get(p,[]):
            x0=int((s[1]-0.004)*W);y0=int((s[2]-0.004)*H);x1=int((s[1]+s[3]+0.004)*W);y1=int((s[2]+s[4]+0.004)*H)
            cov[max(0,y0):y1,max(0,x0):x1]=True
        un=ink&~cov
        # 글자 줄 모양 덩어리: 가로로 이어 붙여 줄 단위
        d=ndimage.binary_dilation(un,structure=np.ones((3,15)))
        lab,n=ndimage.label(d)
        regs=[]
        for i,sl in enumerate(ndimage.find_objects(lab)):
            hh=sl[0].stop-sl[0].start;ww=sl[1].stop-sl[1].start
            cnt=un[sl].sum()
            blue=((a[sl][:,:,2]-a[sl][:,:,0])>70).mean()
            if 5<=hh<=24 and ww>=30 and cnt>=40 and blue<0.35:   # 글자 줄 크기
                regs.append([sl[1].start/W,sl[0].start/H,ww/W,hh/H,int(cnt)])
        if regs: res.append([rk,p,regs])
    print(rk,file=sys.stderr)
json.dump(res,open('cover2.json','w'))
print(len(res),sum(len(r[2]) for r in res))
