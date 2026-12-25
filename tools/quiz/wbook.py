# 앱 교재 데이터(rNN.json search + rNN_words.json)만으로 글자 위치 찾기 — PDF가 없어도 빈칸 좌표를 만든다
import json,re
r4=lambda v:round(v,4)
class WBook:
    def __init__(self,rk,jpath,wpath):
        self.rk=rk; R=json.load(open(jpath)); self.R=R; self.W=json.load(open(wpath)); self.PC={}
        self.labels=[p['label'] for p in R['pages']]
    def idx(self,label): return self.labels.index(str(label))
    def chars(self,i):
        if i in self.PC: return self.PC[i]
        lines=[s for s in self.R['search'] if s[0]==i]
        words=self.W.get(str(i),[])
        out=[]
        for li,s in enumerate(lines):
            ws=sorted([w for w in words if abs(w[1]-s[2])<0.0006 and w[0]>=s[1]-0.002 and w[0]<=s[1]+s[3]+0.002],key=lambda w:w[0])
            bounds=[]
            for w in ws:
                b=w[5]
                for k in range(len(b)-1): bounds.append((b[k],b[k+1]))
            t=s[5]
            if len(bounds)!=len(t):
                # 맞지 않으면 줄 폭을 글자 수로 나눈다
                n=len(t); bounds=[(s[1]+s[3]*k/n,s[1]+s[3]*(k+1)/n) for k in range(n)]
            for k,c in enumerate(t): out.append((c,bounds[k],li,(s[1],s[2],s[3],s[4])))
        self.PC[i]=out; return out
    def find(self,i,phrase,after=None,nth=0):
        cs=self.chars(i); s=''.join(c[0] for c in cs); ph=re.sub(r'\s+','',phrase); start=0
        if after:
            start=s.find(re.sub(r'\s+','',after))
            if start<0: raise Exception(f'after not found {self.rk} {self.labels[i]}: {after}')
        k=start-1
        for _ in range(nth+1):
            k=s.find(ph,k+1)
            if k<0: raise Exception(f'not found {self.rk} {self.labels[i]}: {phrase} | near: '+s[start:start+120])
        seg=cs[k:k+len(ph)]; rects=[]
        for li in sorted(set(c[2] for c in seg)):
            g=[c for c in seg if c[2]==li]; lb=g[0][3]
            x0=min(c[1][0] for c in g); x1=max(c[1][1] for c in g)
            lh=lb[3]; hh=max(0.0128,lh)
            rects.append([r4(x0),r4(lb[1]-(hh-lh)/2),r4(x1-x0),r4(hh)])
        return rects
    def lineTop(self,i,phrase,after=None): return self.find(i,phrase,after)[0][1]
    def lineBottom(self,i,phrase,after=None):
        r=self.find(i,phrase,after)[-1]; return r4(r[1]+r[3])
