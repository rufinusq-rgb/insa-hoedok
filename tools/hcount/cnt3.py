import json,re
exec(open('cnt2.py').read().split('BODY=')[0])
def tree(hs):
    root={'kids':[],'lv':-1,'ans':False,'h':None};st=[root];ans=False;bst=None
    def cont(n,h,k,v):
        bk=[c for c in n['kids'] if c['ans']==n['ans']]
        return bk and bk[-1]['lv']==h['lv'] and num(bk[-1]['h']['t'])==(k,v-1)
    for h in hs:
        k,v=num(h['t'])
        if h.get('exq') or (not ans and k=='r' and v==1 and h['lv']==3):
            if not ans: bst=list(st)
            else:
                while len(st)>1 and st[-1]['ans']:st.pop()
            ans=True
        elif ans:
            end=h['lv']<=2
            if not end and k and not any(n['ans'] and cont(n,h,k,v) for n in st):
                end=any(cont(n,h,k,v) for n in bst)
            if end:
                ans=False;st=list(bst)
        n={'h':h,'kids':[],'lv':h['lv'],'ans':ans}
        while len(st)>1 and st[-1]['lv']>=h['lv']:st.pop()
        st[-1]['kids'].append(n);st.append(n)
    return root
def counts(hs):
    root=tree(hs);out={};notes=[];info={}
    def walk(n):
        ks=n['kids']
        if ks and n.get('h') and n['h']['lv']>=2:
            sel=[k for k in ks if k['ans']==n['ans']] if not n['ans'] else ks
            if not sel: sel=ks
            ns=[num(k['h']['t']) for k in sel]
            run=[];bad=None
            if sel and ns[0][0]:
                k0=ns[0][0]
                for (a,b),k in zip(ns,sel):
                    if a==k0:
                        if b!=len(run)+1: bad=(a,b,k['h']['t'][:10]);break
                        run.append(k)
                    elif a is None and run: run.append(k)
                    else: bad=(a,b,k['h']['t'][:10]);break
                while run and num(run[-1]['h']['t'])[0] is None: run.pop()
                if not bad and ns[0][1]==1 and len(run)>=2: out[n['h']['id']]=len(run);info[n['h']['id']]=(n,run,k0)
                elif bad or ns[0][1]!=1: notes.append((n['h'],[k['h']['t'][:12] for k in sel][:10],bad))
        for k in ks:walk(k)
    for k in root['kids']:walk(k)
    return out,notes,info,root
if __name__=='__main__':
  ALL={};INFO={}
  for r,f in SRC.items():
    X=json.load(open(f));hs=sorted(X['heads'],key=lambda h:(h['p'],h['y']))
    rk=f'r{r:02d}'
    for fx in HF:
        if fx['rk']==rk:
            for h in hs:
                if h['id']==fx['id'] and h['t']==fx['old']:h['t']=fx['t']
    mark_exq(X,hs)
    c,notes,info,root=counts(hs);ALL[rk]=c
    for h,ks,b in notes:print(rk,h['p'],h['t'][:25],'->',ks,b)
  print({k:len(v) for k,v in ALL.items()},sum(len(v) for v in ALL.values()))
  json.dump(ALL,open('py_counts.json','w'))
