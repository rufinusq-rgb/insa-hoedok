# 화면 근처만 그리기: 멀리 있는 쪽으로 가면 빈칸·형광펜·목차 숫자가 제대로 그려지는지, 쪽 위치 기억이 실제 위치와 같은지
import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip','/home/claude/work/fix2/목차 고침.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':800}); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(6500)
        await page.goto(B+'app.html'); await page.wait_for_timeout(9000)
        await page.evaluate("if(!has('blank'))setMode('blank')"); await page.wait_for_timeout(500); print('blank on',await page.evaluate("has('blank')"))
        for lab,rk in [('437','r08'),('217','r05'),('760','r11'),('612','r09')]:
            i=await page.evaluate(f"D.pages.findIndex(p=>p.label==='{lab}'&&p.round==='{rk}')")
            exp=await page.evaluate(f"items('blanks').filter(b=>b.p==={i}).length")
            await page.evaluate(f"jumpTo({i},0.3)"); await page.wait_for_timeout(1800)
            got=await page.evaluate(f"PG[{i}].ov.querySelectorAll('.bl').length/1")
            nb=await page.evaluate(f"items('blanks').filter(b=>b.p==={i}).reduce((s,b)=>s+b.r.length,0)")
            hc=await page.evaluate(f"PG[{i}].ov.querySelectorAll('.hcnp').length")
            dirty=await page.evaluate(f"PG[{i}].dirty")
            forced=await page.evaluate(f"(()=>{{renderPage({i});return PG[{i}].ov.querySelectorAll('.bl').length}})()")
            print('  forced renderPage',forced, await page.evaluate(f"items('blanks').filter(b=>b.p==={i}).map(b=>[inBQ(b),hiddenByRecall(b)]).slice(0,3)"))
            print(lab,'blank rects expected',nb,'drawn',got,'hcnp',hc,'dirty',dirty)
        mis=await page.evaluate("(()=>{posReset();const P=pgPos();let bad=0;PG.forEach((p,i)=>{if(p.box.offsetTop!==P[i][0])bad++});return bad})()")
        await page.evaluate("U.zoom=1.3;applyLayout(true)"); await page.wait_for_timeout(800)
        mis2=await page.evaluate("(()=>{const P=pgPos();let bad=0;PG.forEach((p,i)=>{if(p.box.offsetTop!==P[i][0])bad++});return bad})()")
        print('pos mismatch',mis,'after zoom',mis2)
        print('errors',errs[:3])
        await b.close()
asyncio.run(main())
