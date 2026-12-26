import json,os,sys
from PIL import Image,ImageDraw,ImageFont
F=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
fn=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',16)
tiles=[]
for i,o in enumerate(F):
    f=f"/home/claude/dmimg/pages/{o['rk']}/p{o['p']:02d}.jpg"
    if not os.path.exists(f):continue
    im=Image.open(f).convert('RGB');W,H=im.size
    x0,x1=o.get('x0',0.08),o.get('x1',0.94)
    c=im.crop((int(x0*W),int(o['top']*H),int(x1*W),int(o['bot']*H)))
    s=420/c.size[0];c=c.resize((420,max(1,int(c.size[1]*s))))
    if c.size[1]>420:c=c.resize((int(420*420/c.size[1]),420))
    t=Image.new('RGB',(430,c.size[1]+26),'white');d=ImageDraw.Draw(t)
    d.text((4,2),f"#{i} {o.get('kind','그림')}{o['n']} {o['label']}쪽 {o['title'][:18]}",fill=(200,0,0),font=fn);t.paste(c,(4,24))
    d.rectangle([0,0,429,t.size[1]-1],outline=(120,120,120))
    tiles.append(t)
k=0;page=0
while k<len(tiles):
    cols=[[],[],[]];hs=[0,0,0]
    while k<len(tiles):
        j=hs.index(min(hs))
        if hs[j]+tiles[k].size[1]>1300 and any(cols):break
        cols[j].append(tiles[k]);hs[j]+=tiles[k].size[1]+6;k+=1
    S=Image.new('RGB',(1300,max(hs)),'gray')
    for j,c in enumerate(cols):
        y=0
        for t in c:S.paste(t,(j*434,y));y+=t.size[1]+6
    S.save(f'{out}/s{page:02d}.png');page+=1
print(len(tiles),page)
