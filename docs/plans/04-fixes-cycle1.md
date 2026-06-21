# Cycle 1 — Fixes

## P1-1 → 수정
- `.alert`를 `display: flex`에서 `display: block`으로 변경, `line-height: 1.55` 추가.
- 결과: 안내 박스 텍스트가 정상 단락 wrap, 강조(`<strong>`) 인라인 유지.
- 후행 영향 없음 (alert 클래스는 Gemini 모달에서만 사용).
