import fitz,re
def fl(p,s):
    r=p.search_for(s)
    if r: return r[0]
    k=re.sub(r'\s+','',s)
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=re.sub(r'\s+','',''.join(x['text'] for x in l['spans']))
            if k in t: return fitz.Rect(l['bbox'])
    raise Exception('not found: '+s)
def box(pdf,pi,a,b,x0=None,x1=None,pad=4,img=None):
    """pdf 쪽 pi에서 글자 a가 있는 줄 위부터 글자 b가 있는 줄 아래까지(b가 None이면 쪽 끝 내용까지)"""
    d=fitz.open(pdf); p=d[pi]; W,H=p.rect.width,p.rect.height
    ra=fl(p,a) if a else None
    rb=fl(p,b) if b else None
    y0=(ra.y0 if ra else 30)-pad; y1=(rb.y1 if rb else H-30)+pad
    X0=x0 if x0 is not None else 0.03*W; X1=x1 if x1 is not None else 0.97*W
    return dict(img=img or f'?{pi+1}.jpg',r=[round(X0/W,4),round(y0/H,4),round((X1-X0)/W,4),round((y1-y0)/H,4)])
def until(pdf,pi,a,b,pad=4,pre='h',x0=None,x1=None):
    """a 줄 위부터 b 줄 바로 위까지"""
    d=fitz.open(pdf); p=d[pi]; W,H=p.rect.width,p.rect.height
    ra=fl(p,a) if a else None; rb=fl(p,b) if b else None
    y0=(ra.y0 if ra else 30)-pad; y1=(rb.y0-2) if rb else H-40
    X0=x0 if x0 is not None else 0.03*W; X1=x1 if x1 is not None else 0.97*W
    return dict(img=f'{pre}{pi+1}.jpg',r=[round(X0/W,4),round(y0/H,4),round((X1-X0)/W,4),round((y1-y0)/H,4)])
