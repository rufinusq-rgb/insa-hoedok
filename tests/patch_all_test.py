# 전체 시험: 1~11편 + 쪽지·모의고사·구조화 추가 파일 → 문항·빈칸·범위가 제자리에, 기존 문항에 거는 빈칸 번호, 모의고사 노랑, 기록 보존, 오류 없음
import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000}); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(7000)
        await page.goto(B+'app.html'); await page.wait_for_timeout(10000)
        info=await page.evaluate("""(()=>{const Q=D.quiz.items;const by={};for(const b of D.blanks){if(!b.id.includes('-'))continue;const k=String(b.q);by[k]=(by[k]||0)+1}
          return {items:Q.length,parts:[...new Set(Q.map(i=>i.part))],qs:Q.filter(i=>i.q>100000).map(i=>i.q),blanksByQ:by,
            mockB:D.blanks.filter(b=>b.mock).length,mockS:(D.qspans||[]).filter(s=>s.mock).length,
            orphan:D.blanks.filter(b=>typeof b.q==='number'&&!Q.find(i=>i.q===b.q)).map(b=>b.id+':'+b.q).slice(0,10),
            orphanS:(D.qspans||[]).filter(s=>typeof s.q==='number'&&!Q.find(i=>i.q===s.q)).map(s=>s.q).slice(0,10),
            badPage:D.blanks.filter(b=>!D.pages[b.p]).length}})()""")
        print(json.dumps(info,ensure_ascii=False))
        for lab in ['215','434','96','690']:
            i=await page.evaluate(f"D.pages.findIndex(p=>p.label==='{lab}'&&p.round==='{dict([('215','r05'),('434','r08'),('96','r03'),('690','r11')])[lab]}')")
            await page.evaluate("setMode('blank')"); await page.evaluate(f"jumpTo({i},0.3)"); await page.wait_for_timeout(1800)
            await page.screenshot(path=f'/home/claude/test/pa_{lab}.png')
        await page.evaluate("openQuiz(214002)"); await page.wait_for_timeout(1500); await page.screenshot(path='/home/claude/test/pa_quiz.png')
        await page.evaluate("openQuiz(2003)"); await page.wait_for_timeout(1500); await page.screenshot(path='/home/claude/test/pa_quiz3.png')
        print('errors',errs)
        await b.close()
asyncio.run(main())
