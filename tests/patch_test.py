# 쪽지시험 추가 파일: 교재를 다시 넣지 않고 쪽지 문항·빈칸·답 범위만 더한다. 기록·바꾼 그림 그대로, 드라이브 보관·다른 기기 받기(가짜 드라이브).
# 필요: /home/claude/test/test_r05rec.zip, /home/claude/work/patch_qtest/쪽지_qtest.zip (work/mkpatch_test.py)
import asyncio
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
FAKE=open('/home/claude/insa-hoedok/tests/img_sync_test.py').read().split('FAKE="""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000}); await ctx.add_init_script(FAKE)
        page=await ctx.new_page(); errs=[]; page.on('pageerror',lambda e:errs.append(str(e))); page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        await page.evaluate("localStorage.setItem('FAKE_OFF','1')")
        await page.set_input_files('#zipIn','/home/claude/test/test_r05rec.zip')
        await page.wait_for_selector('.pb button',timeout=90000); await page.click('.pb button'); await page.wait_for_timeout(1500)
        await page.goto(B+'app.html'); await page.wait_for_timeout(5000)
        i=await page.evaluate("D.pages.findIndex(p=>p.label==='196')")
        await page.evaluate(f"""(async()=>{{const c=document.createElement('canvas');c.width=1344;c.height=1900;const x=c.getContext('2d');x.fillStyle='#f88';x.fillRect(0,0,c.width,c.height);
          const blob=await new Promise(r=>c.toBlob(r,'image/jpeg',.8));const a=await window.claude.use('assets');const up=await a.upload(blob,{{type:'image/jpeg'}});U.pageImg[sk({i})]=up.id;saveU()}})()""")
        await page.wait_for_timeout(1500)
        before=await page.evaluate("({quiz:D.quiz.items.length,blanks:D.blanks.length,add:U.add.blanks.map(b=>b.id),img:JSON.stringify(U.pageImg)})")
        print('before',before)
        # 드라이브 연결된 상태로 쪽지 파일 넣기
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        await page.evaluate("localStorage.removeItem('FAKE_OFF')")
        await page.set_input_files('#zipIn','/home/claude/work/patch_qtest/쪽지_qtest.zip'); await page.wait_for_timeout(4000)
        print('log:',(await page.inner_text('#log')).strip().split('\n')[-3:])
        print('rows:',await page.evaluate("[...document.querySelectorAll('#ctRows .row')].map(r=>r.innerText.replace(/\\n/g,' '))"))
        print('drive:',await page.evaluate("Object.keys(JSON.parse(localStorage.getItem('FAKE_DRIVE')||'{}'))"))
        await page.goto(B+'app.html'); await page.wait_for_timeout(5000)
        print('after',await page.evaluate("({quiz:D.quiz.items.length,blanks:D.blanks.length,add:U.add.blanks.map(b=>b.id),img:JSON.stringify(U.pageImg)})"))
        print('patch blanks',await page.evaluate("D.blanks.filter(b=>/qtest/.test(b.id)).map(b=>b.id+' q'+b.q+' '+qLbl(b.q)+' @'+pageLabel(b.p))"))
        print('patch spans',await page.evaluate("(D.qspans||[]).filter(s=>s.q===199001).map(s=>pageLabel(s.p)+' '+s.y)"))
        print('quiz item',await page.evaluate("JSON.stringify(D.quiz.items.find(x=>x.q===199001))"))
        await page.evaluate("openQuiz(199001)"); await page.wait_for_timeout(1500); await page.screenshot(path='/home/claude/test/patch_quiz.png')
        await page.evaluate("$('#sheet').hidden=true")
        await page.evaluate(f"jumpTo({i},0)"); await page.wait_for_timeout(1500); await page.screenshot(path='/home/claude/test/patch_page.png')
        # 다른 기기 흉내: 기기의 쪽지 파일을 지우고 첫 화면에서 연결 → 받아 오기
        await page.evaluate("""(async()=>{const c=await caches.open(INSA.CFG.CONTENT_CACHE);for(const r of await c.keys())if(/data\\/quiz\\/|\\/quiz\\/qtest\\//.test(r.url))await c.delete(r)})()""")
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        print('local patches after delete',await page.evaluate("INSA.Content.patches()"))
        await page.evaluate("afterConnect()"); await page.wait_for_timeout(3000)
        print('local patches after connect',await page.evaluate("INSA.Content.patches()"),(await page.inner_text('#log')).strip().split('\n')[-2:])
        await page.goto(B+'app.html'); await page.wait_for_timeout(5000)
        print('final',await page.evaluate("({quiz:D.quiz.items.length,pb:D.blanks.filter(b=>/qtest/.test(b.id)).length,add:U.add.blanks.length})"))
        print('errors',errs)
        await b.close()
asyncio.run(main())
