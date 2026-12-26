"""옛 판 → 새 판 → 옛 판으로 바꿔 가며 기록과 화면이 그대로인지 대조한다.
사용: python3 tests/upgrade_test.py <옛 저장소 폴더> <새 저장소 폴더> <서버가 보여 주는 폴더> <주소> <묶음 zip 폴더> <기록_최신.json>"""
import asyncio,sys,shutil,glob,json,os,hashlib
from playwright.async_api import async_playwright
OLD,NEW,SRV,B,Z,REC=sys.argv[1:7]; PR='/tmp/prof_up'; ok=True
def chk(n,c,x=''):
    global ok; ok&=bool(c); print('통과' if c else '★실패',n,x)
def put(src):
    for f in ('app.html','sw.js','index.html'): shutil.copy(f'{src}/{f}',f'{SRV}/{f}')
    shutil.copytree(f'{src}/js',f'{SRV}/js',dirs_exist_ok=True)
DUMP="""async()=>{await Promise.all(Object.keys(Store.q).filter(k=>!k.startsWith('_t')).map(k=>Store.flush(k)));const all=await INSA.Local.all();const docs={};for(const k of Object.keys(all).sort())docs[k]=all[k].v;
 const ls={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k.startsWith('insa:'))ls[k]=localStorage.getItem(k)}
 return {U:JSON.parse(JSON.stringify(U)),NOTES:JSON.parse(JSON.stringify(NOTES)),docs,mirror:ls['insa:mineMirror']?JSON.parse(ls['insa:mineMirror']):null}}"""
VIEW="""async(modes)=>{ON.clear();for(const m of modes)setMode(m);const out=[];for(let i=0;i<D.pages.length;i++){renderPage(i);out.push([...PG[i].ov.children].filter(c=>c.tagName!=='CANVAS'&&!c.classList.contains('pz')).map(c=>c.outerHTML).join('\\n'))}return out}"""
TREE="()=>[...document.querySelectorAll('#tree .node')].map(n=>[n.dataset.hid,n.dataset.lv,n.textContent].join('|'))"
strip=lambda d:{k:v for k,v in d.items() if k!='t'} if isinstance(d,dict) else d
def same(a,b):
    r=[]
    for k in ('U','NOTES'):
        if a[k]!=b[k]: r.append((k,[x for x in set(a[k])|set(b[k]) if a[k].get(x)!=b[k].get(x)]))
    for k in set(a['docs'])|set(b['docs']):
        if '/backup/' in k and k not in a['docs']: continue
        if strip(a['docs'].get(k))!=strip(b['docs'].get(k)): r.append(k)
    if strip(a['mirror'])!=strip(b['mirror']): r.append('mirror')
    return r
