# 6~11편(r06~r11) 묶음 완성. 쪽지시험은 넣지 않는다(쪽지는 추가 파일로).
# 먼저 편마다: python3 ../round/build.py <편 PDF> rNN <첫 쪽> "제N편 제목" --img
#  - 6편은 CH_START=0 으로 돌린다(267쪽이 편 표지가 아니라 본문 중간. 편 제목·기출은 r05 끝에 이미 있음).
#  - 편 PDF는 사용자가 보낸 파일을 편 단위로 이어 붙인 것(/home/claude/in/b06.pdf …).
# 사용: python3 tools/r06_11/finish.py r06 [r07 …]
import sys, os, json, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'round'))
from finish import finish

def S(g, s, items):
    return dict(g=g, s=s, items=[dict(n=n, k=k, t=t, p=p) for (n, k, t, p) in items])

CFG = {
 'r06': dict(first=267, last=363, nm='제6편', drop_top=True, scholars=[
   S('개발관리 관련 이론', '고득점 답안포인트', [
     ('J. Barney', '바니', '자원기반관점(RBV) – 내부 육성으로 핵심역량 확보', [267])]),
   S('교육훈련', '제1장 교육훈련', [
     ('Katz', '카츠', '관리자에게 필요한 기술 – 전문적·인간적·개념적 기술(1955)', [286]),
     ('Michael J. Marquardt', '마쿼트', '액션러닝(AL)의 핵심요소', [293]),
     ('Kirkpatrick', '커크패트릭', '교육훈련 평가 4단계 – 반응·학습·행동·결과(1959)', [300]),
     ('Goldstein', '골드스타인', '교육훈련 타당성 평가 – 훈련·전이·조직내·조직간 타당성', [301])]),
   S('경력개발', '제2장 경력개발', [
     ('Leach', '리치', '개인의 경력욕구 형성과정', [308]),
     ('E. Schein', '샤인', '경력 닻(career anchor) – 개인의 경력욕구 유형', [309]),
     ('Hall', '홀', '경력단계 – 연령별 경력단계(1975)', [310]),
     ('Levinson', '레빈슨', '성인발달모형', [311]),
     ('J. Collins', '짐 콜린스', '적합한 사람을 버스에 태운다(인재 확보·유지)', [321]),
     ('Schneider', '슈나이더', 'ASA 이론(유인-선발-퇴출)', [322]),
     ('K. Lewin', '레빈 (커트 레빈)', '변화의 3단계 모델 – 해빙·변화·재동결', [323]),
     ('Blau', '블라우', '사회적 교환관계', [327]),
     ('Maslow', '매슬로', '욕구단계설', [338]),
     ('Peter', '피터', '피터의 원리(The Peter Principle) – 무능력 수준까지 승진', [340])]),
   S('조직개발', '제3장 조직개발', [
     ('Porras & Silver', '포라스 & 실버', '조직개발로 겪는 인식변화 – 알파·베타·감마 변화(1991)', [355])]),
 ]),
 'r07': dict(first=364, last=422, nm='제7편', exam_page=365,
   headadd=[(408, 2, '제5장 팀 평가', 0.1193, 0.4785, 0.18, 0.0143)],
   scholars=[
   S('평가 관련 이론', '고득점 답안포인트', [
     ('Simon', '사이먼', '제한된 합리성 모형(bounded rationality model)', [366])]),
   S('개인 평가', '제4장 개인 평가 – 목표관리법(MBO)', [
     ('Peter Drucker', '피터 드러커', 'MBO 등장배경 – 목표에 의한 관리', [395]),
     ('E. A. Locke', '로크', '목표설정이론 – 목표의 난이도·구체성·참여', [395]),
     ('McGregor', '맥그리거', 'Y이론 – MBO의 인간관', [395]),
     ('Bandura', '반두라', '자기효능감(self-efficacy, 1977)', [397])]),
   S('평가제도의 신 경향', '제7장', [
     ('Berry, Cadwell & Fehrmann', '베리·캐드웰·페르만', '평가면담의 BEER 원칙(1993) – 행동·영향·기대·결과', [416])]),
 ]),
 'r08': dict(first=423, last=515, nm='제8편', scholars=[
   S('보상관리 개념', '제1장 보상관리 및 임금관리의 개념', [
     ('Milkovich & Newman', '밀코비치 & 뉴먼', '보상(Compensation)의 개념·임금수준 결정의 전략적 대안', [426, 442]),
     ('Belcher', '벨처', '보상에 대한 거래차원(1974)', [433, 434])]),
   S('임금의 공정성', '제2장 임금의 공정성 (14회 기말 첨삭에서 차별화로 꼽은 학자 포함)', [
     ('Adams', '아담스', '공정성 이론 – Input·Output 비교, 불공정 해소', [429, 435]),
     ('Festinger', '페스팅거', '인지부조화 이론 – 공정성 이론의 바탕', [429]),
     ('Homans', '호먼스', '사회적 교환이론', [429]),
     ('Barnard', '바나드', '조직균형론 – 유인과 공헌의 균형', [435]),
     ('Thibaut & Walker', '티보 & 워커', '절차 공정성 – 과정 통제(Voice)', [436]),
     ('Leventhal', '레벤탈', '절차 공정성 6규칙 – 일관성·편견억제·정확성·수정가능성·대표성·윤리성', [437]),
     ('Greenberg', '그린버그', '조직 공정성 – 대인·정보 공정성', [437]),
     ('Bies & Moag', '비스 & 모아그', '상호작용 공정성(1986)', [437]),
     ('Colquitt', '콜킷', '조직 공정성의 4요인 측정', [437])]),
   S('임금체계·성과급', '제4~6장', [
     ('K. Lewin', '레빈', '3단계 모델 – 임금직무체계 개선에 활용', [460]),
     ('McGregor', '맥그리거', 'Y론에 입각한 성과배분', [471]),
     ('Spencer & Spencer', '스펜서 & 스펜서', '역량 – 역량급의 바탕', [489])]),
   S('복리후생', '제9장 복리후생 관리', [
     ('Robert Owen', '로버트 오웬', '온정주의 기반의 근로자 처우', [492]),
     ('Maslow', '매슬로', '욕구단계설 – 복리후생의 근거', [500]),
     ('Stanley M. Nealey', '닐리', '복리후생 선호 연구', [501]),
     ('Vroom', '브룸', '기대이론의 유인가(Valence)', [501]),
     ('Herzberg', '허즈버그', '2요인 이론 – 위생요인으로서의 복리후생', [510]),
     ('Mondy & Noe', '몬디 & 노', 'EAP의 구체적인 내용', [511])]),
 ]),
 'r09': dict(first=516, last=614, nm='제9편', exam_page=517, scholars=[
   S('근로시간 관리', '제1장', [
     ('Atkinson', '앳킨슨', '유연한 기업 모형 – 수량적·기능적·재무적 유연성', [528])]),
   S('동기부여', '제3장 동기부여 – 내용이론·과정이론', [
     ('Maslow', '매슬로', '욕구단계설', [539, 540]),
     ('Alderfer', '알더퍼', 'ERG 이론', [540]),
     ('Herzberg', '허즈버그', '2요인 이론', [540]),
     ('McGregor', '맥그리거', 'XY 이론', [541]),
     ('McClelland', '맥클리랜드', '성취욕구이론', [541]),
     ('Adams', '아담스', '공정성 이론', [541, 542]),
     ('Locke', '로크', '목표설정이론', [535, 542]),
     ('Vroom', '브룸', '기대이론', [542])]),
   S('스트레스 관리', '제4장', [
     ('F. Luthans', '루탄스', '스트레스의 중요성 – 보이지 않는 살인마', [545]),
     ('Karasek', '카라섹', '직무 요구-통제 모형(JD-C)', [545, 549]),
     ('Selye', '셀리에', '스트레스의 유형 – 순기능(eustress)·역기능(distress)', [548]),
     ('G. W. Evans', '에반스', '사회적 밀도와 스트레스', [551]),
     ('J. C. Quick & J. D. Quick', '퀵 & 퀵', '스트레스 관리의 개인적 측면(1984)', [553])]),
   S('노사관계', '제5장 노사관계', [
     ('Dunlop', '던롭', '노사관계 시스템(IRS)', [557]),
     ('C. Kerr', '커', '세계 노사관계의 4대 유형', [562]),
     ('Walton & McKersie', '월튼 & 맥커시', '단체교섭의 구성요소 – 분배적·통합적·태도구성적·내부조직적 교섭', [588]),
     ('Anthony', '앤서니', '의사결정 참가의 수준', [601]),
     ('McGregor', '맥그리거', 'Y이론적 경영참가', [611])]),
 ]),
 'r10': dict(first=615, last=646, nm='제10편', scholars=[
   S('이직관리 관련 이론', '고득점 답안포인트', [
     ('March & Simon', '마치 & 사이먼', '조직균형이론 – 이직 의사결정', [618]),
     ('Barnard', '바나드', '조직균형론 – 유인과 공헌', [618]),
     ('Pfeffer', '페퍼', '자원의존이론(RDT)', [618]),
     ('J. Barney', '바니', '자원기반관점(RBV)', [619])]),
 ]),
 'r11': dict(first=647, last=806, nm='제11편', scholars=[
   S('성과주의·윤리', '제1~2장', [
     ('Barney', '바니', '자원기반관점 – 성과주의 인사관리', [650]),
     ('Barnard', '바나드', '조직균형론에 따른 윤리적 HRM 이해', [664])]),
   S('국제·여성·비정규직', '제5~7장', [
     ('Williamson', '윌리엄슨', '거래비용이론(TCT)', [685]),
     ('Perlmutter', '펄뮤터', 'EPRG 모형 – 본국·현지·지역·세계 중심(1969)', [689]),
     ('Beck-Gernsheim', '벡-게른스하임', '벡-게른스하임 명제(여성 노동)', [697]),
     ('Claudia Goldin', '클라우디아 골딘', '여성 경제활동 연구(2023 노벨 경제학상)', [701]),
     ('Lepak & Snell', '레팩 & 스넬', 'HR architecture – 인력 구성형태별 다차원적 집합', [712])]),
   S('핵심인재·승계·저성과자', '제8~11장', [
     ('Rothwell', '로스웰', '승계 계획의 수준(1~5세대)', [725]),
     ('Max Ringelmann', '링겔만', '링겔만 효과 – 집단 규모와 생산성', [731]),
     ('Peter F. Drucker', '피터 드러커', '고령인력 관련 언급', [738])]),
   S('역량·지식경영', '제12~13장', [
     ('Spencer & Spencer', '스펜서 & 스펜서', '역량 빙산모델(Iceberg model)', [748]),
     ('Sparrow', '스패로', '역량의 세 가지 차원(KSA)', [749]),
     ('Polanyi', '폴라니', '지식의 유형 – 암묵지·형식지', [756])]),
   S('QWL·조직문화', '제16~19장', [
     ('Walton', '월튼', 'QWL의 구성요인', [776]),
     ('Schein', '샤인', '조직문화의 수준', [789]),
     ('Ouchi', '오우치', 'Z이론 – A·J·Z형 조직', [793]),
     ('Quinn', '퀸', '경쟁가치 모델(competing value model)', [795])]),
 ]),
}

