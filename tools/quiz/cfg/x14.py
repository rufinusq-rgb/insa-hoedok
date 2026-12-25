import sys; sys.path.insert(0,'/home/claude/work/q/cfg')
from mk import until,box
D='/home/claude/in2/7f5ed702-Flexcil_PDFs_2026-12-26_01.17.01/'
QP=D+'자료1_2027년 대비 0기 기말고사 문제지.pdf'; HP=D+'자료2_2027년 대비 0기 기말고사 해설지.pdf'
L=dict(x0=20,x1=590)
stem=until(QP,0,'【문제 1】','물음 1)',pre='m',**L)
A1=[until(QP,0,'【문제 1】','물음 2)',pre='m',**L)]
A2=[stem,box(QP,0,'물음 2)','임금 공정성의 개념과 유형',img='m1.jpg',**L)]
H1=[until(HP,0,'< 1-1)문 >','- 1 -'),until(HP,1,'(2) 공정성 인지 과정','1-1)문 끝')]
H2=[until(HP,2,'< 1-2)문 >',None),until(HP,3,'4) 유형',None),until(HP,4,'(3) 상호작용','1-2)문 끝')]
C=dict(id='x14',qbase=214000,part='14회 기말고사',title='기말고사 14회 (2026-11-26) · 공정성 이론과 임금 공정성 (50점)',range='제8편 보상관리 — 공정성',
 qpdf=QP,hpdf=HP,mock='기말',mockinfo=dict(label='기말',no=14,date='2026-11-26',title='공정성 이론과 임금 공정성',score=50),items=[
 dict(q=1,type='물음 1) 25점',ask=A1,ans=H1,
  blanks=[],
  spans=[('r08',429,'3.Adams의공정성이론(equitytheory)','기위해노력한다.'),('r08',430,'(2)공정성인지과정','불공정성을줄일수있다',{'after':'(2)공정성인지과정'}),('r08',431,'불공정성을줄일수있다.','나타난다.')]),
 dict(q=2,type='물음 2) 25점',ask=A2,ans=H2,
  blanks=[('r08',434,'작업수행가치와동일하다고느끼는'),('r08',434,'공정하게대우를받고있다는구성원의지각'),('r08',434,'인재의확보·유지및동기부여기능'),
          ('r08',434,'조직유효성(organizationaleffectiveness:OE)증대'),('r08',434,'임금시스템설계를위한지침'),
          ('r08',435,'〈Fair〉'),('r08',435,'Barnard가주장한조직균형론'),('r08',436,'<Voice〉'),('r08',436,'Thibaut&Walker(1975)'),('r08',437,'Greenberg(1988)'),
          ('r08',438,'대인공정성'),('r08',438,'Respect'),('r08',438,'정보공정성'),('r08',438,'Explanation')],
  spans=[('r08',434,'1.임금공정성(payequity)의의의','근간이되므로중요하다.'),('r08',435,'(1)배분공정성(distributivejustice)','(1)배분공정성(distributivejustice)'),
         ('r08',436,'(2)절차공정성(proceduraljustice)','(2)절차공정성(proceduraljustice)'),('r08',437,'(3)상호작용(interactional)공정성','(3)상호작용(interactional)공정성'),
         ('r08',438,'서종업원들이받는','인식하는것이다.')]),
])
