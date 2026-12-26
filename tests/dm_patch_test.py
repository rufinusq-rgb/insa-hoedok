# 강사 두문자 추가 파일: 38개가 들어가고, 글자가 맞고, 교재 쪽이 맞고, 사용자 기록은 그대로인지
import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip','/home/claude/work/fix2/목차 고침.zip']
SPEC=json.load(open('/home/claude/work/dm/pkg/data/quiz/dmbhs.json'))['dumunja']
import sys;sys.path.insert(0,'/home/claude/dmtool');from final import F
NAMES=[f[0] for f in F]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':900});page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay');await page.wait_for_timeout(800)
        for z in ZIPS:await page.set_input_files('#zipIn',z);await page.wait_for_timeout(6500)
        await page.goto(B+'app.html');await page.wait_for_timeout(9000)
        # 사용자 기록 만들기(내 두문자 1개, 내 빈칸 1개)
        await page.evaluate("""(()=>{const r=D.rounds.find(r=>r.key==='r06');U.add.dumunja.push({id:'d-test1',mine:1,rk:'r06',lp:5,p:r.start+5,t:[{lp:5,p:r.start+5,r:[.2,.2,.02,.02]},{lp:5,p:r.start+5,r:[.25,.2,.02,.02]}],ans:[]});
          U.add.blanks.push({id:'m-test1',mine:1,rk:'r06',lp:5,p:r.start+5,r:[[.3,.3,.1,.02]]});saveU()})()""")
        before=await page.evaluate("[items('dumunja').length,items('blanks').length]")
        await page.set_input_files('#zipIn','/home/claude/work/dm/강사 두문자.zip') if await page.query_selector('#zipIn') else None
        await page.goto(B+'index.html#stay');await page.wait_for_timeout(800)
        await page.set_input_files('#zipIn','/home/claude/work/dm/강사 두문자.zip');await page.wait_for_timeout(5000)
        await page.goto(B+'app.html');await page.wait_for_timeout(9000)
        await page.evaluate("loadWords()");await page.wait_for_timeout(3000)
        res=await page.evaluate("""(()=>{const ds=items('dumunja');const b=ds.filter(d=>/^bhs-/.test(d.id));
          return {all:ds.length,bhs:b.length,mine:ds.filter(d=>d.id==='d-test1').length,blank:items('blanks').filter(x=>x.id==='m-test1').length,
          own:b.filter(d=>d.own||d.mine).length,
          L:b.map(d=>({id:d.id,ch:dmT(d).map(t=>dmChar(t)).join(''),pg:dmT(d).map(t=>D.pages[t.p].round+':'+D.pages[t.p].label),cue:d.cueText,na:(d.ans||[]).length}))}})()""")
        print('before',before,'all',res['all'],'bhs',res['bhs'],'user dm kept',res['mine'],'user blank kept',res['blank'],'own/mine flags',res['own'])
        bad=0
        for nm,g in zip(NAMES,res['L']):
            if g['ch']!=nm: bad+=1;print('  글자 다름',g['id'],g['ch'],nm)
        print('letters mismatch',bad)
        print(res['L'][0],res['L'][-1])
        # 화면: 두문자 탭, 퀴즈 열기, 쪽 위 상자
        await page.evaluate("openDmTab()");await page.wait_for_timeout(1200)
        n=await page.evaluate("document.querySelectorAll('#tree *').length");print('dm tab nodes',n)
        await page.evaluate("(()=>{const d=items('dumunja').find(d=>d.id==='bhs-02');openDm(d)})()");await page.wait_for_timeout(1500)
        await page.screenshot(path='/home/claude/test/dm_quiz.png')
        await page.evaluate("$('#sheet').hidden=true");
        i=await page.evaluate("items('dumunja').find(d=>d.id==='bhs-02').t[0].p")
        await page.evaluate(f"setMK('dm');jumpTo({i},0.0)");await page.wait_for_timeout(1800)
        nb=await page.evaluate(f"PG[{i}].ov.querySelectorAll('.dm').length");print('dm boxes on page',nb)
        await page.screenshot(path='/home/claude/test/dm_page.png')
        await page.evaluate("setMK(null)")
        print('errors',errs[:3])
        await b.close()
asyncio.run(main())
