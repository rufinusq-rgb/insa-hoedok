# 앱에 실어 보낸 추가 파일(fix3, dmbhs)이 zip 없이 저절로 들어가는지, 두 번 들어가지 않는지
import asyncio
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':900});page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay');await page.wait_for_timeout(1500)
        print('after first open',await page.evaluate("INSA.Content.patches()"))
        for z in ZIPS:await page.set_input_files('#zipIn',z);await page.wait_for_timeout(6500)
        await page.goto(B+'index.html#stay');await page.wait_for_timeout(1500)
        print('patches',await page.evaluate("INSA.Content.patches()"))
        print('log',await page.evaluate("document.body.innerText.match(/새 자료[^\\n]*/g)"))
        await page.goto(B+'app.html');await page.wait_for_timeout(9000)
        print(await page.evaluate("({bhs:items('dumunja').filter(d=>/^bhs-/.test(d.id)).length,h035:heads().find(h=>h.id==='h035')?.t})"))
        await page.goto(B+'index.html#stay');await page.wait_for_timeout(1500)
        print('second open log',await page.evaluate("document.body.innerText.match(/새 자료[^\\n]*/g)"))
        print('errors',errs[:3]);await b.close()
asyncio.run(main())
