import json,sys
exec(open('cnt2.py').read().split('ALL={}')[0])
def show(r,p0,p1):
    f=SRC[r];X=json.load(open(f));hs=sorted(X['heads'],key=lambda h:(h['p'],h['y']));mark_exq(X,hs)
    for h in hs:
        if p0<=h['p']<=p1:print(r,h['p'],h['lv'],'E' if h.get('exq') else ' ',h['t'][:40])
    print('---')
for a in sys.argv[1:]:
    r,p0,p1=map(int,a.split(':'));show(r,p0,p1)
