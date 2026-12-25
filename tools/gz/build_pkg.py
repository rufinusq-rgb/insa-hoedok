import json,fitz
raw=json.load(open('raw.json'))
r4=lambda v:round(v,4)
S=[]
# 키워드별 손으로 고친 연결(편, 장, 키워드 앞부분, 'h'=목차 글자 앞부분 / 'q'=찾을 말)
OV=[(2,1,'기업 : 개방','q','개방시스템'),(8,3,'- lead','h','1) 선도 전략'),(8,4,'(2) 직무급','h','(2) 직무급'),(8,4,'(3) 직능급','h','(3) 직능급'),
    (8,9,'법정 –','h','(2) 법정.법정 외 복리후생')]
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
    for k in s['kws']:
        o=dict(ch=k['ch'],t=k['t'],box=B(k['x0'],k['y0'],k['x1'],k['y1']))
        if 'M&A' in k['t']: o['q']='M&A'
        for (pp,cc,pre,key,val) in OV:
            if s['pyeon']==pp and k['ch']==cc and k['t'].startswith(pre): o[key]=val
        kws.append(o)
    S.append(dict(pyeon=s['pyeon'],img=name,w=W,h=H,chapters=ch,kws=kws))
S.sort(key=lambda s:s['pyeon'])
json.dump(dict(v=1,id='gz',qbase=999000,title='구조화 자료',blanks=[],qspans=[],struct=S),open('pkg/data/quiz/gz.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(S),[(s['pyeon'],len(s['chapters']),len(s['kws'])) for s in S])
