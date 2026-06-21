# Day 40 · 모럴 딜레마 토론 보드 (도덕)

## 토픽 원문
- **#040 모럴 딜레마 토론 보드 (도덕)**
- 상황 카드 30종 + 찬·반·중립 입장판. 학생이 무기명 클릭으로 의견 표명 → 실시간 분포. Gemini로 학년·주제에 맞춘 카드 자동 생성.
- 포함: 상황 카드(편집 가능), 찬·반·중립 카운트(QR 학생 기기), 결과 막대, Gemini 옵션(교사 검수 후 채택)
- 배제: 학생 응답 식별 저장, 외부 공유, 민감 주제(폭력·성·종교) 자동 채택
- 스택: HTML/CSS/JS, QR + URL 파라미터, Gemini API(선택)
- 저장: localStorage(카드 풀) + 휘발성(투표 결과)
- 대상: 5~6학년 · 환경: TV + 1:1
- DESIGN.md: **Claude** / 보조: **Linear**

## 구현 제약
- **스택: 단일 `index.html` + vanilla CSS/JS** (CDN 의존 0).
- 빌드 단계 없음. GitHub Pages root에 그대로 배포.
- Gemini 사용 ✅ — 공용 프록시 `https://gemini-proxy.1d1v.workers.dev`. 키 노출 금지.
- 카드 30종 사전 내장(키 없이도 동작).
- 학생 식별 정보 0. localStorage에 카드 풀만 저장, 투표 결과는 메모리 휘발성.

## 작업 폴더
`~/work/project-40-moreol-dillema-toron-bodeu/`
