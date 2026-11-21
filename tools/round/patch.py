# 쪽지시험 추가 파일 만들기: 교재 묶음을 다시 넣지 않고, 쪽지 문항(해설 그림)·빈칸·답 범위만 담은 작은 zip.
# 앱의 「묶음 파일 넣기」로 넣는다. 앱은 data/quiz/<id>.json 을 읽어 그 편들에 더한다(app.html loadRounds).
#
# C = dict(
#   id='q07',                       # 영문·숫자·_- 만. 한 번 쓴 id는 바꾸지 않는다(빈칸 id·채점 기록 키가 여기에 묶임).
#   qbase=107000,                   # 이 파일 자기 문항 번호 = qbase + 번호. 회차마다 겹치지 않게(100000 + 회차*1000).
#   quizpdf='/path/해설.pdf',       # 있으면 쪽마다 quiz/<id>/h1.jpg …
#   quiz=dict(title='쪽지시험 (…)', part='7회차', range='…', items=[dict(q=1, type='서술', ask=[...], ans=[...])]),  # 없어도 됨
#   books={'r06': ('/path/6편.pdf', 267)},   # 앱에 넣은 그 편 PDF와 쪽 수·순서·판형이 같은 파일, 첫 쪽 번호
#   blanks=[('r06', 1, 270, '답이 되는 말', {'after': '…', 'nth': 0, 'qr': 'r02'})],   # qr = 기존 편 묶음의 쪽지 문항에 걸 때
#   spans=[('r06', 1, 270, '첫 줄 글자', '끝 줄 글자', {'qr': ...})],
# )
import json, os, sys, zipfile, shutil
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

def patch(C):
    pid = C['id']; assert re.match(r'^[A-Za-z0-9_-]+$', pid)
    WD = f'/home/claude/work/patch_{pid}'; shutil.rmtree(WD, ignore_errors=True); os.makedirs(f'{WD}/pkg/data/quiz')
    books = {rk: (Book(path), first) for rk, (path, first) in C.get('books', {}).items()}
    bl = []; n = 0
    for spec in C.get('blanks', []):
        rk, q, lab, ph = spec[:4]; opt = spec[4] if len(spec) > 4 else {}
        B, L0 = books[rk]; i = lab - L0
        rs = [opt['rect']] if 'rect' in opt else B.find(i, ph, opt.get('after'), opt.get('nth', 0))
        n += 1
        b = dict(id=f'{pid}-{n:03d}', rk=rk, q=q, p=i, r=rs, k=rs, chk=False, note='')
        if opt.get('qr'): b['qr'] = opt['qr']
        bl.append(b)
    sp = []
    for spec in C.get('spans', []):
        rk, q, lab, a, z = spec[:5]; opt = spec[5] if len(spec) > 5 else {}
        B, L0 = books[rk]; i = lab - L0
        y0 = B.lineTop(i, a, opt.get('after')); y1 = B.lineBottom(i, z, opt.get('after'))
        s = dict(rk=rk, q=q, p=i, y=r4(y0 - 0.004), h=r4(y1 - y0 + 0.008))
        if opt.get('qr'): s['qr'] = opt['qr']
        sp.append(s)
    X = dict(v=1, id=pid, qbase=C['qbase'], quiz=C.get('quiz'), blanks=bl, qspans=sp)
    json.dump(X, open(f'{WD}/pkg/data/quiz/{pid}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    if C.get('quizpdf'): quiz_images(C['quizpdf'], f'{WD}/pkg/quiz/{pid}')
    out = f'{WD}/쪽지_{pid}.zip'
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_STORED) as z:
        for root, _, fs in os.walk(f'{WD}/pkg'):
            for f in fs:
                full = os.path.join(root, f); z.write(full, os.path.relpath(full, f'{WD}/pkg'))
    print('patch', pid, 'blanks', len(bl), 'spans', len(sp), 'items', len((C.get('quiz') or {}).get('items', [])), out, os.path.getsize(out))
    return out
