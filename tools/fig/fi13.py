from svgk import *
from notes import note
# 그림295
s=S(360)
s.box(250,30,220,120,'제휴-파트너십\n(제휴형)',16,r=0);s.box(470,30,220,120,'지식기반 고용\n(내부고용형)',16,r=0,fill='#dbe5f7')
s.box(250,150,220,120,'계약업무방식\n(계약형)',16,r=0,fill='#5b7fc4',tc='#fff');s.box(470,150,220,120,'직무기반고용\n(외부영입형)',16,r=0,fill='#dbe5f7')
s.t(235,40,'고',15,B,'end');s.t(235,265,'저',15,B,'end');s.t(130,150,'인적자원의\n독특성\n(Uniqueness\nFirm-specific)',14,R)
s.t(260,290,'저',15);s.t(680,290,'고',15);s.t(470,315,'인적자본의 가치\n(Value)',15,R)
s.h+=70;y0=s.h-55;s.t(20,y0,'* Value : 해당 인력 또는 직무가 기업의 핵심 전략 목표 달성 및 경쟁 우위 창출에 얼마나 기여하는가',13,B,'start');s.t(20,y0+25,'* Uniqueness / Firm-specific : 해당 인력 또는 직무가 요구하는 지식과 기술이 해당 기업에만 특화되어 있는 정도',13,B,'start')
s.save('그림295');note('그림295',u='예) 제휴형 = 회사 시스템 잘 아는 법률자문 변호사, 내부고용형 = 반도체 회사 핵심 엔지니어, 계약형 = 시설관리, 외부영입형 = 회계사, IT 인프라 전문가')
# 그림301
s=S(330)
s.box(270,20,510,50,'GE 가치 실천도\n(성실성, 고객에 대한 열정, 성장지향성, 도전과 스피드)',13,r=0,fill='#5b7fc4',tc='#fff')
for i,t in enumerate(['Strong','Average','Weak']):s.box(270+i*170,70,170,40,t,14,r=0,fill='#dbe5f7')
s.box(20,110,60,210,'업\n적\n달\n성\n도',14,r=0,fill='#5b7fc4',tc='#fff')
G=[['Invest(투자)\nGrow(육성)','Invest(투자)\nGrow(육성)','Hold\n(유지)'],['Invest(투자)\nGrow(육성)','Hold\n(유지)','Harvest(수확)\nDivest(해고)'],['Hold\n(유지)','Harvest(수확)\nDivest(해고)','Harvest(수확)\nDivest(해고)']]
F={'I':'#c8c8c8','H':'#ececec','D':'#999'}
for r,lab in enumerate(['Strong','Medium','Low']):
    s.box(80,110+r*70,190,70,lab,14,r=0,fill='#dbe5f7')
    for c in range(3):t=G[r][c];s.box(270+c*170,110+r*70,170,70,t,13,r=0,fill='#cfcfcf' if t.startswith('Inv') else ('#efefef' if t.startswith('Hold') else '#a8a8a8'))
s.save('그림301')
# 그림303
s=S(470)
s.box(20,20,120,50,'',r=0);s.ln(20,20,140,70,B,1.4);s.t(125,32,'인재관리',12,B,'end');s.t(30,60,'인재특성',12,B,'start')
for i,t in enumerate(['확보\n(Recruit)','배치 및 활용\n(Right Job)','육성\n(Upgrade)']):s.box(200+i*210,20,130,50,t,14,r=0,fill='#dbe5f7')
for j,t in enumerate(['도덕성','전문능력','변화주도역량','인간미']):s.box(20,100+j*90,120,50,t,14,r=0,fill='#dbe5f7');s.ar(140,125+j*90,198,125+j*90)
cells={(0,0):'분명한\n대의명분',(0,2):'성장비전\n제시',(1,0):'전문역량\n포착·선별능력',(1,1):'적재적소\n배치',(1,2):'부단한\n교육',(2,0):'다양성\n이질요인 포용',(2,1):'정성과\n후원',(2,2):'도전기회\n제공',(3,0):'運이 따르는\n인재 확보',(3,2):'인재간 상생\n풍토 조성'}
for (r,c),t in cells.items():s.ell(265+c*210,125+r*90,65,35,t,13,fill='#eef2fa')
for r in range(4):
    if (r,1) in cells:s.ar(330,125+r*90,408,125+r*90);s.ar(540,125+r*90,608,125+r*90)
    else:s.ar(330,125+r*90,608,125+r*90)
for c in range(3):
    s.ar(265+c*210,70,265+c*210,88)
    for r in range(3):
        if (r,c) in cells and (r+1,c) in cells:s.ar(265+c*210,160+r*90,265+c*210,178+r*90)
