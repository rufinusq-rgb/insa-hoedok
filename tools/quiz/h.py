import json,re,sys
F={'r01':None,'r02':None,'r03':None,'r04':None,'r05':None,'r06':267,'r07':364,'r08':423,'r09':516,'r10':615,'r11':647}
_C={}
def data(rk):
    if rk in _C: return _C[rk]
    p=f'/home/claude/dl/{rk}/data/{rk}.json' if int(rk[1:])<=5 else f'/home/claude/work/{rk}/pkg/data/{rk}.json'
    R=json.load(open(p)); _C[rk]=R; return R
def lab(rk,p): return data(rk)['pages'][p]['label']
def fnd(rk,pat,lo=None,hi=None,n=30):
    R=data(rk); out=0
    for s in R['search']:
        L=lab(rk,s[0])
        if lo and L.isdigit() and int(L)<lo: continue
        if hi and L.isdigit() and int(L)>hi: continue
        if re.search(pat,s[5]): print(f'  {rk} {L} y{s[2]:.3f} {s[5][:70]}'); out+=1
        if out>=n: break
def page(rk,L):
    R=data(rk)
    for s in R['search']:
        if lab(rk,s[0])==str(L): print(f'  y{s[2]:.3f} x{s[1]:.2f} {s[5]}')
if __name__=='__main__':
    rk=sys.argv[1]; 
    if sys.argv[2]=='page': page(rk,sys.argv[3])
    else: fnd(rk,sys.argv[2],*(int(x) for x in sys.argv[3:5]))
