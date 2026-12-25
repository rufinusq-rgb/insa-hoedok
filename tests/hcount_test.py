# 목차 숫자: 앱(JS)이 센 수가 파이썬 검증본(/home/claude/work/cnt/py_counts.json)과 같은지, 목차·쪽 표시 화면, 오류 없음
import asyncio,json,sys
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000},device_scale_factor=2); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(7000)
        await page.goto(B+'app.html'); await page.wait_for_timeout(10000)
        got=await page.evaluate("""(()=>{const m=headCounts();return heads().filter(h=>m.has(h.id)).map(h=>[D.pages[h.p].round,h.id,h.t.slice(0,20),m.get(h.id)])})()""")
        json.dump(got,open('/home/claude/test/hc_js.json','w'),ensure_ascii=False)
        print('js counts',len(got)); print(got[:3])
        for lab,rk,y in [('435','r08',.1),('437','r08',.25),('216','r05',.3)]:
            i=await page.evaluate(f"D.pages.findIndex(p=>p.label==='{lab}'&&p.round==='{rk}')")
            await page.evaluate(f"jumpTo({i},{y})"); await page.wait_for_timeout(2000)
            await page.screenshot(path=f'/home/claude/test/hc_{lab}.png')
        print('errors',errs)
        await b.close()
asyncio.run(main())
