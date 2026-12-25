import json,fitz
raw=json.load(open('raw.json'))
r4=lambda v:round(v,4)
S=[]
# 키워드별 손으로 고친 연결(편, 장, 키워드 앞부분, 'h'=목차 글자 앞부분 / 'q'=찾을 말)
OV=[(2,1,'기업 : 개방','q','개방시스템'),(8,3,'- lead','h','1) 선도 전략'),(8,4,'(2) 직무급','h','(2) 직무급'),(8,4,'(3) 직능급','h','(3) 직능급'),
    (8,9,'법정 –','h','(2) 법정.법정 외 복리후생'),(4,1,'Output','h','7. 직무기술서'),(4,1,'직무분석의 최근 추세','q','직무분석의최근추세'),
    (5,1,'(1) 수요>공급','h','1. 인력 수요가'),(5,1,'(2) 공급>수요','h','2. 인력 공급이'),(5,2,'모집의 원천','h','6. 모집의 원천'),
    (9,2,'보건관리','h','4. 보건관리'),(9,5,'발전과정','h','(6) 노사관계의 발전과정'),(10,2,'※ 최근','h','1. M&A')]
for s in raw:
    d=fitz.open('/home/claude/in2/gz/'+s['file']); p=d[s['page']]
    W,H=s['w'],s['h']; name='s%02d.jpg'%s['pyeon']
    pm=p.get_pixmap(matrix=fitz.Matrix(1800/W,1800/W),alpha=False); pm.save('pkg/quiz/gz/'+name,jpg_quality=80)
    B=lambda x0,y0,x1,y1,pd=2:[r4((x0-pd)/W),r4((y0-1)/H),r4((x1-x0+2*pd)/W),r4((y1-y0+2)/H)]
    ch=[]
    for c in s['chapters']:
        tb=c['tb'] or []
        t=B(min(b[0] for b in tb),min(b[1] for b in tb),max(b[2] for b in tb),max(b[3] for b in tb),3) if tb else None
        ch.append(dict(no=c['no'],t=c['title'],box=B(*c['box']),tbox=t))
    ch.sort(key=lambda c:c['no'])
    kws=[]
    K=[]
    for k in s['kws']:   # 앞 줄에 이어지는 줄(“외부 인력”… 처럼 따옴표로 시작)은 앞 키워드에 합친다
        prev=[x for x in K if x['ch']==k['ch']]
        if prev and k['t'][:1] in '“"':
            p_=prev[-1]; p_['t']+=' '+k['t']; p_['x0']=min(p_['x0'],k['x0']); p_['x1']=max(p_['x1'],k['x1']); p_['y1']=max(p_['y1'],k['y1']); continue
        K.append(dict(k))
    for k in K:
        o=dict(ch=k['ch'],t=k['t'],box=B(k['x0'],k['y0'],k['x1'],k['y1']))
        if 'M&A' in k['t']: o['q']='M&A'
        for (pp,cc,pre,key,val) in OV:
            if s['pyeon']==pp and k['ch']==cc and k['t'].startswith(pre): o[key]=val
        kws.append(o)
    S.append(dict(pyeon=s['pyeon'],img=name,w=W,h=H,chapters=ch,kws=kws))
S.sort(key=lambda s:s['pyeon'])
HF=json.load(open('headfix.json'))  # 6~11편 목차 글자 고침(OCR) — 교재 묶음을 다시 넣지 않고 이 파일로 고친다
json.dump(dict(v=1,id='gz',qbase=999000,title='구조화 자료',blanks=[],qspans=[],struct=S,headfix=HF),open('pkg/data/quiz/gz.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(S),[(s['pyeon'],len(s['chapters']),len(s['kws'])) for s in S])
