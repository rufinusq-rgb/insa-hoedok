"""속도 재기: CPU 4배 느리게(태블릿 비슷), 내 빈칸·형광펜을 많이 넣은 상태에서 동작별 시간(ms)을 잰다.
   사용: python3 tests/perf_test.py [추가 파일까지 넣어 둔 크롬 프로필 폴더]   (원본 프로필은 복사해서 쓴다)"""
import asyncio,json,sys,shutil,os
from playwright.async_api import async_playwright
SRC=sys.argv[1] if len(sys.argv)>1 else '/tmp/prof_up'; PR='/tmp/prof_iperf'; B='http://localhost:8767/insa-hoedok/'
SEED="""()=>{const bs=items0('blanks');const S=D.pages.length;let n=0;for(let p=0;p<S;p+=1)for(let k=0;k<3;k++){const r=roundOf(p);U.add.blanks.push({id:'m-perf'+(n++),p,rk:r.key,lp:p-r.start,r:[[.2+.2*k,.2+.1*k,.08,.015]],a:'시험',mine:true})}
 for(let p=0;p<S;p+=2){const r=roundOf(p);U.add.hls.push({id:'h-perf'+p,c:'y',p,rk:r.key,lp:p-r.start,r:[[.3,.5,.2,.015]],t:'시험'})}saveU();return n}"""
M="""async()=>{const R={};const v=$('#viewer');const wait=ms=>new Promise(r=>setTimeout(r,ms));
 const paint=()=>new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));
 const T=async(nm,f,n=5)=>{const a=[];for(let i=0;i<n;i++){await wait(900);const t=performance.now();f(i);await paint();a.push(performance.now()-t)}a.sort((x,y)=>x-y);R[nm]=[Math.round(a[a.length>>1]),Math.round(a[a.length-1])]};
 const lt=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>lt.push(e.duration))).observe({entryTypes:['longtask']});
 jumpTo(400,.2);await wait(1500);if(!has('blank'))setMode('blank');await wait(1500);
 const scr=async(nm,step,n,gap)=>{await wait(800);lt.length=0;const fr=[];let last=performance.now(),run=true;const L=()=>{const q=performance.now();fr.push(q-last);last=q;if(run)requestAnimationFrame(L)};requestAnimationFrame(L);
  for(let k=0;k<n;k++){v.scrollTop+=step;await wait(gap)}await wait(700);run=false;fr.sort((a,b)=>a-b);R[nm]={중간:+fr[fr.length>>1].toFixed(0),p95:+fr[Math.floor(fr.length*.95)].toFixed(0),최대:+fr[fr.length-1].toFixed(0),긴작업합:Math.round(lt.reduce((a,b)=>a+b,0))}};
 await scr('천천히 스크롤',90,80,33);await scr('빨리 스크롤',700,50,33);
 await T('쪽 이동',i=>jumpTo(100+i*150,.3));
 await T('쪽 하나 다시 그리기',i=>renderPage(visiblePages()[0]));
 await T('빈칸 열기',i=>{const e=document.elementsFromPoint?[...document.querySelectorAll('.bl:not(.open)')].find(e=>{const r=e.getBoundingClientRect();return r.top>100&&r.bottom<innerHeight}):0;if(e)e.click()});
 await T('빈칸 켜고 끄기',()=>setMode('blank'));if(!has('blank'))setMode('blank');
 await T('저장',()=>saveU());
 await T('빈칸 전체 열기',()=>$('#reHide').click());
 await T('목차 다시 그리기',()=>renderTree());
 await T('화면 전체 다시 그리기',()=>renderAll());
 await T('확대',i=>$(i%2?'#zOut':'#zIn').click());
 await T('검색',i=>{const q=$('#q');q.value=['호손','리더십','동기','권력','문화'][i];q.dispatchEvent(new Event('input',{bubbles:true}))});
 $('#q').value='';$('#q').dispatchEvent(new Event('input',{bubbles:true}));return R}"""
async def main():
    shutil.rmtree(PR,ignore_errors=True); shutil.copytree(SRC,PR,ignore=shutil.ignore_patterns('Singleton*'))
    async with async_playwright() as p:
        ctx=await p.chromium.launch_persistent_context(PR,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],viewport={'width':1280,'height':800},service_workers='allow')
        q=await ctx.new_page(); er=[]; q.on('pageerror',lambda e:er.append(str(e)))
        rd="typeof PG!=='undefined'&&PG.length>300&&document.querySelectorAll('#tree .node').length>100"
        await q.goto(B+'app.html'); await q.wait_for_function(rd); await q.wait_for_timeout(4000)
        await q.goto(B+'app.html'); await q.wait_for_function(rd); await q.wait_for_timeout(3000)
        print('판',await q.evaluate("caches.keys()"),'시험 빈칸',await q.evaluate(SEED)); await q.wait_for_timeout(3000)
        cdp=await ctx.new_cdp_session(q); await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
        bt=[]
        for _ in range(3):
            await q.goto(B+'app.html'); await q.wait_for_function(rd,timeout=120000,polling=50); bt.append(round(await q.evaluate("performance.now()"))); await q.wait_for_timeout(2500)
        print('앱 열기',bt); r=await q.evaluate(M)
        for k,v in r.items(): print(k,json.dumps(v,ensure_ascii=False))
        print('메모리MB',await q.evaluate("Math.round(performance.memory.usedJSHeapSize/1e6)"),'오류',er); await ctx.close()
asyncio.run(main())
