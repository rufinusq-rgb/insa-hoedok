import asyncio,random
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        ctx=await p.chromium.launch_persistent_context('/tmp/prof_ipd',executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],viewport={'width':1280,'height':800})
        q=await ctx.new_page(); er=[]; q.on('pageerror',lambda e:er.append(str(e)))
        for _ in range(2): await q.goto('http://localhost:8767/insa-hoedok/app.html'); await q.wait_for_timeout(4500)
        cdp=await ctx.new_cdp_session(q)
        for rate in (1,6):
            await cdp.send('Emulation.setCPUThrottlingRate',{'rate':rate})
            r=await q.evaluate("""async()=>{const v=$('#viewer');has('blank')||setMode('blank');let bad=[],late=0,n=0;const need=i=>onPage('blanks',i).reduce((s,b)=>s+b.r.length,0);
             for(let k=0;k<160;k++){const a=Math.random()*PG.length|0,b=Math.random()<.4?Math.min(PG.length-1,a+(Math.random()*30|0)):Math.random()*PG.length|0;for(const t of [a,b,a]){v.scrollTop=PG[t].box.offsetTop;await new Promise(r=>setTimeout(r,[0,16,60,130,200][Math.random()*5|0]))}
              const ok=()=>visiblePages().every(i=>PG[i].on&&!PG[i].dirty&&PG[i].ov.querySelectorAll('.bl').length>=need(i)&&PG[i].ov.querySelectorAll('.band').length>=onPage('heads',i).filter(h=>h.lv>=3&&h.w).length);
              n++;await new Promise(r=>setTimeout(r,150));if(!ok())late++;await new Promise(r=>setTimeout(r,350));if(!ok())bad.push([a,visiblePages()])}
             return {번:n,늦음:late,빈쪽:bad.length,bad:bad.slice(0,3),붙은그림:document.querySelectorAll('.page img').length}}"""); print('느리게',rate,r)
        print(er); await ctx.close()
asyncio.run(main())
