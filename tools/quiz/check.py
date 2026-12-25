# 검사용 그림: 문항마다 [문제 자른 것 | 답 자른 것] + 교재 쪽(빈칸 빨간 상자, 답 범위 파란 막대)
import json,sys,os,zipfile,io
from PIL import Image,ImageDraw
ROOT='/home/claude'
def page_img(rk,i):
    n=int(rk[1:])
    if n>=6: return Image.open(f'{ROOT}/work/{rk}/pkg/pages/{rk}/p{i:02d}.jpg').convert('RGB')
    z=zipfile.ZipFile(f'{ROOT}/dl/{rk}/b.zip'); return Image.open(io.BytesIO(z.read(f'pages/{rk}/p{i:02d}.jpg'))).convert('RGB')
def crop(WD,pid,c):
    im=Image.open(f'{WD}/pkg/quiz/{pid}/{c["img"]}'); W,H=im.size; x,y,w,h=c['r']
    return im.crop((int(x*W),int(y*H),int((x+w)*W),int((y+h)*H)))
def stack(ims,width=900):
    ims=[i.resize((width,int(i.height*width/i.width))) for i in ims if i.width>0 and i.height>0]
    out=Image.new('RGB',(width,sum(i.height+6 for i in ims) or 10),'white');y=0
    for i in ims: out.paste(i,(0,y)); y+=i.height+6
    return out
def run(pid,outdir=f'{ROOT}/test/chk'):
    os.makedirs(outdir,exist_ok=True); WD=f'{ROOT}/work/patch_{pid}'
    X=json.load(open(f'{WD}/pkg/data/quiz/{pid}.json'))
    files=[]
    its=(X['quiz'] or {}).get('items',[]) or [dict(q=(b.get('qr'),b['q']),ask=[],ans=[]) for b in {(b.get('qr'),b['q']):b for b in X['blanks']}.values()]
    for it in its:
        q=it['q']; parts=[crop(WD,pid,c) for c in it['ask']]; sep=Image.new('RGB',(900,8),(255,120,0)); parts2=[crop(WD,pid,c) for c in it['ans']]
        key=lambda b:(b.get('qr'),b['q']) if isinstance(q,tuple) else (None if b.get('qr') else b['q'])
        qq=q if isinstance(q,tuple) else q
        bl=[b for b in X['blanks'] if key(b)==qq]; sp=[s for s in X['qspans'] if key(s)==qq]
        pages=sorted(set((b['rk'],b['p']) for b in bl)|set((s['rk'],s['p']) for s in sp))
        pims=[]
        for rk,i in pages:
            im=page_img(rk,i); W,H=im.size; d=ImageDraw.Draw(im)
            for b in bl:
                if (b['rk'],b['p'])!=(rk,i): continue
                for r in b['r']: d.rectangle([r[0]*W,r[1]*H,(r[0]+r[2])*W,(r[1]+r[3])*H],outline=(255,0,0),width=3)
            ys=[]
            for s in sp:
                if (s['rk'],s['p'])!=(rk,i): continue
                d.rectangle([0.06*W,s['y']*H,0.075*W,(s['y']+s['h'])*H],fill=(40,90,255)); ys+= [s['y'],s['y']+s['h']]
            ys+= [r[1] for b in bl if (b['rk'],b['p'])==(rk,i) for r in b['r']]+[r[1]+r[3] for b in bl if (b['rk'],b['p'])==(rk,i) for r in b['r']]
            y0=max(0,min(ys)-0.03);y1=min(1,max(ys)+0.03)
            pims.append(im.crop((0,int(y0*H),W,int(y1*H))))
        img=stack(parts+[sep]+parts2+[Image.new('RGB',(900,14),(0,160,0))]+pims)
        f=f'{outdir}/{pid}_q{q if not isinstance(q,tuple) else q[0]+"_"+str(q[1])}.jpg'; img.save(f,quality=70); files.append(f)
    print('\n'.join(files))
if __name__=='__main__': run(sys.argv[1])
