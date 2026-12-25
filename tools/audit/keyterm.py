import json,re,collections
exec(open('ocrq.py').read().split("txt=")[0])
HF={(f['rk'],f['id']):f['t'] for f in json.load(open('/home/claude/work/gz/headfix.json'))}
terms=collections.Counter()
for k in range(1,12):
    rk=f'r{k:02d}';X=json.load(open(f'/home/claude/dl/{rk}/data/{rk}.json' if k<=5 else f'/home/claude/work/{rk}/pkg/data/{rk}.json'))
    for h in X['heads']:
        t=HF.get((rk,h['id']),h['t'])
        for w in re.findall(r'[가-힣]{3,8}',t): terms[w]+=1
    for g in X.get('scholars',[]):
        for it in g['items']:
            for w in re.findall(r'[가-힣]{2,8}',it.get('n','')+' '+it.get('t','')): terms[w]+=1
txt='\n'.join(t.replace(' ','') for _,_,t in L)
def dec(c):
    o=ord(c)-0xAC00;return (o//588,(o%588)//28,o%28)
cnt={}
found=[]
for K in terms:
    if K not in cnt: cnt[K]=txt.count(K)
for K in list(terms):
    if cnt[K]<3: continue
    for i in range(len(K)):
        pat=re.escape(K[:i])+'([가-힣])'+re.escape(K[i+1:])
        for m in re.finditer(pat,txt):
            c=m.group(1)
            if c==K[i]: continue
            v=m.group(0)
            if sum(x!=y for x,y in zip(dec(c),dec(K[i])))!=1: continue
            vc=txt.count(v)
            if vc<=2 and vc*5<cnt[K]: found.append((v,vc,K,cnt[K]))
found=sorted(set(found),key=lambda x:-x[3])
json.dump(found,open("keyterm.json","w"),ensure_ascii=False);print(len(found))
for f in found: print(f)
json.dump(found,open('keyterm.json','w'),ensure_ascii=False)