s.save('그림303')
# 그림307
s=S(320)
s.ln(330,20,330,300,B,1.6,False,True);s.head(330,40,330,20);s.t(330,12,'내부화',14);s.t(330,315,'외부화',14)
s.box(20,80,580,28,'',r=0,fill='#1f4fa0',c='#1f4fa0');s.box(20,200,580,28,'',r=0,fill='#1f4fa0',c='#1f4fa0')
s.path('M600 60 L640 94 L600 128 Z',fill='#1f4fa0',c='#1f4fa0',w=1);s.path('M600 180 L640 214 L600 248 Z',fill='#1f4fa0',c='#1f4fa0',w=1)
s.box(110,65,190,58,'경력 개선',15,r=0,fill='#fff');s.box(360,65,190,58,'고용조건 변화',15,r=0,fill='#fff');s.box(110,185,190,58,'진로전환',15,r=0,fill='#fff');s.box(360,185,190,58,'해고',15,r=0,fill='#fff')
s.ln(110,155,550,155,B,1.4,False,True);s.head(120,155,105,155);s.t(30,155,'高 투자',14,B,'start');s.t(560,155,'低 투자',14,B,'start')
s.t(720,94,'역량개발 접근법\n(Competency\ndevelopment method)',13);s.t(720,214,'퇴출 접근법\n(Outplacement method)',13)
s.save('그림307')
# 그림308
import math
s=S(320)
s.box(20,100,90,70,'환경',15,r=0,fill='#dbe5f7');s.box(140,100,100,70,'비전/전략',15,r=0,fill='#dbe5f7');s.ar(110,135,138,135)
cx,cy=400,135;P=[(cx+130*math.cos(math.radians(60*i)),cy-115*math.sin(math.radians(60*i))) for i in range(6)]
s.path('M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in P)+' Z',B,2)
for x,y in P:s.ln(cx,cy,x,y,B,1.4)
s.ell(cx,cy,36,30,'직무\n관리',14,fill='#dbe5f7');s.ar(240,135,268,135)
for i,t in enumerate(['평가','개발','확보','이직','유지','보상']):a=math.radians(30+60*i);s.t(cx+85*math.cos(a),cy-75*math.sin(a),t,15)
s.box(350,5,100,26,'HRM',13,r=0)
s.box(560,105,220,30,'기업의 경제적 효율성',14,r=0,fill='#dbe5f7');s.box(560,135,220,30,'종업원의 사회적 효율성',14,r=0,fill='#dbe5f7');s.ar(530,135,558,135)
s.ln(670,165,670,290);s.ln(670,290,190,290);s.ar(190,290,190,172);s.ar(400,290,400,252);s.t(600,278,'Feedback',13)
s.save('그림308')
# 그림310
s=S(380)
s.path('M500 20 L720 360 L280 360 Z',B,2.2,fill='#eef2fa');s.ln(40,195,780,195,B,1.4,True)
s.ell(500,90,40,26,'스킬',15,fill='#dbe5f7');s.ell(500,150,40,26,'지식',15,fill='#dbe5f7');s.ell(430,250,40,26,'자아',15,fill='#dbe5f7');s.ell(570,250,40,26,'특질',15,fill='#dbe5f7');s.ell(500,310,40,26,'동기',15,fill='#dbe5f7')
s.ln(472,250,528,250,B,1.5,False,True);s.head(475,250,470,250)
s.t(230,110,'상대적으로 개발이 용이\n교육훈련개발의 요소',15);s.t(230,260,'상대적으로 특성파악이 어려움\n채용 시 고려 요소',15)
s.ar(600,150,630,150);s.t(635,150,'직무행동 → 직무성과',13,B,'start')
s.save('그림310');note('그림310',u='스킬·지식 = 수면 위, 자아·특질·동기 = 물 아래 / 아이스버그 모델')
# 그림313
s=S(380)
L=[('지혜\n(Wisdom)','C매장의 전체 피자매출 상승은 주요 고객그룹의\n소비성향 변화에 기인한 것이다.(가설/검증)'),('지식\n(Knowledge)','상대적으로 저렴한 C매장 피자를 먹어야 겠다.'),('정보\n(Information)','M매장 피자가 C매장 보다 더 비싸다.'),('데이터\n(Data)','M매장 피자 : 18,000원, C회사 피자 10,600원'),('사실 또는 환경\n(Fact or Environment)','현실 세계의 모든 것, 가상의 그 무엇')]
for i,(a,b) in enumerate(L):
    y=20+i*70;w=45+i*35
    s.path(f'M{200-w} {y+66} L{200+w} {y+66} L{200+w-25} {y} L{200-w+25} {y} Z',B,1.6,fill='#eef2fa');s.t(200,y+33,a,13)
    s.box(400,y,390,66,b,13,r=0,fill='#9fb6e0');s.ar(200+w+5,y+33,398,y+33)
s.save('그림313')
# 그림317
s=S(340)
s.box(60,20,200,50,'20세기의 규칙',16,fill='#dbe5f7');s.box(540,20,200,50,'21세기의 규칙',16,fill='#dbe5f7')
s.t(60,95,'효율성 중시\n명령과 통제 기반\n보편적 프로세스\n개인 중시\n영역구분\n감독자로서의 리더역할',15,B,'start')
s.t(540,95,'혁신 중시\n자발성과 주도성 기반\n자사만의 독특한 프로세스\n관계와 네트워크 중시\n경계 해제\n점화자로서의 리더 역할',15,B,'start')
s.ell(400,170,85,75,'기업의 복잡화\n개선 → 혁신\n글로벌화',15,fill='#dbe5f7');s.ar(290,170,312,170);s.ar(488,170,525,170)
s.save('그림317')
