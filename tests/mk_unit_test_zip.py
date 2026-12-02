# 단원 고르기 시험용 가짜 묶음: 1편(r01, 6쪽) + 2편(r02, 5쪽), 장 여러 개, 빈칸, 기록(backup.json)
import json, zipfile, io
from PIL import Image
def jpg():
    b=io.BytesIO(); Image.new('RGB',(400,566),'white').save(b,'JPEG'); return b.getvalue()
def H(i,p,lv,t,y): return dict(id=f'h{i}',p=p,lv=lv,t=t,x=.1,y=y,w=.3,h=.015)
def B(n,rk,p,y,x=.2): return dict(id=f'b{rk}-{n:03d}',q=1,p=p,r=[[x,y,.08,.013]],k=[[x,y,.08,.013]],chk=False,note='')
def book(rk,first,n,heads,blanks,title):
    return dict(round=rk,title=title,range=f'제{rk}편 ({first} ~ {first+n-1}쪽)',exam='',pages=[dict(i=i,label=str(first+i),w=595,h=841) for i in range(n)],
      heads=heads,blanks=blanks,links=[],dumunja=[],search=[],clues=[],maps={},stats=[],caseMarks=[],proseMarks=[])
r1=book(1,5,6,[H(1,0,0,'제1편 인사관리 개관',.1),H(2,1,1,'제1편 기출문제',.1),H(3,2,2,'제1장 개념',.1),H(4,2,3,'1. 의의',.2),H(5,4,2,'제2장 접근법',.1),H(6,4,3,'1. 과학적 관리',.2)],
  [B(1,1,2,.3),B(2,1,2,.5),B(3,1,3,.3),B(4,1,4,.3),B(5,1,5,.3),B(6,1,5,.6)],'2회차')
r2=book(2,55,5,[H(1,0,0,'제2편 환경',.1),H(2,1,2,'제1장 외부환경',.1),H(3,3,2,'제2장 내부환경',.1)],
  [B(1,2,1,.3),B(2,2,2,.3),B(3,2,3,.3),B(4,2,4,.3)],'3회차')
user={'ov':{},'add':{'blanks':[dict(id='m-aaa',mine=1,q='me',rk='r01',lp=2,p=2,r=[[.5,.7,.06,.013]]),dict(id='m-bbb',mine=1,q='me',rk='r01',lp=4,p=4,r=[[.5,.7,.06,.013]])]},'res':{},'qres':{}}
for rk,R,n in (('r01',r1,6),('r02',r2,5)):
    with zipfile.ZipFile(f'/home/claude/test/unit_{rk}.zip','w') as z:
        z.writestr(f'data/{rk}.json',json.dumps(R,ensure_ascii=False)); z.writestr(f'data/{rk}_words.json','{}')
        for i in range(n): z.writestr(f'pages/{rk}/p{i:02d}.jpg',jpg())
        if rk=='r01': z.writestr('backup.json',json.dumps(dict(app='인사노무관리론 회독',v=1,round='r01',saved='2026-12-01T00:00:00Z',user=user,notes={})))
print('ok')
