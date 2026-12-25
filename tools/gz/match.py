import re
def norm(s): return re.sub(r"[\s\(\)\[\]\.,:·‧\-–“”\"'?/=~※<>〈〉①-⑳]",'',s).lower()
GEN=set(['개념','중요성','목적','평가','활용','전략','유형','원인','결과','관리','내용','이론','예','효과'])
SYN={'개념':['의의','정의'],'중요성':['필요성'],'목적':['목표']}
ROM=re.compile(r'^[ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩIV]+\.')
def mark_ans(heads,search):
    hs=sorted(range(len(heads)),key=lambda i:(heads[i]['p'],heads[i]['y']))
    exq=set()
    for q in search:
        t=str(q[5]); ex=t.startswith('예시문제')
        if not (ex or t.startswith('기출문제[')): continue
        j=next((i for i in hs if heads[i]['p']>q[0] or (heads[i]['p']==q[0] and heads[i]['y']>q[2])),None)
        if j is None: continue
        h=heads[j]
        if h['lv']>=3 and h['p']<=q[0]+1 and re.match(r'^(Ⅰ|I\s*\.|1\s*\.|①)' if ex else r'^(Ⅰ|I\s*\.)',h['t']): exq.add(j)
    ans=[False]*len(heads); on=False; rom=False
    for i,h in enumerate(heads):
        if i in exq: on=True; rom=not re.match(r'^\d',h['t'])
        elif h['lv']<=2 or (on and rom and h['lv']==3 and re.match(r'^\d+\s*\.',h['t'])): on=False
        ans[i]=on
    return ans
def match(heads,ch,kw,ansv=None,q=None,search=None):
    if q: kw=q
    st=next((i for i,h in enumerate(heads) if h['lv']==2 and re.match(r'^제\s*%d\s*장'%ch,h['t'])),None)
    if st is None: return None,'nochap'
    en=next((i for i in range(st+1,len(heads)) if heads[i]['lv']<=2),len(heads))
    k=re.sub(r'^(\(\d+\)|\d+\.|-|※[^:]*:)\s*','',kw).strip()
    nk=norm(k); nk2=norm(re.sub(r'\([^)]*\)','',k)); syn=[nk]+[norm(x) for x in SYN.get(nk,[])]
    ws=re.findall(r'[가-힣]{2,}|[A-Za-z]{2,}',re.sub(r'\([^)]*\)','',k))
    best=None; ans=False
    for i in range(st+1,en):
        h=heads[i]
        ans=ansv[i] if ansv else False
        nh=norm(h['t'])
        if any(x and x in nh for x in syn): sc=300
        elif len(nk2)>=2 and nk2 in nh: sc=200
        elif ws:
            f=sum(1 for w in ws if w.lower() in nh)/len(ws); sc=100+100*f if f>=0.6 else -1
        else: sc=-1
        if sc<0: continue
        if not ans: sc+=1000
        sc+=10-h['lv']
        if best is None or sc>best[0]: best=(sc,i)
    if best and (best[0]>=1000 or nk not in GEN): return best[1],'ok' if best[0]>=1000 else 'ans'
    p0=heads[st]['p']; p1=heads[en]['p'] if en<len(heads) else 10**9
    keys=[x for x in (nk,nk2) if x and len(x)>=2]
    for q_ in (search or []):
        if q_[0]<p0 or q_[0]>p1 or (q_[0]==p0 and q_[2]<heads[st]['y']): continue
        t=norm(q_[5])
        if keys and any(x in t for x in keys): return st,'line:%d'%q_[0]
    return st,'chap'
