# 형광펜(2안 6색) + 답안 목차 연습: 칠하기·지우기·되돌리기·새로고침 뒤 남는지, 답안 묶음 목록·연습 화면, 오류 없음
import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip','/home/claude/work/fix2/old_fix2.zip','/home/claude/work/fix2/목차 고침.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000},device_scale_factor=1.5); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(6500)
        await page.goto(B+'app.html'); await page.wait_for_timeout(9000)
        before=await page.evaluate("JSON.stringify({b:U.add.blanks.length,d:U.add.dumunja.length})")
        i=await page.evaluate("D.pages.findIndex(p=>p.label==='216'&&p.round==='r05')")
        await page.evaluate(f"jumpTo({i},0.55)"); await page.wait_for_timeout(1500)
        await page.click('#hlBtn'); await page.wait_for_timeout(800)
        await page.evaluate("loadWords()"); await page.wait_for_timeout(4000)
        pal=await page.evaluate("[...document.querySelectorAll('#hlPal .hlc')].length"); print('palette',pal)
        # 색마다 한 단어씩 칠하기 (mkTap 직접 호출: 화면 좌표 대신 쪽 좌표)
        res=await page.evaluate(f"""(()=>{{const i={i};const ws=wordsOf(i).filter(w=>w[1]>.55&&w[1]<.9);const ks=['y','g','v','p','o','b'];const out=[];
          ks.forEach((k,j)=>{{U.hlc=k;const w=ws[j*6];mkTap(i,[w[0]+w[2]/2,w[1]+w[3]/2]);out.push(k)}});return [U.add.hls.length,U.add.hls.map(h=>h.c).join('')]}})()""")
        print('added',res)
        await page.wait_for_timeout(800); await page.screenshot(path='/home/claude/test/hl1.png')
        # 지우기(같은 곳 다시 톡) → 되돌리기
        r2=await page.evaluate(f"""(()=>{{const i={i};const h=U.add.hls[0];const r=h.r[0];mkTap(i,[r[0]+r[2]/2,r[1]+r[3]/2]);const a=U.add.hls.length;mkUndo();return [a,U.add.hls.length,U.mineDel.includes(h.id)]}})()""")
        print('delete/undo',r2)
        await page.click('#hlBtn'); await page.wait_for_timeout(500)
        await page.reload(); await page.wait_for_timeout(9000)
        after=await page.evaluate("JSON.stringify({b:U.add.blanks.length,d:U.add.dumunja.length,h:U.add.hls.length})")
        print('before',before,'after reload',after)
        bk=await page.evaluate("Store.get('bk_latest').then(s=>s&&s.hls?s.hls.length:-1)"); print('backup hls',bk)
        # 숨기기 토글
        await page.evaluate(f"jumpTo({i},0.55)"); await page.wait_for_timeout(1500)
        n1=await page.evaluate(f"PG[{i}].ov.querySelectorAll('.hl').length")
        await page.evaluate("U.hlShow=false;renderAll()"); await page.wait_for_timeout(300); n2=await page.evaluate(f"PG[{i}].ov.querySelectorAll('.hl').length")
        await page.evaluate("U.hlShow=true;renderAll()"); print('hl shown/hidden',n1,n2)
        # 답안 목차
        await page.click('#tabAn'); await page.wait_for_timeout(1200)
        nb=await page.evaluate("answerBlocks().length"); print('answer blocks',nb)
        info=await page.evaluate("answerBlocks().map(b=>[b.kind,pageLabel(b.h.p),b.rows.length,b.q.slice(0,40)])")
        json.dump(info,open('/home/claude/test/an_blocks.json','w'),ensure_ascii=False)
        await page.screenshot(path='/home/claude/test/an_list.png')
        hf=json.load(open('/home/claude/work/fix3/headfix3.json'))
        ok=await page.evaluate("""(hf)=>hf.filter(f=>{const id=(f.rk==='r01'?'':f.rk+':')+f.id;const h=heads().find(h=>h.id===id);return h&&h.t===f.t}).length""",hf); print('headfix ok',ok,'/',len(hf))
        k=await page.evaluate("answerBlocks().findIndex(b=>b.q.includes('인턴제도'))")
        await page.evaluate(f"anOpen({max(k,0)})"); await page.wait_for_timeout(1500)
        await page.screenshot(path='/home/claude/test/an1.png')
        await page.click("#anv .bar button:has-text('다음 하나 보기')"); await page.click("#anv .bar button:has-text('다음 하나 보기')"); await page.wait_for_timeout(500)
        await page.screenshot(path='/home/claude/test/an2.png')
        print('errors',errs)
        await b.close()
asyncio.run(main())
