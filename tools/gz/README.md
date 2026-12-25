# 구조화 자료 파일 (2026-12-26)
강사 구조화 자료(편마다 한 장, 가로 A4 PDF)를 앱의 「구조」 탭·크게 보기·백지 복원용 파일로 만든다.
- 파일 형식: 쪽지 추가 파일과 같은 틀(data/quiz/gz.json + quiz/gz/sNN.jpg). qbase 999000, 문항·빈칸 없음, struct 필드만. 「묶음 파일 넣기」로 넣고 드라이브에는 쪽지_gz.zip으로 보관된다.
- struct: [{pyeon, img, w, h, chapters:[{no, t, box, tbox}], kws:[{ch, t, box, q?}]}], box는 그림 비율 [x,y,w,h]. q는 목차 찾기용 다른 글자(예 M&A).
- 키워드 → 목차 연결은 앱(app.html gzMatch/gzResolve)에서 한다. match.py는 같은 규칙의 파이썬판(확인용).
- 순서: extract.py(PDF 글자층에서 장·키워드 뽑기, 경로는 /home/claude/in2/gz/) → build_pkg.py → cd pkg && zip -qr -0 ../구조화자료.zip data quiz
- 구조화 자료는 1~10편만 있음(11편 없음, 사용자 확인).
