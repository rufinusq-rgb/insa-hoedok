import json
from PIL import Image,ImageDraw,ImageFont
D=json.load(open('/home/claude/dmtool/dm_out.json'))
fn=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',22)
def img(rk,p):return Image.open(f'/home/claude/dmimg/pages/{rk}/p{p:02d}.jpg').convert('RGB')
for d in D:
    rows=[]
    for k,t in enumerate(d['t']):
        im=img(t['rk'],t['p']);W,H=im.size
        x,y,w,h=t['r']
        cx=x+w/2
        x0=max(0,cx-.22);x1=min(1,cx+.22);y0=max(0,y-.012);y1=min(1,y+h+.012)
        dr=ImageDraw.Draw(im)
        for a in d['ans']:
            if a['rk']==t['rk'] and a['p']==t['p']:
                ax,ay,aw,ah=a['r'];dr.rectangle([ax*W,ay*H,(ax+aw)*W,(ay+ah)*H],outline=(0,90,255),width=2)
        dr.rectangle([x*W,y*H,(x+w)*W,(y+h)*H],outline=(255,0,0),width=3)
        c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
        lab=Image.new('RGB',(70,c.size[1]),'white');ImageDraw.Draw(lab).text((8,4),(t.get('c') or '')+f'{k+1}',fill=(200,0,0),font=fn)
        row=Image.new('RGB',(70+c.size[0],c.size[1]),'white');row.paste(lab,(0,0));row.paste(c,(70,0));rows.append(row)
    Wm=max(r.size[0] for r in rows);Hm=sum(r.size[1]+4 for r in rows)+34
    out=Image.new('RGB',(Wm,Hm),'white');dr=ImageDraw.Draw(out);dr.text((6,4),d['id']+' '+d['cueText'],fill=(0,0,0),font=fn)
    yy=34
    for r in rows:out.paste(r,(0,yy));yy+=r.size[1]+4
    out.save(f'/home/claude/dmimg/{d["id"]}.png')
print('ok')
