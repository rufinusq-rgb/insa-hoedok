# 구조화 전체 시험: 1~11편 + 구조화 파일 → 앱이 고른 연결을 파일로 저장(파이썬 match.py 결과와 비교), 목차 고침 적용, 오류 없음
import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/gz/구조화자료.zip']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1400,'height':1000}); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(7000)
        await page.goto(B+'app.html'); await page.wait_for_timeout(10000)
        L=await page.evaluate("(D.struct||[]).flatMap(g=>(g.kws||[]).map(k=>{const h=D.heads.find(h=>h.id===k.hid)||{};return [g.pyeon,k.ch,k.t,k.st,h.t||'',k.jp?pageLabel(k.jp.p):pageLabel(h.p)]}))")
        json.dump(L,open('/home/claude/test/gz_js.json','w'),ensure_ascii=False)
        print('missing',await page.evaluate("(D.struct||[]).filter(g=>g.missing).map(g=>g.pyeon)"),'n',len(L))
        print("fixed",await page.evaluate("D.heads.filter(h=>/(수요>공급|공급>수요|Make 전략|2단계 - 조사|: SHRM\) 단계|① 공헌|③ 평가제도|③ 지불능력|\(3\) 이직을|\(1\) 지적 자본|인력 유지 · 안정|정착시기 - 조직|FRI\)$|① 동기요인|① 에이젼시|① 피평가자)/.test(h.t)).length"))
        print('chap-only',[x[:4] for x in L if x[3]=='chap'])
        print('errors',errs)
        await b.close()
asyncio.run(main())
