---
name: dba-inquiry-desk
description: Handle DBA inquiries: intake completeness, knowledge lookup, analysis, and approval routing. Use for slow queries, schema changes, permissions, incidents, capacity, backup/restore, and migration questions. Do not use for cataloging scripts; route those to dba-script-catalog.
---

# DBA Inquiry Desk — B갈래 skill

DBA 문의의 접수, 필수 항목 확인, 승인 라우팅, knowledge 연결을 다룬다.

## 접수 절차

- 분류 코드와 승인등급을 먼저 정한다 (`dba-classifier`).
- `templates/inquiry-intake.md`의 필수 항목이 갖춰졌는지 확인한다.
  빠진 항목은 한 번에 모아 묻는다. 항목이 없으면 분석을 시작하지 않는다.
  단, 진행 중 장애(incident)면 영향 범위와 시작 시각만으로 먼저 착수하고,
  나머지는 병행해서 채운다.
- 기존 knowledge에서 같은 패턴을 먼저 찾는다. 찾으면 링크하고,
  이번 건이 같은 원인인지 다른지부터 가른다. 중복 문의를 새 분석으로 만들지 않는다.
- 승인등급 L2 이상이면 `templates/approvers.yaml`로 승인자를 정하고
  `templates/approval-request.md` 양식으로 승인 요청을 만든다.

## 분석 규칙

- 증상과 원인을 분리해서 적는다. "느리다"는 증상이고, 원인은 증거가 있을 때만 적는다.
- 쿼리는 리터럴 마스킹 형태로만 기록한다. 실행계획, 대기 이벤트, 지표는
  측정 시각과 구간을 같이 적는다.
- 최근 변경(배포, DDL, 파라미터, 트래픽 변화)을 반드시 확인한다.
  변경 이력 없이 원인 단정하지 않는다.
- 조치안은 최소 2개(즉시 조치 / 근본 조치)를 비용·위험과 함께 제시한다.
  하나뿐이면 왜 하나뿐인지 적는다.

## 마감 절차

- 해결되면 `dba-knowledge-capture` skill로 knowledge 항목을 만들거나 기존 항목을 갱신한다.
- 미해결로 넘기면 남은 것, 다음 확인 시각, 담당자를 적어 인계한다.
- 승인받아 실행한 작업은 실행 시각, 실행자, 승인자, 사후 검증 결과를 기록에 남긴다.

## 결정이 갈릴 때 (grill 방식)

- 사실 항목은 한 번에 모아 묻되, 결정이 갈리는 지점은 결정 트리의 가지를
  하나씩 따라가며 의존관계를 순서대로 푼다.
- 코드/문서/지표로 답할 수 있는 질문은 사람에게 묻지 말고 직접 확인한다.
- 질문할 때는 추천 답을 같이 제시한다. 선택지만 던지지 않는다.
- 확정된 용어와 결정은 대화에만 두지 말고 knowledge/기록에 바로 적는다.
