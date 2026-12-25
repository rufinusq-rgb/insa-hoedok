# 6~11편 추가 시험: 묶음 넣기 → 편 순서·목차·학자·쪽 그림(100쪽 넘는 편) → 내 빈칸 만들고 새로고침 뒤 보존
# 필요: /home/claude/work/rNN/교재_rNN.zip (tools/r06_11/finish.py로 만든 것)
import asyncio,sys
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=[f'/home/claude/work/{k}/교재_{k}.zip' for k in (sys.argv[1:] or ['r11','r06','r10','r07','r09','r08'])]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000}); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS:
            await page.set_input_files('#zipIn',z); await page.wait_for_timeout(9000)
        print('index rows',await page.evaluate("[...document.querySelectorAll('#ctRows .row')].map(r=>r.innerText.replace(/\\n/g,' '))"))
        await page.goto(B+'app.html'); await page.wait_for_timeout(8000)
        print('rounds',await page.evaluate("D.rounds.map(r=>[r.key,r.part,r.start,r.n])"))
        print('pages',await page.evaluate("[D.pages.length,D.pages[0].label,D.pages.at(-1).label]"))
        print('lv0-1',await page.evaluate("D.heads.filter(h=>h.lv<=1).map(h=>pageLabel(h.p)+' '+h.t)"))
        print('lv2 n',await page.evaluate("D.heads.filter(h=>h.lv==2).length"))
        print('scholar groups',await page.evaluate("(D.scholars||[]).length"))
        for lab in ['267','408','760','806']:
            i=await page.evaluate(f"D.pages.findIndex(p=>p.label==='{lab}')")
            if i<0: continue
            await page.evaluate(f"jumpTo({i},0.3)"); await page.wait_for_timeout(1800)
            await page.screenshot(path=f'/home/claude/test/s6_{lab}.png')
        await page.evaluate("setSide('sc')"); await page.wait_for_timeout(600); await page.screenshot(path='/home/claude/test/s6_sc.png')
        await page.evaluate("setSide('toc')")
        i=await page.evaluate("D.pages.findIndex(p=>p.label==='780')")
        await page.evaluate("setMode('blank')"); await page.evaluate("setMK('mine')"); await page.wait_for_timeout(2500)
        await page.evaluate(f"jumpTo({i},0.5)"); await page.wait_for_timeout(1500)
        pt=await page.evaluate(f"(()=>{{const w=wordsOf({i}).find(w=>w[1]>0.5&&w[2]>0.05);const r=PG[{i}].box.getBoundingClientRect();return [r.left+(w[0]+w[2]/2)*r.width,r.top+(w[1]+w[3]/2)*r.height]}})()")
        await page.mouse.click(pt[0],pt[1]); await page.wait_for_timeout(1500)
        a=await page.evaluate("JSON.stringify(U.add.blanks.map(b=>b.id+':'+b.rk+':'+b.lp))"); print('mine',a)
        await page.reload(); await page.wait_for_timeout(8000)
        b2=await page.evaluate("JSON.stringify(U.add.blanks.map(b=>b.id+':'+b.rk+':'+b.lp))"); print('after reload same:',a==b2)
        print('errors',errs)
        await b.close()
asyncio.run(main())
