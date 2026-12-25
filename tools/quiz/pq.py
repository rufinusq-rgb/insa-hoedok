# 쪽지시험 추가 파일 만들기(앱 교재 데이터 기반). 문제지 → quiz/<id>/m*.jpg(문제), 해설 → h*.jpg(답)
import json,os,re,sys,zipfile,shutil
import fitz, numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(__file__))
from wbook import WBook, r4
ROOT='/home/claude'
def book(rk):
    n=int(rk[1:])
    if n<=5: return WBook(rk,f'{ROOT}/dl/{rk}/data/{rk}.json',f'{ROOT}/dl/{rk}/data/{rk}_words.json')
    return WBook(rk,f'{ROOT}/work/{rk}/pkg/data/{rk}.json',f'{ROOT}/work/{rk}/pkg/data/{rk}_words.json')
_B={}
def B(rk):
    if rk not in _B: _B[rk]=book(rk)
    return _B[rk]
SC=1500/595
def render(pdf,outdir,pre):
    d=fitz.open(pdf); ims=[]
    for i,p in enumerate(d):
        pm=p.get_pixmap(matrix=fitz.Matrix(SC,SC),alpha=False)
        im=Image.frombytes('RGB',(pm.width,pm.height),pm.samples); ims.append(im)
        if outdir: im.save(f'{outdir}/{pre}{i+1}.jpg',quality=82)
    return d,ims
def items_y(d):
    """문항 시작 줄: 왼쪽 여백(x≈40)에서 'N.'으로 시작"""
    out={}
    for i,p in enumerate(d):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans'])
                m=re.match(r'^\s*(\d+)\.\s',t)
                if m and l['bbox'][0]<46:
                    n=int(m.group(1))
                    if n not in out: out[n]=(i,l['bbox'][1])
    return out
def content_rows(im,y0,y1):
    a=np.asarray(im.convert('L'))[int(y0):int(y1)]
    W=a.shape[1]; a=a[:,int(W*0.09):int(W*0.93)]   # 상자 테두리 세로줄은 빼고 본다
    cnt=(a<235).sum(1); rows=np.where((cnt>2)&(cnt<a.shape[1]*0.6))[0]   # 가로 테두리줄은 내용으로 치지 않는다
    return (int(y0)+rows[0],int(y0)+rows[-1]) if len(rows) else None
def crops(d,ims,pre,n,nxt):
    """문항 n의 영역(다음 문항 앞까지, 쪽을 넘으면 둘로). 위아래 빈칸은 잘라낸다"""
    Y=items_y(d); pi,y=Y[n]; H=d[pi].rect.height
    out=[]; top=y-3
    end=Y.get(nxt)
    pages=list(range(pi,end[0]+1)) if end else [pi]
    if not end: pages=list(range(pi,len(d)))   # 마지막 문항: 문서 끝까지
    for k,pg in enumerate(pages):
        h=d[pg].rect.height
        a=(top if k==0 else 31)       # 머리말(쪽 위 25pt) 아래부터
        b=(end[1]-4 if (end and end[0]==pg) else h-30)   # 쪽 번호(816pt) 위까지
        cr=content_rows(ims[pg],a*SC,b*SC)
        if not cr: continue
        y0=cr[0]/SC-4; y1=cr[1]/SC+5
        out.append(dict(img=f'{pre}{pg+1}.jpg',r=[0.05,r4(y0/h),0.91,r4((y1-y0)/h)]))
    return out
def compose(WD,pid,crops,name):
    """여러 조각(또는 595×841이 아닌 쪽의 조각)을 한 그림으로: 앱 qImg는 문제 조각을 1개만, 595×841 비율로 보여 준다"""
    parts=[]
    for c in crops:
        im=Image.open(f'{WD}/pkg/quiz/{pid}/{c["img"]}'); W,H=im.size; x,y,w,h=c['r']
        parts.append(im.crop((int(x*W),int(y*H),int((x+w)*W),int((y+h)*H))))
    TW=1500; TH=int(TW*841/595)
    parts=[p.resize((TW,int(p.height*TW/p.width))) for p in parts]
    ch=sum(p.height for p in parts)+12*(len(parts)-1)
    canvas=Image.new('RGB',(TW,max(TH,ch)),'white'); yy=0
    for p in parts: canvas.paste(p,(0,yy)); yy+=p.height+12
    canvas.save(f'{WD}/pkg/quiz/{pid}/{name}',quality=82)
    return [dict(img=name,r=[0,0,1,r4(ch/canvas.height)])]
