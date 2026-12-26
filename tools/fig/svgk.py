# 단순화 그림용 작은 도구: 800×600 판, 검정 선 + 핵심 지표(축 이름 등)는 빨강
import html,math
R='#d33';B='#1b1b1b';BL='#2b5fd9'
class S:
    def __init__(s,h=600):s.o=[];s.h=h
    def t(s,x,y,txt,sz=22,c=B,a='middle',w=None,it=False,halo='#fff'):
        for i,line in enumerate(str(txt).split('\n')):
            s.o.append(f'<text x="{x}" y="{y+i*sz*1.2}" font-size="{sz}" fill="{c}" text-anchor="{a}"{" font-weight=\"700\"" if w else ""}{" font-style=\"italic\"" if it else ""} dominant-baseline="middle" stroke="{halo}" stroke-width="{max(3,sz/5):.0f}" stroke-linejoin="round" paint-order="stroke">{html.escape(line)}</text>')
    def box(s,x,y,w,h,txt='',sz=21,c=B,fill='none',r=6,tc=None,dash=False):
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="2.4"{" stroke-dasharray=\"8 6\"" if dash else ""}/>')
        if txt!='':
            n=str(txt).count('\n');s.t(x+w/2,y+h/2-n*sz*0.6,txt,sz,tc or c,halo=fill if fill!='none' else '#fff')
    def ell(s,cx,cy,rx,ry,txt='',sz=21,c=B,fill='none'):
        s.o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{c}" stroke-width="2.4"/>')
        if txt!='':n=str(txt).count('\n');s.t(cx,cy-n*sz*0.6,txt,sz,c)
    def ln(s,x1,y1,x2,y2,c=B,w=2.4,dash=False,arrow=False,both=False):
        s.o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{" stroke-dasharray=\"8 6\"" if dash else ""}/>')
        if arrow or both:s.head(x1,y1,x2,y2,c)
        if both:s.head(x2,y2,x1,y1,c)
    def ar(s,x1,y1,x2,y2,c=B,dash=False,w=2.4):s.ln(x1,y1,x2,y2,c,w,dash,True)
    def head(s,x1,y1,x2,y2,c=B,L=14):
        a=math.atan2(y2-y1,x2-x1);p=[(x2,y2),(x2-L*math.cos(a-.4),y2-L*math.sin(a-.4)),(x2-L*math.cos(a+.4),y2-L*math.sin(a+.4))]
        s.o.append(f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u,v in p)}" fill="{c}"/>')
    def path(s,d,c=B,w=2.6,dash=False,fill='none'):s.o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{" stroke-dasharray=\"8 6\"" if dash else ""} stroke-linecap="round" stroke-linejoin="round"/>')
    def axes(s,x0,y0,x1,y1,xl='',yl='',c=R,xsz=21,ysz=21):
        s.ar(x0,y0,x1,y0,B);s.ar(x0,y0,x0,y1,B)
        if xl:s.t(x1,y0+58,xl,xsz,c,'end')
        if yl:s.t(x0+8,y1-18,yl,ysz,c,'start')
    def dot(s,x,y,c=B,r=5):s.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
    def svg(s):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {s.h}" font-family="Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, sans-serif">'+''.join(s.o)+'</svg>'
    def save(s,k):open(f'/home/claude/fig/simp/{k}.svg','w').write(s.svg())
