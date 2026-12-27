from svgk import *
from notes import note
# 그림63
s=S(640)
cx=400
s.ln(cx,20,cx,560,B,2)
s.t(190,40,'Factors characterizing 1,844 events\non the job that\nled to extreme dissatisfaction',13)
s.t(610,40,'Factors characterizing 1,753 events\non the job that\nled to extreme satisfaction',13)
mot=[('Achievement',-100,280),('Recognition',-90,230),('Work itself',-120,170),('Responsibility',-45,160),('Advancement',-50,100),('Growth',-50,60)]
for i,(n,l,r) in enumerate(mot):
    y=110+i*28;s.box(cx+l,y,-l,18,'',r=0,fill='#9fb6e0',c='#9fb6e0');s.box(cx,y,r,18,'',r=0,fill='#dbe5f7',c=BL);s.t(cx+r+8,y+9,n,13,B,'start')
hyg=[('Company\npolicy and\nadministration',-280,30),('Supervision',-150,30),('Relationship with supervisor',-90,40),('Work conditions',-90,20),('Salary',-80,50),('Relationship with peers',-50,30),('Personal life',-35,10),('Relationship with subordinates',-50,30),('Status',-25,15),('Security',-20,10)]
for i,(n,l,r) in enumerate(hyg):
    y=290+i*26;s.box(cx+l,y,-l,16,'',r=0,fill='#9fb6e0',c=BL);s.box(cx,y,r,16,'',r=0,fill='#dbe5f7',c='#9fb6e0');s.t(cx+l-8,y+8,n,12,B,'end')
s.ln(80,580,720,580)
for i,t in enumerate(['50%','40','30','20','10','0','10','20','30','40','50%']):s.t(100+i*60,598,t,12)
s.t(400,625,'Percentage frequency',14)
s.box(540,360,250,150,'',r=0,fill='#eee',c='#ccc')
s.t(600,330,'All factors\ncontributing\nto job\ndissatisfaction',12);s.t(720,330,'All factors\ncontributing\nto job\nsatisfaction',12)
s.ln(665,370,665,470);s.box(600,385,65,22,'Hygiene',12,r=0,fill='#9fb6e0');s.box(665,385,25,22,'',r=0,fill='#fff');s.t(590,396,'69',13,B,'end');s.t(700,396,'19',13,B,'start')
s.box(630,425,35,22,'',r=0,fill='#9fb6e0');s.box(665,425,90,22,'Motivators',12,r=0,fill='#fff');s.t(620,436,'31',13,B,'end');s.t(765,436,'81',13,B,'start')
s.t(665,490,'80% 60 40 20  0  20 40 60 80%\nRatio and percentage',12)
s.save('그림63');note('그림63',u='위쪽 여섯 = 만족요인, 아래쪽 = 불만족요인(Salary에 별표)',c='막대 길이는 교재 그림을 눈대중으로 옮긴 것')
# 그림71
s=S(380)
s.ar(60,340,60,30,B);s.ar(60,30,60,340,B);s.t(75,40,'고급관리기능',15,B,'start');s.t(75,330,'단순기능',15,B,'start')
def tri(ox):s.path(f'M{ox} 30 L{ox+140} 340 L{ox-140} 340 Z',B,2.4)
tri(230);tri(620)
for y in (130,235):s.ln(230-(y-30)*140/310,y,230+(y-30)*140/310,y,B,2)
s.t(230,95,'최',18);s.t(230,185,'박',18);s.t(200,280,'이',18);s.t(260,280,'정',18);s.t(190,320,'김',18);s.t(270,320,'유',18)
s.ar(390,185,460,185);s.t(425,165,'수직적 확대',15)
s.ln(620,30,620,340,B,2);s.ln(620,30,540,340,B,1.6,True);s.ln(620,30,700,340,B,1.6,True)
s.t(600,110,'최',18);s.t(645,170,'박',18);s.t(570,240,'이',18);s.t(630,250,'정',18);s.t(540,320,'김',18);s.t(690,320,'유',18)
s.save('그림71');note('그림71',c='왼쪽은 사람마다 층(높은 기능~단순기능)이 나뉘고, 오른쪽은 각자 위아래 기능을 함께 맡음(세로로 나뉨)')
# 그림72
s=S(330)
s.t(30,60,'작\n업\n공\n정',15,B);s.t(30,220,'직\n무\n충\n실',15,B)
for i,(a,b) in enumerate([('A','탁자\n생산량\n결정'),('B','원재료\n구매'),('C','톱질'),('D','대패질'),('E','조립\n못질'),('F','니스칠'),('G','마무리'),('H','품질\n검사')]):
    x=60+i*90;s.box(x,20,84,120,'',r=0,fill='#dbe5f7');s.t(x+42,40,a,15);s.t(x+42,90,b,14)
s.box(240,160,84,90,'甲의\n기존\n직무',14,r=0);s.box(510,160,174,90,'乙의\n기존\n직무',14,r=0)
s.ar(235,220,70,220,BL,w=4);s.t(150,240,'확대된 직무',14);s.ar(690,220,780,220,BL,w=4);s.t(735,240,'확대된 직무',14)
s.save('그림72');note('그림72',u='A·B = Plan, C~G = Do, H = See / 특징: 수직적 직무확대')
# 그림74
s=S(330)
for i in range(4):
    x=130+i*165;s.t(x+70,30,'직무 '+'ABCD'[i],15)
    for j in range(4):s.box(x+j*36,45,36,32,'',r=0,fill='#1f4fa0' if j==3 else '#dbe5f7')
