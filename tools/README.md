# 교재 묶음 만드는 스크립트 (2편에서 쓴 것)

교재 PDF·이미지는 저장소에 올리지 않는다. 스크립트만 둔다. 경로(/home/claude/in, /home/claude/work)는 작업할 때 맞춰 고친다.

순서: extract_hl.py(목차 형광펜 사각형 꺼내기) → build.py --img(쪽 그림·OCR 줄·글자 경계·목차) → blanks.py(쪽지시험 답 키워드 위치) → finish.py(rNN.json 완성, 쪽지시험 해설 그림) → zip.

주의: 플렉슬에서 한 글자만 톡 찍은 형광펜(두문자 표시 등)은 길이 0인 선이라 렌더러가 그리지 않는다. build.py가 아주 짧은 선으로 바꿔서 그린다. 새 편을 만들 때 이 부분을 빼지 말 것.

## 3편부터: tools/round (공통) + tools/rNN/finish.py (편별 설정)
1. `python3 tools/round/build.py <편 PDF> rNN <첫 쪽 번호> "제N편 제목" --img` → /home/claude/work/rNN/pkg 에 쪽 그림·rNN_words.json·stage1.json
2. `python3 tools/rNN/finish.py` → rNN.json(목차 다듬기·두 줄 제목 r2·빈칸·답 범위·쪽지·학자) + 해설 그림
3. `cd /home/claude/work/rNN/pkg && zip -qr -0 ../교재_rNN.zip data pages quiz`
- 쪽지 문항의 답이 다른 편 쪽에 있으면 빈칸·답 범위에 qr:'r03' 처럼 문항이 속한 편을 적는다(4회차 4~7번 → 4편 쪽).
- quiz.part 를 적으면 문항 이름이 「4회차 6번」처럼 나온다(없으면 「제2편 1번」).
- 5편(r05): 받은 PDF 끝 4쪽(263~266쪽)이 제6편 표지·기출·고득점 앞부분이라 그대로 넣고, finish.py 끝에서 제6편 편 제목(lv0)·기출(lv1)을 덧붙인다. 6편 묶음(267쪽~)을 만들 때 편 제목이 두 번 나오지 않게 볼 것.
- **쪽지시험 추가 파일(2026-11-22~)**: 교재 묶음을 다시 만들지 않고 tools/round/patch.py로 「쪽지_<id>.zip」(data/quiz/<id>.json + quiz/<id>/h*.jpg)을 만든다. 사용자는 「묶음 파일 넣기」로 넣는다. id는 영문·숫자(예 q07, q03b), 한 번 쓴 id는 바꾸지 않는다. 자기 문항 번호 = qbase + 번호(qbase = 100000 + 회차*1000; 같은 회차 보충이면 다른 qbase를 쓰지 말고 qr로 기존 문항에 건다). 빈칸 위치를 찾을 교재 PDF는 앱에 넣은 그 편과 쪽 수·순서·판형이 같아야 한다.
- **6~11편(r06~r11, 2026-12-26)**: 사용자가 보낸 편별 PDF(6·8·9편은 2개, 11편은 3개)를 편 단위로 이어 붙여 /home/claude/in/bNN.pdf로 만든 뒤 build.py → tools/r06_11/finish.py rNN. 쪽지시험·빈칸 없음(쪽지는 추가 파일). 6편은 CH_START=0(편 제목·기출은 r05 끝에 이미 있음), 7·9편은 표지 바로 다음 쪽이 기출. 7편 408쪽 「제5장 팀 평가」는 OCR에 「제5」가 없어 직접 넣음. build.py 장 제목 정규식을 「제\d+장」으로 고침(11편 제10~20장). 이 PDF들은 필기가 PDF 주석(Ink)으로 들어 있어 쪽 그림에 함께 찍힌다. 학자: 목차에 이름·그림 캡션 사진·회색 형광펜(Ink 0.43,0.45,0.47 불투명도 0.3) 밑 이름으로 골랐다. 시험 tests/r06_11_test.py.
