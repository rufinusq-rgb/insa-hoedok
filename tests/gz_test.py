# 구조화 자료 시험: 교재 묶음(6~8편) + 구조화 파일 넣기 → 구조 탭, 키워드→목차 연결, 목차 「구조」 표시, 크게 보기·백지 복원, 기록 그대로
import asyncio
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/work/r07/교재_r07.zip','/home/claude/work/r06/교재_r06.zip','/home/claude/work/r08/교재_r08.zip','/home/claude/work/gz/구조화자료.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000}); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(8000)
        await page.goto(B+'app.html'); await page.wait_for_timeout(8000)
        print('struct',await page.evaluate("(D.struct||[]).map(g=>g.pyeon+(g.missing?'x':''))"))
        print('links',await page.evaluate("(D.struct||[]).filter(g=>!g.missing).flatMap(g=>g.kws.map(k=>g.pyeon+'|'+k.ch+'|'+k.t.slice(0,14)+' → '+k.st+' '+((D.heads.find(h=>h.id===k.hid)||{}).t||'').slice(0,30)))"))
        print('GZH',await page.evaluate("GZH.size"))
        await page.evaluate("setSide('gz')"); await page.wait_for_timeout(500); await page.screenshot(path='/home/claude/test/gz_tab.png')
        await page.evaluate("setSide('toc')"); await page.evaluate("jumpTo(D.pages.findIndex(p=>p.label==='390'),0)"); await page.wait_for_timeout(1500); await page.screenshot(path='/home/claude/test/gz_toc.png')
        i=await page.evaluate("D.struct.findIndex(g=>g.pyeon===7)")
        await page.evaluate(f"gzOpen({i},true)"); await page.wait_for_timeout(1200); await page.screenshot(path='/home/claude/test/gz_cov.png')
        await page.click('#gzv .gzk.cov >> nth=3'); await page.wait_for_timeout(400)
        await page.click('text=장 제목도 가리기'); await page.wait_for_timeout(400); await page.screenshot(path='/home/claude/test/gz_cov2.png')
        await page.click('text=키워드 가리기'); await page.click('text=장 제목도 가리기'); await page.wait_for_timeout(300)
        await page.click('#gzv .gzk:not(.ttl) >> nth=6'); await page.wait_for_timeout(1500)
        print('after jump viewer gone:',await page.evaluate("!document.querySelector('#gzv')"),'cur',await page.evaluate("CUR&&CUR.t"))
        print('errors',errs)
        await b.close()
asyncio.run(main())
