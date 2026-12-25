import json,re
exec(open('cnt.py').read().split('def counts')[0])
def mark_exq(X,hs):
    for h in hs:h.pop('exq',None)
    for q in X['search']:
        t=str(q[5]);ex=t.startswith('예시문제')
        if not(ex or t.startswith('기출문제[')):continue
        h=next((h for h in hs if h['p']>q[0] or (h['p']==q[0] and h['y']>q[2])),None)
        if h and h['lv']>=3 and h['p']<=q[0]+1 and re.match(r'^(Ⅰ|I\s*\.|1\s*\.|①)' if ex else r'^(Ⅰ|I\s*\.)',h['t']) and 'exq' not in h:
            h['exq']=1
BODY={'d':3,'p':4,'b':5,'c':6}
def tree(hs):
    root={'kids':[],'lv':-1,'ans':False};st=[root];ans=False;rom=False
    for h in hs:
        k,_=num(h['t'])
        if h.get('exq'):ans=True;rom=(k=='r')
        elif ans and (h['lv']<=2 or (rom and k in BODY and BODY[k]==h['lv'])):
            ans=False
            while len(st)>1 and st[-1]['ans']:st.pop()
        n={'h':h,'kids':[],'lv':h['lv'],'ans':ans}
        while len(st)>1 and st[-1]['lv']>=h['lv']:st.pop()
        st[-1]['kids'].append(n);st.append(n)
    return root
def counts(hs):
    root=tree(hs);out={};notes=[]
    def walk(n):
        ks=n['kids']
        if ks and n.get('h') and n['h']['lv']>=2:
            ns=[num(k['h']['t']) for k in ks]
            k0=ns[0][0]
            run=[];bad=None;skip=False
            if k0:
              for (a,b),k in zip(ns,ks):
                if k['h'].get('exq') and run and not (a==k0 and b==len(run)+1): skip=True;continue
                if skip:
                    if a==k0 and b==len(run)+1: skip=False
                    else: continue
                if a==k0:
                    if b!=len(run)+1:
                        bad=(a,b);break
                    run.append(k)
                elif a is None and run: run.append(k)
                elif a: bad=(a,b);break
              while run and num(run[-1]['h']['t'])[0] is None: run.pop()
              if not bad and run and ns[0][1]==1 and len(run)>=2: out[n['h']['id']]=len(run)
              else: notes.append((n['h'],[k['h']['t'][:12] for k in ks],bad))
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
    mark_exq(X,hs)
    c,notes=counts(hs);ALL[rk]=c
    for h,ks,b in notes:print(rk,h['p'],h['t'][:25],'->',ks[:12],b)
print({k:len(v) for k,v in ALL.items()},sum(len(v) for v in ALL.values()))
json.dump(ALL,open('py_counts.json','w'))
