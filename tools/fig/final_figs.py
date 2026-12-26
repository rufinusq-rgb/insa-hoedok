import json
F=json.load(open('figs2.json'))
PHOTO_KEEP={85,255,256,322}
out=[]
for o in F:
    k=(o['kind'],o['n'])
    if o['kind']=='그림':
        if (o['cx']>0.55 and o['n'] not in PHOTO_KEEP) or o['n'] in (18,29,133,262):continue
    o=dict(o)
    BOT={('그림',11):0.895,('표',5):0.955,('그림',327):0.86,('표',38):0.955,('표',67):0.755,('표',37):0.785,('표',38):0.92,('표',67):0.765,('그림',232):0.79,('그림',254):0.915}
    if k in BOT:o['bot']=BOT[k]
    if k==('그림',132):o['x1']=0.70
    if k==('그림',322):o['x0']=0.61
    if o['kind']=='그림' and o['n'] in PHOTO_KEEP:o['bot']=round(min(0.955,o['cy']+0.15),4)
    out.append(o)
by={(o['kind'],o['n']):o for o in out}
by[('그림',30)]['bot']=by[('그림',31)]['bot'];by[('그림',227)]['bot']=by[('그림',226)]['bot']
json.dump(out,open('figs3.json','w'),ensure_ascii=False,indent=0)
import collections;print(len(out),collections.Counter(o['kind'] for o in out))
chk=[o for o in out if (o['kind'],o['n']) in {('표',37),('표',38),('표',67),('그림',232),('그림',254),('그림',132),('그림',327),('그림',30),('그림',31),('그림',224),('그림',225),('그림',226),('그림',227)} or (o['kind']=='그림' and o['n'] in PHOTO_KEEP)]
json.dump(chk,open('chk.json','w'),ensure_ascii=False)
