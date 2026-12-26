import json,re,pickle
D='/home/claude/dm/data/'
RK=[f'r{k:02d}' for k in range(1,12)]
def norm(s):return re.sub(r'[\s·ㆍ‧\-–,./()\[\]〈〉<>“”"\'?:;~※①-⑳]','',s).lower()
L=[]  # lines
for rk in RK:
    d=json.load(open(D+rk+'.json'))
    try:W=json.load(open(D+rk+'_words.json'))
    except: W={}
    for s in d['search']:
        p,x,y,w,h,t=s[:6]
        ws=[q for q in W.get(str(p),[]) if x-.003<=q[0]+q[2]/2<=x+w+.003 and y-.003<=q[1]+q[3]/2<=y+h+.003]
        ws.sort(key=lambda q:q[0])
        n=sum(len(q[5])-1 for q in ws)
        cb=None
        if ws and n==len(t):
            cb=[]
            for q in ws:
                c=q[5]
                for j in range(len(c)-1):cb.append((c[j],c[j+1],q[1],q[3]))
        L.append(dict(rk=rk,p=p,x=x,y=y,w=w,h=h,t=t,cb=cb))
pickle.dump(L,open('/home/claude/dmtool/L.pkl','wb'))
print(len(L),sum(1 for l in L if l['cb'])/len(L))
