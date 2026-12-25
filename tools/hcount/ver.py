import json,re
exec(open('cnt3.py').read().split("if __name__")[0])
CIRC='①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳';ROMS='ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ'
def tok(k,n):
    return {'p':[f'({n})'],'b':[f'{n})'],'d':[f'{n}.',f'{n},'],'c':[CIRC[n-1]] if n<=20 else [],'r':[ROMS[n-1]] if n<=10 else [],'j':[f'제{n}장']}[k]
hits=0
for r,f in SRC.items():
    X=json.load(open(f));hs=sorted(X['heads'],key=lambda h:(h['p'],h['y']));rk=f'r{r:02d}'
    for fx in HF:
        if fx['rk']==rk:
            for h in hs:
                if h['id']==fx['id'] and h['t']==fx['old']:h['t']=fx['t']
    mark_exq(X,hs);c,notes,info,root=counts(hs)
    order={h['id']:i for i,h in enumerate(hs)}
    lines=sorted(X['search'],key=lambda s:(s[0],s[2]))
    for hid,(n,run,k0) in info.items():
        last=run[-1]['h'];i=order[last['id']]
        end=next((h for h in hs[i+1:] if h['lv']<=n['h']['lv']),None)
        P0,Y0=last['p'],last['y'];P1,Y1=(end['p'],end['y']) if end else (9999,0)
        nxt=tok(k0,len(run)+1)
        for s in lines:
            if (s[0],s[2])<=(P0,Y0+0.005) or (s[0],s[2])>=(P1,Y1-0.002):continue
            t=str(s[5]).replace(' ','')
            if any(t.startswith(x) for x in nxt) and s[1]<0.35:
                hits+=1;print(rk,'p',n['h']['p'],n['h']['t'][:22],'n=',len(run),'| 후보 p',s[0],round(s[1],3),t[:30])
print('hits',hits)
