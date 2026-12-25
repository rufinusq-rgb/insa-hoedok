import json,numpy as np
exec(open('sheet.py').read().split('rows=[]')[0])
K=json.load(open('keep.json'));out=[]
cache={}
for n,c in enumerate(K):
    rk,p=c[0],c[1]
    if (rk,p) not in cache:
        im=img(rk,p);cache[(rk,p)]=None if im is None else int(np.percentile(np.array(im.convert('L')),90))
    pw=cache[(rk,p)];bg=c[7]
    box= (pw is not None and bg is not None and bg<pw-3)
    if not box: out.append(n)
print(len(out));json.dump(out,open('keep_idx.json','w'))
import collections;print(collections.Counter(K[i][0] for i in out))
