import sys; sys.path.insert(0,'/home/claude/insa-hoedok/tools/round')
from patch import patch
A=lambda y,h,img='h1.jpg':[dict(img=img,r=[0.05,y,0.91,h])]
patch(dict(id='qtest',qbase=199000,quizpdf='/home/claude/in/q6.pdf',
  quiz=dict(title='쪽지시험 (시험용)',part='99회차',range='시험',items=[dict(q=1,type='서술',ask=A(0.112,0.026),ans=A(0.14,0.335))]),
  books={'r05':('/home/claude/in/b5.pdf',187)},
  blanks=[('r05',1,196,'외부환경분석',{'nth':1}),('r05',2,195,'환경분석 단계',{'qr':'r05'})],
  spans=[('r05',1,196,'IⅣ.환경분석','내부환경분석')]))
