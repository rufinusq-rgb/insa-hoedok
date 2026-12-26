# 단순화 그림의 글자 중 교재 그림 영역에 없는 것(덧붙인 말) 찾기
import json,pickle,re,os,html,sys
from audit import L,F,nz
keys=sys.argv[1].split(',') if len(sys.argv)>1 else sorted(f[:-4] for f in os.listdir('simp'))
for k in keys:
    o=F[k];src=nz(''.join(l['t'] for l in L if l['rk']==o['rk'] and l['p']==o['p'] and o['top']-0.01<l['y']<o['bot']+0.07))
    ts=[html.unescape(t) for t in re.findall(r'>([^<]+)</text>',open(f'simp/{k}.svg').read())]
    ex=[t for t in ts if nz(t) and nz(t) not in src]
    if ex:print(k,'| 덧붙음?:',ex)
