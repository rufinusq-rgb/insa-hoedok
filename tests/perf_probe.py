import asyncio,json,sys
from playwright.async_api import async_playwright
B='http://localhost:8765/insa-hoedok/'
ZIPS=['/home/claude/dl/test_r01.zip','/home/claude/dl/r02/b.zip','/home/claude/dl/r03/b.zip','/home/claude/dl/r04/b.zip','/home/claude/dl/r05/b.zip']+[f'/home/claude/work/r{k:02d}/교재_r{k:02d}.zip' for k in range(6,12)]+['/home/claude/work/final/쪽지 모의고사 구조화 추가.zip','/home/claude/work/fix2/목차 고침.zip']
LOAD='--load' in sys.argv
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':800}); page=await ctx.new_page()
        errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
        await page.goto(B+'index.html#stay'); await page.wait_for_timeout(800)
        for z in ZIPS: await page.set_input_files('#zipIn',z); await page.wait_for_timeout(6500)
        # 빈칸 많이 있는 상태 흉내: 내 빈칸 1500개 추가(기록 넣기 대신 앱 안에서)
        t0=await page.evaluate("performance.now()")
        await page.goto(B+'app.html'); await page.wait_for_timeout(9000)
        await page.evaluate("""(()=>{const n=D.pages.length;for(let k=0;k<1500;k++){const i=Math.floor(Math.random()*n);const rr=roundOf(i);U.add.blanks.push({id:'m-t'+k,q:'me',mine:1,p:i,rk:rr.key,lp:i-rr.start,r:[[.2,.3+(k%40)*.015,.1,.012]],k:[],chk:false,note:'',t:0})}for(let k=0;k<800;k++){const i=Math.floor(Math.random()*n);const rr=roundOf(i);U.add.hls.push({id:'h-t'+k,c:'y',p:i,rk:rr.key,lp:i-rr.start,r:[[.2,.3+(k%40)*.015,.2,.012]],t:0})}})()""")
        r=await page.evaluate("""(()=>{const t=performance.now();renderAll();const a=performance.now()-t;
          const t2=performance.now();for(let k=0;k<50;k++)renderPage(400);const b=(performance.now()-t2)/50;
          const t3=performance.now();for(let k=0;k<50;k++)heads();const c=(performance.now()-t3)/50;
          const t4=performance.now();for(let k=0;k<50;k++)items('blanks');const d=(performance.now()-t4)/50;
          const t5=performance.now();renderTree();const e=performance.now()-t5;
          return {renderAll:a|0,renderPage:+b.toFixed(2),heads:+c.toFixed(2),itemsBlanks:+d.toFixed(2),renderTree:e|0,dom:document.getElementsByTagName('*').length,ovNodes:document.querySelectorAll('.ov *').length,pages:D.pages.length,heap:(performance.memory?performance.memory.usedJSHeapSize/1e6|0:0)}})()""")
        print(json.dumps(r))
        # 빈칸 하나 여닫을 때(실제 사용) 걸리는 시간
        r2=await page.evaluate("""(()=>{const b=items('blanks').find(b=>b.p===400)||items('blanks')[0];const t=performance.now();opened.add(b.id);renderPage(b.p);updateSub();return performance.now()-t})()""")
        r3=await page.evaluate("""(()=>{const t=performance.now();setMode('blank');return performance.now()-t})()""")
        r4=await page.evaluate("""(()=>{const t=performance.now();toggleKind(true);return performance.now()-t})()""")
        print('blank open',round(r2,1),'setMode blank',round(r3,1),'toggle all',round(r4,1))
        # 프로파일: renderAll 내부
        prof=await page.evaluate("""(()=>{const f={};const wrap=(n)=>{const o=window[n];if(typeof o!=='function')return;window[n]=function(...a){const t=performance.now();const r=o.apply(this,a);f[n]=(f[n]||0)+performance.now()-t;return r}};
          ['heads','items','visiblePages','headCounts','sessionT','inUnit','inBQ','blanksInHead','trivialHead','numberBlanks','buildTree','chOf'].forEach(wrap);
          const t=performance.now();renderAll();f.total=performance.now()-t;for(const k in f)f[k]=+f[k].toFixed(0);return f})()""")
        print('profile',json.dumps(prof))
        print('errors',errs[:3])
        await b.close()
asyncio.run(main())
