# 단순화 그림 아래에 따로 보여 줄 말: 교재 그림에 없는 것만. C=Claude 덧붙임, U=교재에 써 둔 내 필기
N={}
def note(k,c=None,u=None):
    s=[]
    if u:s.append('내 필기: '+u)
    if c:s.append('Claude 덧붙임: '+c)
    N[k]='\n'.join(s)
