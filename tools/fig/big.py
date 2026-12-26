import json,sys,os
from PIL import Image,ImageDraw,ImageFont
F={o['kind']+str(o['n']):o for o in json.load(open('/home/claude/fig/figs4.json'))}
keys=sys.argv[2].split(',');out=sys.argv[1]
fn=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',20)
ims=[]
for k in keys:
    o=F[k];im=Image.open(f"/home/claude/dmimg/pages/{o['rk']}/p{o['p']:02d}.jpg").convert('RGB');W,H=im.size
    c=im.crop((int(o['x0']*W),int(o['top']*H),int(o['x1']*W),int(o['bot']*H)))
    s=min(1.0,900/c.size[0]);c=c.resize((int(c.size[0]*s),int(c.size[1]*s)))
    t=Image.new('RGB',(c.size[0],c.size[1]+28),'white');ImageDraw.Draw(t).text((4,2),k+' '+o['t'],fill=(200,0,0),font=fn);t.paste(c,(0,28));ims.append(t)
Wm=max(i.size[0] for i in ims);S=Image.new('RGB',(Wm,sum(i.size[1]+8 for i in ims)),'gray');y=0
for i in ims:S.paste(i,(0,y));y+=i.size[1]+8
S.save(out);print(S.size)
