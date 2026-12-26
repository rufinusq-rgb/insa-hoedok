import sys,subprocess,os,glob
# SVG → PNG(크롬)로 확인용 시트 만들기
from playwright.sync_api import sync_playwright
ks=sys.argv[2].split(',');out=sys.argv[1]
html='<html><body style="margin:0;background:#888">'+''.join(f'<div style="background:#fff;width:640px;margin:6px;display:inline-block;vertical-align:top"><div style="font:14px sans-serif;color:#c00">{k}</div>{open(f"/home/claude/fig/simp/{k}.svg").read()}</div>' for k in ks)+'</body></html>'
open('/tmp/r.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1320,'height':800})
    pg.goto('file:///tmp/r.html');pg.wait_for_timeout(500);pg.screenshot(path=out,full_page=True);b.close()
