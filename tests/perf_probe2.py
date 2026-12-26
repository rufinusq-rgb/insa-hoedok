import asyncio,json,sys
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
        cdp=await ctx.new_cdp_session(page)
        await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})   # 태블릿 비슷하게 CPU 4배 느리게
        t=await page.evaluate("Date.now()")
        await page.goto(B+'app.html')
        await page.wait_for_function("typeof PG!=='undefined'&&PG.length>700&&document.querySelectorAll('#tree .node').length>100",timeout=120000)
        t2=await page.evaluate("Date.now()");print('boot(ms, cpu x4)',t2-t)
        await page.wait_for_timeout(3000)
        r=await page.evaluate("""(async()=>{const v=$('#viewer');const fr=[];let last=performance.now();let run=true;
          const loop=()=>{const n=performance.now();fr.push(n-last);last=n;if(run)requestAnimationFrame(loop)};requestAnimationFrame(loop);
          for(let k=0;k<60;k++){v.scrollTop+=180;await new Promise(r=>setTimeout(r,33))}
          await new Promise(r=>setTimeout(r,800));run=false;fr.sort((a,b)=>a-b);
          return {frames:fr.length,median:+fr[fr.length>>1].toFixed(1),p95:+fr[Math.floor(fr.length*.95)].toFixed(1),max:+fr[fr.length-1].toFixed(1),long:fr.filter(x=>x>100).length}})()""")
        print('scroll (cpu x4)',json.dumps(r))
        r3=await page.evaluate(open('/tmp/prof.js').read())
        print('setMode blank on/off (cpu x4)',r3)
        r4=await page.evaluate("""(()=>{const t=performance.now();renderTree();return (performance.now()-t)|0})()""");print('renderTree x4',r4)
        r5=await page.evaluate("""(()=>{const i=400;const t=performance.now();jumpTo(i,0.3);return (performance.now()-t)|0})()""");print('jump',r5)
        pos=await page.evaluate("PG.slice(0,800).map(p=>[p.box.offsetTop,p.box.offsetHeight])")
        json.dump(pos,open('/home/claude/test/pos_'+('cv' if '--cv' in sys.argv else 'base')+'.json','w'))
        print('errors',errs[:3])
        await b.close()
asyncio.run(main())