def run(rk):
    c = CFG[rk]; f = c['first']
    R = finish(dict(rk=rk, first=f, book=f'/home/claude/in/b{rk[1:]}.pdf', title=c['nm'],
                    range=f"{c['nm']} ({f} ~ {c['last']}쪽)", exam='', quiz=None, blanks=[], spans=[],
                    scholars=c['scholars']))
    H = R['heads']
    if c.get('drop_top'):      # 6편: 편 제목·기출은 r05 끝(263·265쪽)에 이미 있다
        H = [h for h in H if not (h['lv'] in (0, 1) and h['w'] == 0)]
    if c.get('exam_page'):     # 표지 뒷면 없이 바로 기출이 나오는 편
        for h in H:
            if h['lv'] == 1 and h['w'] == 0: h['p'] = c['exam_page'] - f
    for (p, lv, t, x, y, w, hh) in c.get('headadd', []):
        H.append(dict(p=p - f, lv=lv, t=t, x=x, y=y, w=w, h=hh))
    for h in H:                # OCR 쉼표·세로줄
        h['t'] = re.sub(r'^(\d+),\s*', r'\1. ', h['t']).replace(' |형', ' I형')
    H.sort(key=lambda h: (h['p'], h['lv'] > 1, h['y']))
    for k, h in enumerate(H): h['id'] = 'h%03d' % k
    R['heads'] = H
    json.dump(R, open(f'/home/claude/work/{rk}/pkg/data/{rk}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(rk, 'heads', len(H), 'scholars', sum(len(g['items']) for g in R['scholars']))

for rk in sys.argv[1:]: run(rk)
