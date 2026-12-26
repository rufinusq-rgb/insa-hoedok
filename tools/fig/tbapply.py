import json,re,importlib.util
spec=importlib.util.spec_from_file_location('fx','/home/claude/fig/tb/fix.py');fx=importlib.util.module_from_spec(spec);spec.loader.exec_module(fx)
A=json.load(open('/home/claude/fig/tb/auto.json'));M=json.load(open('/home/claude/fig/tb/manual.json'))
miss=[]
for k,a,b in fx.FIX:
    if k in A and a in A[k]:A[k]=A[k].replace(a,b)
    elif k not in M:miss.append((k,a))
for k,a,b in getattr(fx,'RE',[]):
    if k in A:A[k]=re.sub(a,b,A[k])
for k in A:
    A[k]=re.sub(r'(>|<br>)(?:- ?· ?|· ?- |· · )',r'\1· ',A[k])
A.update(M)
json.dump(A,open('/home/claude/fig/tb/final.json','w'),ensure_ascii=False)
print(len(A),'못 찾은 고침:',miss)
