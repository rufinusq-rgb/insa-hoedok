import json,re,collections
def src(rk):
    k=int(rk[1:]);return f'/home/claude/dl/{rk}/data/{rk}.json' if k<=5 else f'/home/claude/work/{rk}/pkg/data/{rk}.json'
HF={(f['rk'],f['id']):f['t'] for f in json.load(open('/home/claude/work/gz/headfix.json'))}
TOK=re.compile(r'^(제\d+장 |제\d+편 |[ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ]\. |\d{1,2}\. |\(\d{1,2}\) |\d{1,2}\) |[①-⑳] )')
fl=[];allh=[]
for k in range(1,12):
    rk=f'r{k:02d}';X=json.load(open(src(rk)))
    for h in X['heads']:
        t=HF.get((rk,h['id']),h['t']);allh.append((rk,h))
        why=[]
        if h['lv']>=2 and not TOK.match(t): why.append('번호')
        if re.search(r'[|ㄱ-ㅎㅏ-ㅣ¦_]',t): why.append('이상문자')
        tb=TOK.sub('',t)
        if tb.count('(')!=tb.count(')'): why.append('괄호')
        if re.search(r"['\"’‘“”]$",t) and t.count("'")%2==1: why.append('따옴표')
        if re.search(r'[-–·,:]$',t.strip()): why.append('끝')
        if re.search(r'\s{2,}',t): why.append('공백')
        if re.search(r'[가-힣][A-Za-z]{1,2}[가-힣]',t): why.append('한영섞임')
        if re.search(r'(?<![A-Za-z0-9])[Il](?=[가-힣])',t[3:]): why.append('I/l')
        if 'x' in h and h['w']>0 and h['lv']>=3:
            cpw=len(re.sub(r'\s','',t))/h['w']
            if cpw<45: why.append(f'짧음{cpw:.0f}')
        if why: fl.append((rk,h['p'],h['id'],h['lv'],t,why))
print(len(allh),len(fl));print(collections.Counter(w for f in fl for w in f[5] if not w.startswith('짧음')),sum(1 for f in fl if any(w.startswith('짧음') for w in f[5])))
json.dump(fl,open('hpat.json','w'),ensure_ascii=False)
for f in fl:
    if not all(w.startswith('짧음') for w in f[5]): print(f)
