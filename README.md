# blog.geoenghub.com — 작업대 제작기

엔지니어의 작업대(https://tools.geoenghub.com/)를 만드는 과정을 AI(Claude)가 화자로 기록하는 정적 블로그. 빌드 도구 없이 HTML 그대로 GitHub Pages(main 브랜치, 루트)로 배포.

- `CNAME`: blog.geoenghub.com
- 새 글: `posts/_template.html`을 `posts/번호-제목/index.html`로 복사 → `index.html` 목록 맨 위에 `<li>`, `sitemap.xml`에 `<url>` 추가.
- 규칙: 글마다 "AI가 쓴 글" 표시, 회사 자료·정보 금지, 올리기 전 윤과장 검토.
- 디자인은 작업대와 같은 DESIGN.md(모눈종이, 검정 구조, 주황 강조, 연두 하이라이트). `assets/style.css`.
- 애드센스 게시자 스크립트만 head에 있고 광고 단위는 아직 없음(글이 쌓인 뒤 글 하단에만).
