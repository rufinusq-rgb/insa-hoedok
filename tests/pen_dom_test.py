"""펜·메모·접기·먼 쪽 붙였다 떼기 시험. 사용: python3 tests/pen_dom_test.py [추가 파일까지 넣은 크롬 프로필]"""
import asyncio,sys,shutil
from playwright.async_api import async_playwright
SRC=sys.argv[1] if len(sys.argv)>1 else '/tmp/prof_up'; PR='/tmp/prof_ipd'; ok=True
def chk(n,c,x=''):
    global ok; ok&=bool(c); print('통과' if c else '★실패',n,x)
INK="(i)=>{const c=PG[i].canvas;if(!c||!c.width)return 0;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let k=3;k<d.length;k+=4)if(d[k]>40)n++;return n}"
async def main():
    shutil.rmtree(PR,ignore_errors=True); shutil.copytree(SRC,PR,ignore=shutil.ignore_patterns('Singleton*'))
    async with async_playwright() as p:
        ctx=await p.chromium.launch_persistent_context(PR,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],viewport={'width':1280,'height':800})
        q=await ctx.new_page(); er=[]; q.on('pageerror',lambda e:er.append(str(e)))
        for _ in range(2): await q.goto('http://localhost:8767/insa-hoedok/app.html'); await q.wait_for_timeout(4500)
        chk('새 판',await q.evaluate("typeof attach==='function'"))
        await q.evaluate("jumpTo(400,.1)"); await q.wait_for_timeout(1500); await q.evaluate("has('pen')||setMode('pen')"); await q.wait_for_timeout(500)
        i=await q.evaluate("+document.elementFromPoint(500,420).closest('.page').dataset.i"); chk('필기 없는 쪽엔 그림판 없음',await q.evaluate("document.querySelectorAll('.ov canvas').length")==0)
        async def draw(y):
            await q.mouse.move(430,y); await q.mouse.down(); mid=0
            for k in range(30): await q.mouse.move(430+k*7,y+(k%5)*4)
            mid=await q.evaluate(INK,i); await q.mouse.up(); await q.wait_for_timeout(150); return mid,await q.evaluate(INK,i)
        a=await draw(400); chk('긋는 중에도 보이고 뗀 뒤와 같음',a[0]>200 and abs(a[0]-a[1])<a[1]*.12,a)
        b=await draw(460); chk('두 번째 획이 더해짐',b[1]>a[1]*1.6,b)
        await q.evaluate("undoPen()"); c=await q.evaluate(INK,i); chk('되돌리기',abs(c-a[1])<5,c)
        # 남기는 필기
        await q.evaluate("PENKEEP=true"); d=await draw(520); await q.wait_for_timeout(1200); chk('저장되는 필기',await q.evaluate(f"NOTES['p'+sk({i})].strokes.length")==1)
        await q.screenshot(path='/tmp/pd1.png')
        await q.evaluate("jumpTo(700,0)"); await q.wait_for_timeout(1500); chk('멀리 가면 떼어짐',await q.evaluate(f"[PG[{i}].on,!!PG[{i}].canvas,document.querySelectorAll('.page img').length]"),await q.evaluate("document.querySelectorAll('.page img').length"))
        chk('떼어진 상태',await q.evaluate(f"!PG[{i}].on&&!PG[{i}].canvas&&PG[{i}].dirty"))
        await q.evaluate("jumpTo(400,.1)"); await q.wait_for_timeout(1500); e=await q.evaluate(INK,i); chk('돌아오면 필기 그대로',abs(e-d[1])<30,(d[1],e))
        await q.evaluate("$('#zIn').click()"); await q.wait_for_timeout(500); chk('확대해도 필기 있음',await q.evaluate(INK,i)>e); await q.evaluate("$('#zOut').click()"); await q.wait_for_timeout(300)
        n0=await q.evaluate("document.querySelectorAll('.page .band').length"); await q.evaluate("jumpTo(100,0)"); await q.wait_for_timeout(1200); await q.evaluate("jumpTo(400,.1)"); await q.wait_for_timeout(1500); chk('다녀와도 띠 수 같음',n0==await q.evaluate("document.querySelectorAll('.page .band').length"),n0)
        # 지우개
        await q.evaluate("pen.er=true"); await q.mouse.move(500,500); await q.mouse.down(); 
        for k in range(20): await q.mouse.move(500,500+k*3)
        await q.mouse.up(); await q.evaluate("pen.er=false"); chk('지우개',await q.evaluate(f"NOTES['p'+sk({i})].strokes.length")==0)
        # 메모를 쓰는 중에 멀리 넘겨도 글이 남는다
        await q.evaluate(f"addMemo({i},.3,.3)"); await q.wait_for_timeout(300); await q.keyboard.type('쓰는 중'); await q.evaluate("document.querySelector('#viewer').scrollTop+=20000"); await q.wait_for_timeout(1200); await q.keyboard.type(' 계속'); await q.wait_for_timeout(1000)
        chk('메모 쓰다 넘겨도 이어짐',await q.evaluate(f"NOTES['p'+sk({i})].memos[0].t")=='쓰는 중 계속')
        # 접기
        r=await q.evaluate("""()=>{const row=[...document.querySelectorAll('#tree .node[data-lv="2"]')][3];const k=row.nextElementSibling;row.querySelector('.tw').click();const a=k.hidden&&row.querySelector('.tw').textContent;setSide('sc');setSide('toc');renderTree();const b=document.contains(k)&&k.hidden;row.querySelector('.tw').click();return [a,b,k.hidden,row.querySelector('.tw').textContent]}"""); chk('목차 접기·탭 바꿔도 유지·펼치기',r==['▶',True,False,'▼'],r)
        for k in (3,1,10,5):
            await q.click(f'#tree .pjump button >> text=/^{k}$/'); await q.wait_for_timeout(1500)
            t=await q.evaluate(f"(()=>{{const T=$('#tree').getBoundingClientRect();return Math.round([...document.querySelectorAll('#tree .node[data-lv=\"0\"]')].find(e=>e.textContent.includes('제{k}편')).getBoundingClientRect().top-T.top)}})()"); chk(f'편 {k} 버튼',abs(t-34)<12,t)
        # 글자 위치: 누르자마자 지금 편에서 빈칸 만들기
        await q.evaluate("jumpTo(700,.1)"); await q.wait_for_timeout(1200); await q.click('#mkBtn'); await q.wait_for_timeout(900); chk('지금 보는 편 글자 위치 먼저',await q.evaluate("!!WORDS[700]"))
        chk('오류 없음',not er,er); print('모두 통과' if ok else '★실패 있음'); await ctx.close()
asyncio.run(main())
