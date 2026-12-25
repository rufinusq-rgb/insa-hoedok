import json,re,collections
exec(open('ocrq.py').read().split("txt=")[0])
txt='\n'.join(t.replace(' ','') for _,_,t in L)
HF={(f['rk'],f['id']):f['t'] for f in json.load(open('/home/claude/work/gz/headfix.json'))}
def dec(c):
    o=ord(c)-0xAC00;return (o//588,(o%588)//28,o%28)
words=collections.Counter(re.findall(r'[가-힣]{2,}',' '.join(t for _,_,t in L)))
out=[]
for k in range(1,12):
    rk=f'r{k:02d}';X=json.load(open(f'/home/claude/dl/{rk}/data/{rk}.json' if k<=5 else f'/home/claude/work/{rk}/pkg/data/{rk}.json'))
    for h in X['heads']:
        t=HF.get((rk,h['id']),h['t'])
        if re.search(r'〈[^〉]*>|<[^>]*〉',t): out.append((rk,h['p'],h['id'],t,'괄호모양'))
        for w in set(re.findall(r'[가-힣]{2,}',t)):
            n=txt.count(w)
            if n>3: continue
            best=None
            for i in range(len(w)):
                for m in re.finditer(re.escape(w[:i])+'([가-힣])'+re.escape(w[i+1:]),txt):
                    c=m.group(1)
                    if c!=w[i] and sum(x!=y for x,y in zip(dec(c),dec(w[i])))==1:
                        v=m.group(0);vn=txt.count(v)
                        if vn>=max(6,n*5) and (best is None or vn>best[1]): best=(v,vn)
            if best: out.append((rk,h['p'],h['id'],t,f'{w}({n})→{best[0]}({best[1]})'))
for o in out: print(o)