def build(C):
    pid=C['id']; WD=f'{ROOT}/work/patch_{pid}'; shutil.rmtree(WD,ignore_errors=True); os.makedirs(f'{WD}/pkg/data/quiz'); os.makedirs(f'{WD}/pkg/quiz/{pid}')
    NQ=C.get('noquiz')
    if not NQ: qd,qi=render(C['qpdf'],f'{WD}/pkg/quiz/{pid}','m'); hd,hi=render(C['hpdf'],f'{WD}/pkg/quiz/{pid}','h')
    else: shutil.rmtree(f'{WD}/pkg/quiz')
    nums=[it['q'] for it in C['items']]
    items=[];bl=[];sp=[];nb=0
    for k,it in enumerate(C['items']):
        q=it['q']
        if not NQ and it.get('ask'):
            items.append(dict(q=q,type=it['type'],ask=compose(WD,pid,it['ask'],f'a{q}.jpg'),ans=it['ans']))
        elif not NQ:
            nx=q+1 if (q+1) in items_y(qd) else None
            ask=crops(qd,qi,'m',q,nx)
            if len(ask)>1: ask=compose(WD,pid,ask,f'a{q}.jpg')
            ans=crops(hd,hi,'h',q,q+1 if (q+1) in items_y(hd) else None)
            items.append(dict(q=q,type=it['type'],ask=ask,ans=ans))
        for spec in it.get('blanks',[]):
            rk,lab,ph=spec[:3]; o=spec[3] if len(spec)>3 else {}
            b_=B(rk); i=b_.idx(lab); rs=b_.find(i,ph,o.get('after'),o.get('nth',0)); nb+=1
            x=dict(id=f'{pid}-{nb:03d}',rk=rk,q=q,p=i,r=rs,k=rs,chk=False,note='')
            if o.get('qr'): x['qr']=o['qr']; x['q']=o.get('qq',q)
            if C.get('mock'): x['mock']=C['mock']
            bl.append(x)
        for spec in it.get('spans',[]):
            rk,lab,a,z=spec[:4]; o=spec[4] if len(spec)>4 else {}
            b_=B(rk); i=b_.idx(lab); y0=b_.lineTop(i,a,o.get('after')); y1=b_.lineBottom(i,z,o.get('after') or None)
            assert y1>y0,(rk,lab,a,z)
            s=dict(rk=rk,q=q,p=i,y=r4(y0-0.004),h=r4(y1-y0+0.008))
            if o.get('qr'): s['qr']=o['qr']; s['q']=o.get('qq',q)
            if C.get('mock'): s['mock']=C['mock']
            sp.append(s)
    X=dict(v=1,id=pid,mock=C.get('mockinfo'),qbase=C['qbase'],quiz=dict(title=C['title'],part=C['part'],range=C['range'],items=items) if items else None,blanks=bl,qspans=sp)
    if C.get('noquiz'): X['quiz']=None
    json.dump(X,open(f'{WD}/pkg/data/quiz/{pid}.json','w'),ensure_ascii=False,separators=(',',':'))
    out=f'{WD}/쪽지_{pid}.zip'
    with zipfile.ZipFile(out,'w',zipfile.ZIP_STORED) as z:
        for root,_,fs in os.walk(f'{WD}/pkg'):
            for f in fs:
                full=os.path.join(root,f); z.write(full,os.path.relpath(full,f'{WD}/pkg'))
    print(pid,'items',len(items),'blanks',len(bl),'spans',len(sp),os.path.getsize(out))
    return X,WD
