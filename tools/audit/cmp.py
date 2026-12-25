import json
B=json.load(open('bands.json'))
miss=[];extra=[]
for k in range(6,12):
    rk=f'r{k:02d}';X=json.load(open(f'/home/claude/work/{rk}/pkg/data/{rk}.json'))
    hs=[h for h in X['heads'] if h['lv']>=3]
    rects=[]
    for h in hs:
        rects.append((h,[h['x'],h['y'],h['w'],h['h']]))
        for r in h.get('r2') or []: rects.append((h,r))
    used=set()
    for b in B[rk]:
        p,x,y,w,hh=b;cy=y+hh/2
        hit=[h for h,r in rects if h['p']==p and abs((r[1]+r[3]/2)-cy)<0.012 and not (r[0]>x+w or r[0]+r[2]<x)]
        if hit: used.update(id(h) for h in hit)
        else: miss.append((rk,p,x,y,w,hh))
    for h in hs:
        if id(h) not in used: extra.append((rk,h['p'],h['id'],h['t'][:30],h['y']))
print('bands without head',len(miss));print('heads without band',len(extra))
json.dump({'miss':miss,'extra':extra},open('cmp.json','w'),ensure_ascii=False)
for e in extra[:40]:print(e)
