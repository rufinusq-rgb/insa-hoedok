import json,re
SRC={1:'/home/claude/dl/r01/data/r01.json'}
for i in range(2,6):SRC[i]=f'/home/claude/dl/r0{i}/data/r0{i}.json'
for i in range(6,12):SRC[i]=f'/home/claude/work/r{i:02d}/pkg/data/r{i:02d}.json'
HF=json.load(open('/home/claude/work/gz/headfix.json'))
CIRC='①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'; ROM='ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ'
def num(t):
    t=t.strip()
    m=re.match(r'^\((\d+)\)',t)
    if m:return('p',int(m.group(1)))
    m=re.match(r'^(\d+)\)',t)
    if m:return('b',int(m.group(1)))
    m=re.match(r'^(\d+)\s*[\.,]',t)
    if m:return('d',int(m.group(1)))
    if t and t[0] in CIRC:return('c',CIRC.index(t[0])+1)
    if t and t[0] in ROM:return('r',ROM.index(t[0])+1)
    m=re.match(r'^(VIII|VII|VI|IV|IX|III|II|V|X|I)\s*[\.,]',t)
    if m:return('r',['I','II','III','IV','V','VI','VII','VIII','IX','X'].index(m.group(1))+1)
    m=re.match(r'^제\s*(\d+)\s*장',t)
    if m:return('j',int(m.group(1)))
    return(None,None)
def counts(hs):
    root={'kids':[],'lv':-1};st=[root]
    for h in hs:
        n={'h':h,'kids':[],'lv':h['lv']}
        while len(st)>1 and st[-1]['lv']>=h['lv']:st.pop()
        st[-1]['kids'].append(n);st.append(n)
    out={};notes=[]
    def walk(n):
        ks=n['kids']
        if ks and n.get('h') and n['h']['lv']>=2:
            ns=[num(k['h']['t']) for k in ks]
            k0=next((a for a,b in ns if a),None)
            if k0:
                run=[];ok=True
                for (a,b),k in zip(ns,ks):
                    if a==k0:
                        if b!=len(run)+1:
                            if b==1 and run: break   # 새 답안 등 다시 1부터 → 앞 묶음까지만
                            ok=False;break
                        run.append(k)
                    elif a is None and run: run.append(k)   # 번호를 OCR이 놓친 제목
                # 끝의 번호 없는 제목은 빼기
                while run and num(run[-1]['h']['t'])[0] is None: run.pop()
                first=num(ks[0]['h']['t']) if True else None
                if ok and run and num(run[0]['h']['t'])[1]==1 and len(run)>=2:
                    out[n['h']['id']]=len(run)
                elif not ok or (run and num(run[0]['h']['t'])[1]!=1):
                    notes.append((n['h'],[k['h']['t'][:12] for k in ks]))
        for k in ks:walk(k)
    for k in root['kids']:walk(k)
    return out,notes
ALL={}
for r,f in SRC.items():
    X=json.load(open(f));hs=sorted(X['heads'],key=lambda h:(h['p'],h['y']))
    rk=f'r{r:02d}'
    for fx in HF:
        if fx['rk']==rk:
            for h in hs:
                if h['id']==fx['id'] and h['t']==fx['old']:h['t']=fx['t']
    c,notes=counts(hs);ALL[rk]=(hs,c)
    for h,ks in notes:print(rk,h['p'],h['t'][:25],'->',ks)
print({k:len(v[1]) for k,v in ALL.items()})
json.dump({k:v[1] for k,v in ALL.items()},open('py_counts.json','w'))
