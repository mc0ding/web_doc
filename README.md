# web_doc

레위님 웹 문서 모음. GitHub Pages: https://mc0ding.github.io/web_doc/

- 문서 하나 = `<slug>/index.html` (+ 딸린 파일). **slug = 랜덤 8자**(소문자·숫자, 헷갈리는 l·o·0·1 뺌). 주소 = https://mc0ding.github.io/web_doc/<slug>/
- 문서 안에는 뒤로·목록 없음. 공유할 문서만 맨 위 「공유」(정식 주소 복사).
- 목록 = 맨 앞 `index.html`(비밀번호). 레포가 공개라 잠금은 목록 노출을 줄이는 용도일 뿐 접근 통제가 아니다.
- 새 문서: `_template/index.html` 복사 → meta 채움. 여기까지면 맥에만 있다(깃이 무시). 공유할 때만 `python3 tools/share.py <slug>` → commit · push.
- SHAMAR 문서 탭은 맥의 이 폴더를 직접 읽는다(cmux-remote server.js).
