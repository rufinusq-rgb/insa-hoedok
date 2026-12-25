import json,re,sys,collections
sys.path.insert(0,'/home/claude/work/cnt')
src=open('/home/claude/work/cnt/cnt3.py').read().split("if __name__")[0]
exec(src)
C=json.load(open('/home/claude/work/audit/cand2.json'))
ANS={}
for r,f in SRC.items():
    X=json.load(open(f));hs=sorted(X['heads'],key=lambda h:(h['p'],h['y']));rk=f'r{r:02d}'
    mark_exq(X,hs);root=tree(hs)
    fl=[]
    def walk(n):
        for k in n['kids']:fl.append((k['h']['p'],k['h']['y'],k['ans'],k['h']['lv'],k['h']['t'][:20]));walk(k)
    walk(root);fl.sort();ANS[rk]=fl
keep=[]
for c in C:
    rk,p,x,y,w,h,t=c[:7];bg=c[7]
    if bg is not None and bg<=242: continue
    prev=[f for f in ANS[rk] if (f[0],f[1])<(p,y)]
    pa=prev[-1] if prev else None
    tt=t.strip()
    circ=tt[:1] in '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳ⓐ'
    if circ and w>0.45: continue
    if circ and pa and pa[2]: continue   # 답안 안 ①은 칠하지 않음
    keep.append(c+[pa[4] if pa else '',bool(pa and pa[2])])
print(len(keep));print(collections.Counter(k[0] for k in keep))
json.dump(keep,open('/home/claude/work/audit/keep.json','w'),ensure_ascii=False)
for k in keep[:30]:print(k[0],k[1],round(k[2],3),round(k[4],3),k[6],'|',k[10])
