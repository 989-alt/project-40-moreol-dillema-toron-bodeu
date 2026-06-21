# Day 40 · 모럴 딜레마 토론 보드 (도덕)

> 5~6학년 도덕 수업용 무기명 토론 보드. 상황 카드 30종 + 찬·반·중립 실시간 분포 + Gemini로 학년·주제 맞춤 카드 생성(교사 검수 후 채택).

**라이브**: https://989-alt.github.io/project-40-moreol-dillema-toron-bodeu/

![모럴 딜레마 보드 초기 화면](screenshots/01-initial.png)

## 무엇을 하나요?
교사가 TV에 띄우면 카드 한 장을 큰 글씨로 보여줍니다. 학생들이 손을 들면 교사가 찬·반·중립 버튼을 그 수만큼 탭하거나, 학생이 직접 한 명씩 나와서 탭합니다. 실시간 막대가 분포를 보여주고, 의견이 갈리는 이유를 토론합니다.

## 핵심 기능
- **카드 30장 사전 내장** — 친구 관계 / 학교 생활 / 가족 / 환경·동물 / 디지털·게임 / 공동체·정직 6개 카테고리, 각 5장.
- **무기명 3옵션 투표** — 찬성·반대·중립 큰 버튼(최소 200px×200px) + 키보드 단축키 `1` `2` `3`.
- **실시간 막대 그래프** — 막대 폭이 0.25s ease-out으로 부드럽게 갱신, 백분율 + 표 수 동시 표시.
- **카드 관리 (CRUD + JSON I/O)** — localStorage에 카드 풀 영속화, JSON으로 가져오기·내보내기로 다른 반과 공유.
- **Gemini로 학년·주제 카드 자동 생성** — 학년·키워드·카드 수 입력 → 후보 미리보기 → 교사가 체크박스로 검수 → 선택한 것만 카드 풀에 추가. **민감 키워드 자동 감지 + 경고 표시.**
- **단축키** — `1`/`2`/`3` 투표, `←`/`→` 카드 이동, `R` 표 초기화, `Esc` 모달 닫기.
- **접근성** — 색맹 대응(색+아이콘+위치), 대비 4.5:1, focus ring, `aria-live` 결과 안내, `prefers-reduced-motion` 존중.

## 절대 하지 않는 것
- 학생 이름·번호·표 기록 어떤 형태로도 저장·전송 ❌
- 외부 서버로 투표 전송 ❌ (투표는 메모리 휘발성, 카드 풀만 로컬 저장)
- 폭력·성·종교·정치·특정 인물 비방 키워드 자동 채택 ❌ (Gemini 결과 검수 화면에서 빨간 경고)

## 실행 방법
**브라우저로 바로**: 위 라이브 URL 클릭.

**로컬에서**:
```bash
git clone https://github.com/989-alt/project-40-moreol-dillema-toron-bodeu.git
cd project-40-moreol-dillema-toron-bodeu
python3 -m http.server 5180
# http://127.0.0.1:5180/
```

## Gemini API
- **공용 프록시 사용** — 모든 호출은 `https://gemini-proxy.1d1v.workers.dev`로 가며, **API 키는 이 코드·.env·커밋·로그 어디에도 없습니다**. 키는 Cloudflare Workers Secret으로만 보관됩니다.
- 모델: `gemini-2.5-flash`, `thinkingBudget: 0` (단순 생성이라 추론 토큰 불필요).
- 전송 데이터: 학년(3~6) · 주제 키워드 · 카드 수만. 학생 정보 포함 0.
- 호출 안전장치: 분당 12회/일 3000회 cap, 허용 origin만 통과.

## 스택
- 단일 `index.html` + vanilla CSS/JS, 빌드 단계 0, CDN 의존 0 (Google Fonts만 선택적 로드, 실패해도 시스템 폰트로 동작).
- 한국어 UI, 모바일·태블릿·데스크탑 반응형.

## 적용한 skill
- `brainstorming/SKILL.md` — MUST/SHOULD/MUST NOT 기능 분류.
- `ui-ux-pro-max/SKILL.md` — 접근성·터치 타깃·focus state·색 대비·hover 안정성 원칙.
- `senior-devops/SKILL.md` — 코드 품질·구조 원칙만 차용 (CI/CD는 무시).
- `webapp-testing/SKILL.md` + `scripts/with_server.py` — Playwright e2e 12개 시나리오.

## 디자인 시스템
- **Claude** (awesome-design-md) — warm cream canvas + Cormorant Garamond serif headlines + 절제된 coral CTA + dark navy footer. 도덕 토론의 차분한 분위기와 맞음.
- 보조: **Linear** (카드 리스트 미니멀 정렬에 참고).

## 테스트
- Playwright e2e 12 시나리오: 초기 렌더 / 투표 +1 / 막대 갱신 / 키보드 단축키 / 표 초기화 / 카드 이동 / 모달 열기·닫기 / 카드 추가·삭제 / localStorage 영속화 / 모바일 viewport / 콘솔·페이지 에러 0 / Gemini 모달 UI.
- 실행: `python3 scripts/with_server.py --server "python3 -m http.server 5180 --bind 127.0.0.1" --port 5180 -- python3 tests/e2e_test.py`

## 스크린샷
| 초기 화면 | 투표 후 | 결과 분포(모바일) |
|---|---|---|
| ![](screenshots/01-initial.png) | ![](screenshots/02-after-votes.png) | ![](screenshots/07-mobile.png) |

## 라이선스
교실 사용 자유. 학생 개인 정보를 어떤 형태로도 외부로 보내지 않습니다.