s.t(60,62,'과업',15);s.t(60,120,'직무수행자',15)
for i,n in enumerate(['甲','乙','丙','丁']):
    x0=130+i*165-(70 if i==0 else 0)-(-0 if i else 0);x0=(130 if i==0 else 130+i*165-60);x1=130+i*165+200;y=120+i*45
    s.ln(x0,y,min(x1,790),y,both=True);s.t(130+i*165+70,y-14,n,15)
for x in [190,270,355,440,520,605,690]:s.ln(x,80,x,310,'#888',1.4)
s.save('그림74');note('그림74',c='각 사람의 직무 범위가 옆 사람과 겹침(빨간 동그라미가 겹치는 부분)',u='겹치는 부분에 동그라미')
# 그림83
s=S(300)
s.box(20,20,260,50,'전략계획 · 장기계획',17,fill='#dbe5f7');s.box(60,110,280,50,'분야별 · 부문계획(인적자원계획)',16,fill='#dbe5f7');s.box(100,200,240,50,'실행계획(목표 · 기간별)',16,fill='#dbe5f7')
s.ln(40,70,40,135);s.ar(40,135,58,135);s.ln(80,160,80,225);s.ar(80,225,98,225)
s.path('M590 20 L760 110 L420 110 Z');s.path('M500 80 L580 190 L420 190 Z');s.path('M680 80 L760 190 L600 190 Z')
for x in (440,520,620,700):s.path(f'M{x} 160 L{x+30} 280 L{x-30} 280 Z')
s.ar(560,45,282,45);s.ar(420,135,342,135);s.ar(400,225,342,225)
s.save('그림83');note('그림83',c='오른쪽 나무 모양: 맨 위 전략 → 부문 → 실행으로 갈라지는 계층')
# 그림84
s=S(420)
s.box(140,20,170,45,'환경(외부/내부)',16);s.box(60,110,140,50,'수요 예측',17);s.box(250,110,140,50,'공급 예측',17)
s.ln(225,65,130,108);s.ln(225,65,320,108)
s.ell(25,100,24,22,'양적',13);s.ell(25,170,24,22,'질적',13);s.ell(425,100,24,22,'내부',13);s.ell(425,170,24,22,'외부',13)
s.ln(49,100,60,125);s.ln(49,170,60,145);s.ln(390,125,401,100);s.ln(390,145,401,170)
s.box(150,215,150,45,'조정',17);s.ln(130,160,225,213);s.ln(320,160,225,213);s.ar(225,260,225,305);s.box(150,305,150,45,'불균형 해소',16)
s.ln(470,10,470,410,B,2)
s.box(560,20,180,45,'경영목표 및 전략 점검',15);s.box(490,100,140,50,'외부 환경분석',15);s.box(650,100,140,50,'조직 내 HR\ninventory분석',14)
s.ar(650,65,560,98);s.ar(650,65,720,98)
s.box(580,180,140,50,'예측\n(forecasting)',14);s.box(490,260,140,50,'인력 수요분석\n양/질',14);s.box(650,260,140,50,'인력 공급분석\n내/외',14)
s.ln(560,150,560,258,both=True);s.ln(720,150,720,258,both=True);s.ar(650,230,650,330)
s.box(570,330,160,55,'HR Plan\n(불균형해소, 조정)',14)
s.save('그림84');note('그림84',u='왼쪽과 오른쪽은 같은 내용(동일)')
# 그림90
s=S(560)
s.box(170,20,300,230,'',r=0);s.box(470,20,300,230,'',r=0);s.box(170,250,300,230,'',r=0);s.box(470,250,300,230,'',r=0,fill='#fff')
def q(x,y,lines):
    for i,t in enumerate(lines):s.t(x+12,y+28+i*36,t,15 if i>1 and i<5 else 15,R if i<2 else B,'start')
q(170,20,['Quadrant 4 :','Alliance / Partnerships','- 고용형태 : 제휴동맹','- 고용관계 : 동반자관계','- HR 구성형태 : 협력형','Collaborative-Based HR Configuration'])
q(470,20,['Quadrant 1 :','Knowledge-Based Employment','- 고용형태 : 내부개발','- 고용관계 : 조직중심','- HR 구성형태 : 몰입형','Commitment-Based HR Configuration'])
q(170,250,['Quadrant 3 :','Contractual Work Arrangements','- 고용계약 : 계약','- 고용관계 : 거래관계','- HR 구성형태 : 순응형','Compliance-Based HR Configuration'])
q(470,250,['Quadrant 2 :','Job-Based Employment','- 고용계약 : 외부획득 후 내부화','- 고용관계 : 공생적 관계','- HR 구성형태 : 시장형','Productivity-Based HR Configuration'])
s.t(150,135,'High',16,B,'end');s.t(150,365,'Low',16,B,'end');s.t(70,250,'Uniqueness',17,R)
s.t(320,505,'Low',16);s.t(620,505,'High',16);s.t(470,540,'Strategic Value',17,R)
s.h+=70;y0=s.h-55;s.t(20,y0,'* Value : 해당 인력 또는 직무가 기업의 핵심 전략 목표 달성 및 경쟁 우위 창출에 얼마나 기여하는가',13,B,'start');s.t(20,y0+25,'* Uniqueness / Firm-specific : 해당 인력 또는 직무가 요구하는 지식과 기술이 해당 기업에만 특화되어 있는 정도',13,B,'start')
s.save('그림90')
