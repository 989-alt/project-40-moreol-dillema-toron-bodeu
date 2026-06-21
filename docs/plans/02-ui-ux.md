# UI/UX 설계 — 모럴 딜레마 토론 보드

## 디자인 브랜드: **Claude** (DESIGN.md)

DESIGN.md 선택 이유: 토픽이 "토론 / 진중한 분위기 / 교실 도덕 수업"이므로 Claude 브랜드의 **warm cream + serif 헤드라인 + 절제된 코랄** 조합이 가장 잘 어울림. 학교 게임형 토픽(피구·룰렛)이라면 더 밝은 톤을 골랐겠지만, 도덕 딜레마는 차분한 편집 톤이 적합. Linear는 보조 — 카드 리스트·관리 모달의 미니멀 정렬에만 참고.

## 색상 (Claude 토큰 직접 사용)
- `--canvas: #faf9f5` — 페이지 배경 (warm cream)
- `--ink: #141413` — 헤드라인·본문
- `--body: #3d3d3a` — 보조 본문
- `--muted: #6c6a64` — 캡션
- `--primary: #cc785c` — 코랄, 주요 CTA 1~2개에만
- `--primary-active: #a9583e`
- `--surface-card: #efe9de` — 카드 배경
- `--surface-cream-strong: #e8e0d2` — 강조 카드
- `--surface-dark: #181715` — 푸터, 결과 강조 박스
- `--hairline: #e6dfd8`
- **3색 표**: 찬성 `#5db872` (success), 반대 `#c64545` (error), 중립 `#6c6a64` (muted) — 색 + 텍스트 + 패턴(아이콘)으로 색맹 대응.

## 타이포 (구글 폰트 — Copernicus·StyreneB 무료 대체)
- 서브셋 import: `https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500&family=Inter:wght@400;500;600&display=swap`
- 서프 헤드라인 = Cormorant Garamond 400/500, letter-spacing -0.02em (Copernicus 대체)
- 본문/UI = Inter 400/500/600

대비 4.5:1 검증:
- `#141413` on `#faf9f5` → 명도차 ~17.7 ✓
- `#3d3d3a` on `#faf9f5` → ~11.4 ✓
- `#ffffff` on `#cc785c` → ~3.4 ✗ → **버튼 라벨은 700 weight + 텍스트 그림자 미사용 + 16px 이상으로 큰 텍스트 처리** (WCAG 3:1 허용)
- `#141413` on `#5db872` → ~9.0 ✓ (찬성 버튼은 다크 텍스트)
- `#ffffff` on `#c64545` → ~4.3 (large text 3:1 통과)

## 화면 구조 (단일 페이지 + 모달)

### Section 1: 헤더 (top-nav)
- 좌: 작은 spike-mark glyph + "모럴 딜레마 보드" 워드마크 (Cormorant 22px)
- 우: `[카드 관리]` `[Gemini 생성]` `[도움말]` — 텍스트 링크 + 아이콘 버튼 (서브 톤)

### Section 2: 메인 카드 (hero-band)
- `surface-card` 배경의 큰 카드. padding 48px. rounded 16px.
- 상단 배지: 카드 번호 `1 / 30`, 카테고리 칩 (예: "친구 관계"), `[편집]` 작은 버튼
- 중앙 헤드라인: 카드 상황 본문 (Cormorant 36~48px 반응형, line-height 1.25, max-width 720px 가운데)
- 하단: `← 이전` `다음 →` `🔄 표 초기화` 작은 버튼들

### Section 3: 3 투표 보드 (column 3-up)
- 동일 폭 3개 카드:
  - 찬성: 녹색 배경 + 체크 SVG + 카운트 (display-lg)
  - 반대: 적색 배경 + X SVG + 카운트
  - 중립: 회색 배경 + 점 SVG + 카운트
- 각 카드 = 큰 클릭 영역 (320×220px 데스크탑, 카운트 + 라벨 + 백분율)
- 호버 시 `transform: translateY(-2px)` + shadow (Claude는 호버 절제하지만 교실 TV 환경에서는 명확한 피드백 필요)
- 클릭 시 카운터 +1, +0.4s `scale(1.05)` 펄스 (`prefers-reduced-motion`이면 생략)

### Section 4: 막대 그래프
- 가로 막대 3개, label + 막대 + 백분율 + 표 수
- 막대 width: `transition: width 250ms ease-out`
- 막대 색: 위와 동일
- 총 표 수 캡션: "총 24표" (muted 13px)

### Section 5: 푸터
- `surface-dark` 풀폭 배너. 64px padding.
- 좌: spike-mark + "안전 안내" + 라인 (학생 응답 익명 / 외부 전송 없음 / 카드 풀만 로컬 저장)
- 우: "GitHub 보기" 텍스트 링크

### 모달 1: 카드 관리
- 리스트뷰 — 카드 30개 + 추가된 것. 각 행: 카테고리 칩, 본문 첫 60자, [편집] [삭제] 아이콘
- 상단: `[+ 새 카드]` `[JSON 가져오기]` `[JSON 내보내기]`
- 편집 폼: 본문 textarea (한글 안전 — composition event), 카테고리 select, [저장] [취소]

### 모달 2: Gemini로 카드 생성
- 학년 라디오 (3·4·5·6)
- 주제 키워드 input
- 카드 수 select (1~5)
- `[생성]` 버튼 (호출 중에는 disabled + "생성 중..." 라벨)
- 결과: 카드 풀 미리보기 — 각 카드 옆 체크박스 + ⚠ 민감 키워드 감지 시 빨간 경고
- 하단: `[선택한 카드 추가]` `[닫기]`

### 도움말 모달
- 사용 절차 1~5단계 짧게
- 안전 안내 한 번 더

## 접근성 체크리스트
- [x] 모든 색 대비 4.5:1 (버튼 라벨은 large text 3:1)
- [x] focus ring 코랄 색 + outline-offset 2px
- [x] aria-label: 아이콘 버튼 전부
- [x] keyboard: Tab 순서 = 시각 순서 = 헤더 → 카드 → 3 투표 → 막대 → 푸터
- [x] 단축키: `1` 찬성 / `2` 반대 / `3` 중립 / `←→` 카드 이동 / `R` 초기화 / `Esc` 모달 닫기 (도움말에 노출)
- [x] `prefers-reduced-motion: reduce` 처리 — 모든 transition 0.001s
- [x] 색맹: 3색 + 아이콘 + 위치(좌-중-우)로 구분
- [x] 글자 최소 16px, 본문 1.55 line-height
- [x] aria-live="polite" 막대 그래프 영역 — 표 변화 스크린리더 안내

## 반응형
- Mobile <768: 투표 카드 stack 1-up, 카드 본문 28px, 헤더 메뉴 압축 (햄버거 아닌 점 3개)
- Tablet 768~1024: 투표 카드 3-up 유지하되 padding 축소
- Desktop >1024: 정상 (max-w 1200px center)

## 컴포넌트 동작 (애니메이션)
- 카드 전환: `opacity` cross-fade 0.2s (slide 안 함 — 차분한 톤 유지)
- 투표 +1: `scale(1.05)` 0.4s 펄스
- 막대 너비 변경: 0.25s ease-out

## design.md vs ui-ux-pro-max 충돌 시
- 충돌 없음. ui-ux-pro-max의 "이모지 아이콘 금지" + "cursor-pointer 명시" + "focus state" 원칙은 design.md(Claude)와 함께 적용.
