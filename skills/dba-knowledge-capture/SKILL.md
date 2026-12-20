---
name: dba-knowledge-capture
description: Turn a finished DBA inquiry or incident into a reusable knowledge entry with symptoms, evidenced cause, diagnosis steps, and recurrence prevention. Use when closing any B-inquiry work.
---

# DBA Knowledge Capture — 기록 skill

끝난 문의를 다음 사람이 재사용할 수 있는 knowledge로 굳힌다.
기록이 없으면 같은 문의를 처음부터 다시 푼다. 이 skill이 그 낭비를 막는다.

## 만드는 시점

- 문의가 해결됐을 때, 장애가 종료됐을 때, 승인 작업이 끝났을 때.
- 해결 못 했어도 원인 후보를 좁혔으면 "미해결" 상태로 남긴다.

## 작성 규칙

- `templates/knowledge-entry.md` 양식을 쓴다. 필수 항목이 비면 완성으로 치지 않는다.
- 제목은 검색어로 쓴다. 증상 키워드 + 엔진 + 대상을 넣는다.
  예: "Aurora MySQL 복제 지연 급증 — 긴 트랜잭션 원인"
- 원인에는 증거를 링크한다. 증거 없는 원인은 "추정"으로 표시한다.
- 재발 방지 조치가 있으면 담당자와 기한을 적는다. 없으면 "없음"과 이유를 적는다.
- 관련 스크립트가 생겼으면 A갈래 카탈로그 항목을 만들고 서로 링크한다.
- 개인정보, 쿼리 리터럴, 자격증명은 넣지 않는다.

## 중복 관리

- 새 항목 전에 같은 증상의 기존 항목을 찾는다.
- 같은 원인이면 새 항목을 만들지 말고 기존 항목에 발생 이력을 추가한다.
- 원인이 다르면 새 항목을 만들고, 기존 항목과 구분되는 증상을 한 줄 적는다.
