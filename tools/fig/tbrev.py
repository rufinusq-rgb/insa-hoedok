import json,sys,base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
F={o['kind']+str(o['n']):o for o in json.load(open('/home/claude/fig/figs4.json'))}
CF=json.load(open('/home/claude/fig/cropfix.json'))
for k,v in CF.items():
    if k in F:F[k].update(v)
H=json.load(open(sys.argv[2]));keys=sys.argv[3].split(',');out=sys.argv[1]
css='table{border-collapse:collapse;font:13px "Noto Sans CJK KR",sans-serif;width:100%}td,th{border:1px solid #888;padding:3px 5px;vertical-align:middle}th{background:#e6ecf7;font-weight:600}'
parts=[]
for k in keys:
    o=F[k];im=Image.open(f"/home/claude/dmimg/pages/{o['rk']}/p{o['p']:02d}.jpg").convert('RGB');W,Hh=im.size
    c=im.crop((int(o['x0']*W),int(o['top']*Hh),int(o['x1']*W),int(o['bot']*Hh)));c.thumbnail((620,2000))
    b=io.BytesIO();c.save(b,'JPEG',quality=70)
    parts.append(f'<div style="display:flex;gap:8px;margin:6px;background:#fff;padding:4px"><div style="width:620px"><b style="color:#c00">{k}</b><br><img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"></div><div style="width:600px">{H.get(k,"(없음)")}</div></div>')
open('/tmp/tr.html','w').write(f'<html><head><style>{css}</style></head><body style="background:#888;margin:0">'+''.join(parts)+'</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1260,'height':800})
    pg.goto('file:///tmp/tr.html');pg.wait_for_timeout(400);pg.screenshot(path=out,full_page=True,type='jpeg',quality=75);br.close()
