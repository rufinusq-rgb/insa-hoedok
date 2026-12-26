# 그림·표 모아보기: 목록, 크게 보기(교재 그림 잘림 확인), 단순화 그림, 내 그림(펜·사진), 별, 백업, 새로고침 뒤 보존
import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':900});page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay');await page.wait_for_timeout(1200)
        for z in ZIPS:await page.set_input_files('#zipIn',z);await page.wait_for_timeout(6500)
        await page.goto(B+'app.html');await page.wait_for_timeout(9000)
        await page.click('#tabFg');await page.wait_for_timeout(2500)
        n=await page.evaluate("document.querySelectorAll('#tree .fgrow').length");print('rows',n,'figs',await page.evaluate("FIGS.length"))
        await page.evaluate("FGF.simp=true;renderFg()");print('simp rows',await page.evaluate("document.querySelectorAll('#tree .fgrow').length"))
        await page.evaluate("FGF.simp=false;FGF.kind='표';renderFg()");print('table rows',await page.evaluate("document.querySelectorAll('#tree .fgrow').length"))
        await page.evaluate("FGF.kind='all';renderFg()")
        i=await page.evaluate("figList().findIndex(f=>f.k==='그림130')");await page.evaluate(f"fgOpen({i})");await page.wait_for_timeout(1500)
        await page.screenshot(path='/home/claude/test/fg_view.png')
        print('panes',await page.evaluate("[...document.querySelectorAll('#fgv .fgpt b')].map(e=>e.textContent)"))
        # 펜으로 그리기
        await page.evaluate("[...document.querySelectorAll('#fgv button')].find(b=>b.textContent==='내 그림 그리기').click()");await page.wait_for_timeout(500)
        bx=await page.evaluate("(()=>{const r=document.querySelector('#fgpad canvas').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
        await page.mouse.move(bx[0]+50,bx[1]+50);await page.mouse.down();await page.mouse.move(bx[0]+200,bx[1]+120,steps=8);await page.mouse.move(bx[0]+300,bx[1]+60,steps=8);await page.mouse.up()
        await page.mouse.move(bx[0]+60,bx[1]+200);await page.mouse.down();await page.mouse.move(bx[0]+400,bx[1]+200,steps=8);await page.mouse.up()
        await page.screenshot(path='/home/claude/test/fg_pad.png')
        await page.evaluate("[...document.querySelectorAll('#fgpad button')].find(b=>b.textContent==='저장').click()");await page.wait_for_timeout(500)
        print('mine strokes',await page.evaluate("(U.figs['그림130'].pen.st||[]).length"),'panes',await page.evaluate("[...document.querySelectorAll('#fgv .fgpt b')].map(e=>e.textContent)"))
        await page.screenshot(path='/home/claude/test/fg_mine.png')
        # 별
        await page.evaluate("[...document.querySelectorAll('#fgv button')].find(b=>b.textContent.includes('별 표시')).click()");await page.wait_for_timeout(300)
        # 사진 넣기 (그림131)
        await page.evaluate("document.querySelector('#fgv').remove()")
        j=await page.evaluate("figList().findIndex(f=>f.k==='그림131')");await page.evaluate(f"fgOpen({j})");await page.wait_for_timeout(800)
        async with page.expect_file_chooser() as fc:
            await page.evaluate("[...document.querySelectorAll('#fgv button')].find(b=>b.textContent==='사진으로 넣기').click()")
        ch=await fc.value;await ch.set_files('/home/claude/dmimg/pages/r06/p10.jpg');await page.wait_for_timeout(2500)
        print('photo id',await page.evaluate("U.figs['그림131']&&U.figs['그림131'].img"),'img shown',await page.evaluate("!!document.querySelector('#fgv .fgimg')&&document.querySelector('#fgv .fgimg').naturalWidth"))
        snap=await page.evaluate("Object.keys(mineSnap().figs)");print('backup figs',snap)
        await page.reload();await page.wait_for_timeout(9000)
        print('after reload',await page.evaluate("Object.fromEntries(Object.entries(U.figs).map(([k,v])=>[k,{st:(v.pen&&v.pen.st||[]).length,img:!!v.img,star:v.star||0}]))"))
        await page.click('#tabFg');await page.wait_for_timeout(2000)
        await page.evaluate("FGF.star=true;renderFg()");print('star rows',await page.evaluate("document.querySelectorAll('#tree .fgrow').length"))
        await page.evaluate("FGF.star=false;renderFg()")
        # 내 그림 지우기 → 단순화로
        i=await page.evaluate("figList().findIndex(f=>f.k==='그림130')");await page.evaluate(f"fgOpen({i})");await page.wait_for_timeout(800)
        await page.evaluate("[...document.querySelectorAll('#fgv button')].find(b=>b.textContent==='내 그림 지우기').click()");await page.wait_for_timeout(500)
        print('after delete panes',await page.evaluate("[...document.querySelectorAll('#fgv .fgpt b')].map(e=>e.textContent)"),'entry kept',await page.evaluate("'그림130' in U.figs"))
        # 백업에서 되살려도 지운 그림이 돌아오지 않는지
        n=await page.evaluate("mergeMine(Object.assign(mineSnap(),{figs:{'그림130':{pen:{st:[{c:'#000',w:4,pts:[.1,.1,.2,.2]}]}}}}))");print('merge restored',n,'still deleted',await page.evaluate("!figMine('그림130')"))
        # 모든 그림 교재 잘림이 쪽 범위 안인지
        print('bad crops',await page.evaluate("FIGS.filter(f=>f.r[0]<0||f.r[1]<0||f.r[0]+f.r[2]>1.001||f.r[1]+f.r[3]>1.001||f.r[3]<0.01).map(f=>f.k)"))
        print('errors',errs[:5])
        await b.close()
asyncio.run(main())
