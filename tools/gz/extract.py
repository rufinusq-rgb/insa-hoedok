import fitz,re,json,sys
FILES=[('g01_02.pdf',[1,2]),('g03_04.pdf',[3,4]),('g05.pdf',[5]),('g06.pdf',[6]),('g07_08.pdf',[7,8]),('g09_10.pdf',[9,10])]
out=[]
for f,pyeon in FILES:
    d=fitz.open('/home/claude/in2/gz/'+f)
    for pi,p in enumerate(d):
        L=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=' '.join(''.join(s['text'] for s in l['spans']).split())
                if not t: continue
                sz=max(s['size'] for s in l['spans'])
                L.append(dict(x0=l['bbox'][0],y0=l['bbox'][1],x1=l['bbox'][2],y1=l['bbox'][3],sz=sz,t=t))
        L.sort(key=lambda l:(l['y0'],l['x0']))
        chs=[l for l in L if re.match(r'^제\s*\d+\s*장',l['t']) and l['sz']>=13.5]
        title=[l for l in L if l['sz']>=14.5 and re.match(r'^제\s*\d+\s*편',l['t'])]
        # 장 제목 줄: 제N장 오른쪽, 같은 높이대(±16)
        for c in chs:
            c['no']=int(re.findall(r'\d+',c['t'])[0]); c['title']=[]
            rest=c['t'].split('장',1)[1].strip()
            if rest: c['title'].append(rest)
        used=set()
        for l in L:
            for c in chs:
                if l is not c and l['x0']>c['x1']-2 and l['x0']<c['x1']+40 and abs((l['y0']+l['y1'])/2-(c['y0']+c['y1'])/2)<32 and l['sz']>=13.5:
                    c['title'].append(l['t']); used.add(id(l)); c.setdefault('tb',[]).append([l['x0'],l['y0'],l['x1'],l['y1']])
        kws=[]
        for l in L:
            if id(l) in used or l in chs or l in title or l['sz']<11.9 or l['y0']<30: continue
            if '김유미' in l['t'] or l['t'].startswith('<'): continue
            # 장 찾기: 같은 열(제N장 x0과 가까움), 위쪽 가장 가까운
            cand=[c for c in chs if c['y0']<l['y0'] and -20<l['x0']-c['x0']<60]
            if not cand: continue
            c=max(cand,key=lambda c:c['y0'])
            t=l['t']
            if kws and kws[-1]['ch']==c['no'] and (t[0] in '“"' or t.startswith('- “') or t.startswith('-“') or (t[0]=='(' and not re.match(r'^\(\d',t))) and l['y0']-kws[-1]['y1']<14:
                k=kws[-1]; k['t']+=' '+t; k['x1']=max(k['x1'],l['x1']); k['y1']=l['y1']; continue
            kws.append(dict(ch=c['no'],t=t.lstrip('+ ').strip(),x0=l['x0'],y0=l['y0'],x1=l['x1'],y1=l['y1']))
        P=pyeon[pi] if pi<len(pyeon) else pyeon[-1]
        out.append(dict(file=f,page=pi,pyeon=P,w=p.rect.width,h=p.rect.height,
            chapters=[dict(no=c['no'],title=' '.join(c['title']),box=[c['x0'],c['y0'],c['x1'],c['y1']],tb=c.get('tb',[])) for c in chs],kws=kws))
json.dump(out,open('/home/claude/work/gz/raw.json','w'),ensure_ascii=False,indent=0)
for s in out:
    print('== 제%d편'%s['pyeon'],s['file'],s['page'])
    for c in s['chapters']:
        print('  제%d장 %s'%(c['no'],c['title']))
        for k in s['kws']:
            if k['ch']==c['no']: print('      ',k['t'])
