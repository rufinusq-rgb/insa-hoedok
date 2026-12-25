import json,zipfile,io,random
from PIL import Image,ImageDraw,ImageFont
def img(rk,p):
    k=int(rk[1:])
    if k==1: return Image.open(f'/home/claude/dl/r01/pages/r01/p{p:02d}.jpg').convert('RGB')
    if k<=5:
        z=zipfile.ZipFile(f'/home/claude/dl/{rk}/b.zip');return Image.open(io.BytesIO(z.read(f'pages/{rk}/p{p:02d}.jpg'))).convert('RGB')
    return Image.open(f'/home/claude/work/{rk}/pkg/pages/{rk}/p{p:02d}.jpg').convert('RGB')
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',17,index=1)
HF={(f['rk'],f['id']):f['t'] for f in json.load(open('/home/claude/work/gz/headfix.json'))}
allh=[]
for k in range(1,12):
    rk=f'r{k:02d}';X=json.load(open(f'/home/claude/dl/{rk}/data/{rk}.json' if k<=5 else f'/home/claude/work/{rk}/pkg/data/{rk}.json'))
    for h in X['heads']:
        if h['lv']>=2 and 'x' in h and not (k==1 and h['p']>16): allh.append((rk,h))
random.seed(7);S=random.sample(allh,160)
rows=[]
for rk,h in S:
    im=img(rk,h['p']);W,H=im.size
    rects=[[h['x'],h['y'],h['w'],h['h']]]+(h.get('r2') or [])
    for r in rects[:1]:
        cr=im.crop((int((r[0]-.01)*W),int((r[1]-.004)*H),int(min(1,r[0]+r[2]+.01)*W),int((r[1]+r[3]+.004)*H)))
        cr=cr.resize((min(700,int(cr.width*0.75)),int(cr.height*min(700,int(cr.width*0.75))/cr.width)))
    rows.append((HF.get((rk,h['id']),h['t']),cr))
for s in range(0,len(rows),40):
    g=rows[s:s+40];S2=Image.new('RGB',(720,sum(r.height+26 for _,r in g)),'white');d=ImageDraw.Draw(S2);y=0
    for t,r in g: S2.paste(r,(0,y));d.text((4,y+r.height),t[:62],fill=(200,0,0),font=F);y+=r.height+26
    S2.save(f'samp_{s//40}.jpg',quality=78)
print(len(rows))
