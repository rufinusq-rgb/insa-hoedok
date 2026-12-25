# 목차 고침 2(fix2) + 비슷한 글자 검색: 고침이 다 들어갔는지, 검색이 OCR 한 글자 오류도 찾는지, 목차 숫자 그대로인지, 오류 없음
import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip','/home/claude/work/fix2/목차 고침.zip']
HF=json.load(open('/home/claude/work/fix2/headfix2.json'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000}); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(6500)
        await page.goto(B+'app.html'); await page.wait_for_timeout(10000)
        got=await page.evaluate("""(hf)=>hf.map(f=>{const id=(f.rk==='r01'?'':f.rk+':')+f.id;const h=heads().find(h=>h.id===id)||heads().find(h=>h.id===f.rk+':'+f.id);return h?h.t===f.t:null})""",HF)
        print('headfix applied',sum(1 for g in got if g),'/',len(got),[HF[i]['id'] for i,g in enumerate(got) if not g])
        n=await page.evaluate("headCounts().size"); print('counts',n)
        for q in ['인적자원','직무재설계','동기부여','서비스','Leventhal']:
            await page.fill('#q',q); await page.wait_for_timeout(900)
            r=await page.evaluate("""(()=>{const it=[...document.querySelectorAll('#tree .res .item .meta')].map(m=>m.textContent);return [it.length,it.filter(t=>t.includes('비슷한 글자')).length]})()""")
            print(q,r)
        await page.fill('#q','스트레스'); await page.wait_for_timeout(900); await page.screenshot(path='/home/claude/test/fz.png')
        print('errors',errs)
        await b.close()
asyncio.run(main())
