import asyncio
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000})
        page=await ctx.new_page(); errs=[]; page.on('pageerror',lambda e:errs.append(str(e))); page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        await page.set_input_files('#zipIn','/home/claude/test/unit_r01.zip')
        await page.wait_for_selector('.pb button',timeout=60000); await page.click('.pb button'); await page.wait_for_timeout(1500)
        await page.set_input_files('#zipIn','/home/claude/test/unit_r02.zip'); await page.wait_for_timeout(2500)
        await page.goto(B+'app.html'); await page.wait_for_timeout(4000)
        before=await page.evaluate("JSON.stringify({add:U.add,ov:U.ov})")
        print('blanks',await page.evaluate("items('blanks').map(b=>b.id+'@'+pageLabel(b.p)+' '+chOf(b))"))
        await page.evaluate("openUnits()"); await page.wait_for_timeout(500)
        print('sheet rows',await page.evaluate("[...document.querySelectorAll('.bulist label')].map(l=>l.innerText.replace(/\\n/g,' '))"))
        await page.screenshot(path='/home/claude/test/unit_sheet.png')
        # 1편 제2장 + 2편 전체(편 체크)
        labs=await page.query_selector_all('.bulist label')
        async def click(txt):
            for l in await page.query_selector_all('.bulist label'):
                if txt in await l.inner_text(): await (await l.query_selector('input')).click(); return
        await click('제2장 접근법'); await click('제2편 환경')
        print('go',await page.inner_text('#sheet .qrow:last-child button'))
        await page.click('#sheet .qrow:last-child button >> nth=1'); await page.wait_for_timeout(800)
        print('bunit',await page.evaluate("U.bunit"),'label',await page.evaluate("buLabel()"))
        print('in-range closed',await page.evaluate("items('blanks').filter(b=>inUnit(b)).map(b=>b.id+':'+(opened.has(b.id)?'open':'closed'))"))
        print('out drawn open',await page.evaluate("[...document.querySelectorAll('.bl')].map(e=>e.className)"))
        print('sub',(await page.inner_text('#sub')).replace('\n',' | '))
        # 다음 열기로 차례로 + 채점
        seq=[]
        for k in range(8):
            await page.evaluate("revealNext()"); await page.wait_for_timeout(250)
            seq.append(await page.evaluate("LASTB"))
            if k%2==0: await page.evaluate("LASTB&&judge(LASTB,'ok',true)")
            else: await page.evaluate("LASTB&&judge(LASTB,'ng',true)")
        print('opened seq',seq)
        print('toast',await page.inner_text('#toast'))
        print('sub',(await page.inner_text('#sub')).replace('\n',' | '))
        await page.screenshot(path='/home/claude/test/unit_page.png')
        # 새로고침 뒤 유지, 기록 그대로
        await page.reload(); await page.wait_for_timeout(4000)
        print('after reload bunit',await page.evaluate("U.bunit"))
        after=await page.evaluate("JSON.stringify({add:U.add,ov:U.ov})")
        print('add/ov same',before==after)
        # 핵심 빈칸만: 같은 장에서 내 빈칸(m-bbb)은 열린 채
        await page.evaluate("openUnits()"); await page.wait_for_timeout(400)
        print('buttons',await page.evaluate("[...document.querySelectorAll('#sheet .qrow:last-child button')].map(b=>b.innerText)"))
        await page.click('#sheet .qrow:last-child button >> nth=0'); await page.wait_for_timeout(800)
        print('core kind',await page.evaluate("U.bunitK"),'label',await page.evaluate("buLabel()"))
        print('core closed',await page.evaluate("items('blanks').filter(b=>!opened.has(b.id)).map(b=>b.id)"),'m-bbb in',await page.evaluate("inUnit(items('blanks').find(b=>b.id==='m-bbb'))"))
        await page.evaluate("U.bunit=[];saveU();renderAll();updateSub()")
        print('cleared; closed count',await page.evaluate("items('blanks').filter(b=>!opened.has(b.id)).length"),'of',await page.evaluate("items('blanks').length"))
        print('errors',errs)
        await b.close()
asyncio.run(main())
