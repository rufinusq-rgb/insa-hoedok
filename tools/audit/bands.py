import pymupdf as fitz,json,numpy as np,sys
from scipy import ndimage
res={}
for k in range(6,12):
    rk=f'r{k:02d}';d=fitz.open(f'/home/claude/in/b{k:02d}.pdf');X=json.load(open(f'/home/claude/work/{rk}/pkg/data/{rk}.json'))
    out=[]
    for i,p in enumerate(d):
        pix=p.get_pixmap(dpi=60,annots=False);a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.h,pix.w,pix.n)[:,:,:3].astype(int)
        r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
        m=(g-r>25)&(g-b>12)&(g>90)
        lab,n=ndimage.label(m,structure=np.ones((3,3)))
        for sl in ndimage.find_objects(lab):
            y0,y1=sl[0].start,sl[0].stop;x0,x1=sl[1].start,sl[1].stop
            if (x1-x0)<8: continue
            out.append([i,round(x0/pix.w,4),round(y0/pix.h,4),round((x1-x0)/pix.w,4),round((y1-y0)/pix.h,4)])
    res[rk]=out;print(rk,len(out),file=sys.stderr)
json.dump(res,open('bands.json','w'))
