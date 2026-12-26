import json,sys,os
from PIL import Image,ImageDraw,ImageFont
F={o['kind']+str(o['n']):o for o in json.load(open('/home/claude/fig/figs4.json'))}
keys=sys.argv[2].split(',');out=sys.argv[1];CW=640
fn=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18)
ims=[]
for k in keys:
    o=F[k];pth=f"/home/claude/dmimg/pages/{o['rk']}/p{o['p']:02d}.jpg"
    if not os.path.exists(pth):
        t=Image.new('RGB',(CW,60),'white');ImageDraw.Draw(t).text((4,2),k+' (쪽 그림 없음) '+o['t'],fill=(200,0,0),font=fn);ims.append(t);continue
    im=Image.open(pth).convert('RGB');W,H=im.size
    c=im.crop((int(o['x0']*W),int(o['top']*H),int(o['x1']*W),int(o['bot']*H)))
    s=CW/c.size[0];c=c.resize((CW,int(c.size[1]*s)))
    t=Image.new('RGB',(CW,c.size[1]+24),'white');ImageDraw.Draw(t).text((4,0),k,fill=(200,0,0),font=fn);t.paste(c,(0,24));ims.append(t)
cols=[[],[]];hs=[0,0]
for i in ims:j=0 if hs[0]<=hs[1] else 1;cols[j].append(i);hs[j]+=i.size[1]+6
S=Image.new('RGB',(CW*2+6,max(hs)),'gray')
for j in range(2):
    y=0
    for i in cols[j]:S.paste(i,(j*(CW+6),y));y+=i.size[1]+6
S.save(out,quality=80);print(out,S.size)