async def main():
    shutil.rmtree(PR,ignore_errors=True); put(OLD)
    async with async_playwright() as p:
        ctx=await p.chromium.launch_persistent_context(PR,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],viewport={'width':1280,'height':800})
        er=[]
        async def openapp(n=2):
            q=await ctx.new_page(); q.on('pageerror',lambda e:er.append(str(e))); q.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
            for _ in range(n): await q.goto(B+'app.html'); await q.wait_for_function("typeof PG!=='undefined'&&PG.length>300&&document.querySelectorAll('#tree .node').length>100"); await q.wait_for_timeout(4000)
            return q
        q=await ctx.new_page(); q.on('dialog',lambda d:asyncio.ensure_future(d.accept())); await q.goto(B+'index.html#stay'); await q.wait_for_timeout(800)
        zs=sorted(glob.glob(Z+'/r*.zip'))+sorted(x for x in glob.glob(Z+'/*.zip') if not os.path.basename(x).startswith('r'))
        for k,z in enumerate(zs):
            await q.set_input_files('#zipIn',z); await q.wait_for_function(f"(document.querySelector('#log').textContent.match(/완료/g)||[]).length>={k+1}",timeout=90000); await q.wait_for_timeout(400)
        rec=json.load(open(REC)); await q.evaluate("async docs=>{for(const [k,r] of Object.entries(docs))await INSA.Local.put(k,r)}",rec['docs']); await q.close()
        raw=[r['v'] for k,r in rec['docs'].items() if k.endswith('/r01')][0]
        q=await openapp(); chk('옛 판으로 시작',await q.evaluate("typeof attach")=='undefined'); a=await q.evaluate(DUMP)
        chk('실제 기록이 열림',{k:len(v) for k,v in a['U']['add'].items()}=={**{k:len(v) for k,v in raw['add'].items()}},{k:len(v) for k,v in a['U']['add'].items() if v}); print('  쪽',await q.evaluate("D.pages.length"),'목차',await q.evaluate("heads().length"))
        va=await q.evaluate(VIEW,['blank','quiz']); vr=await q.evaluate(VIEW,['recall','blank']); ta=await q.evaluate(TREE); an=await q.evaluate("[answerBlocks().length,JSON.stringify(answerBlocks().map(b=>[b.h.id,b.rows.length]))]"); await q.close()
        put(NEW); q=await openapp(); chk('새 판으로 바뀜',await q.evaluate("typeof attach")=='function'); b=await q.evaluate(DUMP); d=same(a,b); chk('새 판에서 기록 전체가 같음(빈칸·두문자·펜·메모·보관본)',not d,d)
        vb=await q.evaluate(VIEW,['blank','quiz']); bad=[i for i in range(len(va)) if va[i]!=vb[i]]; chk(f'모든 쪽 표시가 옛 판과 같음(빈칸·두문자 화면 {len(va)}쪽, 표시 {sum(x.count(chr(10))+1 for x in va if x)}개)',len(va)==len(vb) and not bad,bad[:5])
        vb=await q.evaluate(VIEW,['recall','blank']); bad=[i for i in range(len(vr)) if vr[i]!=vb[i]]; chk('모든 쪽 표시가 옛 판과 같음(목차 가리기 화면)',not bad,bad[:5])
        chk('목차 줄이 옛 판과 같음',ta==await q.evaluate(TREE),len(ta)); chk('답안 연습 묶음이 같음',an==await q.evaluate("[answerBlocks().length,JSON.stringify(answerBlocks().map(b=>[b.h.id,b.rows.length]))]"),an[0])
        # 새 판에서 거칠게 쓰기: 이동 100번·확대·탭 바꾸기 뒤에도 기록이 그대로인가
        await q.evaluate("""async()=>{ON.clear();for(const m of ['blank','quiz','pen'])setMode(m);const v=$('#viewer');for(let k=0;k<100;k++){v.scrollTop=Math.random()*v.scrollHeight;await new Promise(r=>setTimeout(r,60))}for(const s of ['dm','st','sc','gz','an','toc'])setSide(s);for(let k=0;k<4;k++){$('#zIn').click();$('#zOut').click()}jumpTo(20,0)}"""); await q.wait_for_timeout(2500)
        c=await q.evaluate(DUMP); d=same(a,c); d=[x for x in d if not(isinstance(x,tuple) and set(x[1])<={'zoom'})]; chk('이동·확대·탭 100여 번 뒤에도 같음',not d,d)
        # 펜 필기 쪽이 실제로 그려지는가
        r=await q.evaluate("""async()=>{const out=[];for(let i=0;i<D.pages.length;i++){const N=NOTES['p'+sk(i)];if(!N||!N.strokes.length)continue;jumpTo(i,0);await new Promise(r=>setTimeout(r,900));const c=PG[i].canvas;const d=c&&c.width?c.getContext('2d').getImageData(0,0,c.width,c.height).data:[];let n=0;for(let k=3;k<d.length;k+=4)if(d[k]>20)n++;out.push([sk(i),N.strokes.length,n])}return out}"""); chk('저장된 펜 필기가 보임',len(r)==3 and all(x[2]>100 for x in r),r)
        # 새 판에서 만든 빈칸을 옛 판이 읽는가 + 갑자기 꺼짐
        await q.evaluate("""()=>{Store.flush=async()=>{};U.add.blanks.push({...U.add.blanks[0],id:'m-new1'});saveU()}"""); await q.wait_for_timeout(300); await q.close(run_before_unload=False)
        q=await openapp(1); e=await q.evaluate("[U.add.blanks.length,U.add.blanks.some(b=>b.id==='m-new1')]"); chk('새 판에서 만들고 갑자기 꺼져도 남음',e==[len(a['U']['add']['blanks'])+1,True],e); await q.wait_for_timeout(1500); f=await q.evaluate(DUMP); await q.close()
        put(OLD); q=await openapp(); chk('옛 판으로 되돌림',await q.evaluate("typeof attach")=='undefined'); g=await q.evaluate(DUMP); d=same(f,g); chk('되돌려도 기록이 같음',not d,d)
        chk('화면 오류 없음',not er,er[:3]); print('모두 통과' if ok else '★실패 있음'); await ctx.close(); put(NEW)
asyncio.run(main())
