---
name: dba-script-catalog
description: Register, explain, review, and retire DBA skills and scripts in a catalog with side effects, dry-run, idempotency, rollback, and verification evidence. Use when a script or skill itself is the subject. Do not use to execute production changes; route those to dba-inquiry-desk.
---

# DBA Script Catalog — A갈래 skill

DBA skill과 스크립트의 사용법·내용을 카탈로그로 정리한다.
목표는 "그 스크립트 아는 사람이 없어도 안전하게 쓸 수 있는가"다.

## 등록 절차

- 스크립트 원본을 직접 읽는다. 이름이나 기억으로 내용을 쓰지 않는다.
- `templates/script-entry.md` 양식으로 항목을 만든다. 필수 항목이 비면 등록하지 않는다.
- 부작용을 코드에서 확인한다. 쓰기 쿼리, DDL, 파일 삭제, 외부 호출, 권한 변경을
  각각 표시한다. "읽기 전용"이라고 쓰려면 쓰기 경로가 없음을 확인한 근거를 적는다.
- dry-run, 멱등성, 롤백 가능 여부를 확인한다. 없으면 "없음"이라고 적는다.
  없는 것을 있는 것처럼 적는 게 가장 위험하다.
- 실행 예시는 리터럴을 마스킹하고, 프로덕션 예시는 승인등급을 같이 적는다.
- 마지막 검증일과 검증한 환경(엔진/버전)을 적는다.

## 설명 절차 (script-explain)

- 목적, 입력, 출력, 부작용, 필요한 권한 순서로 설명한다.
- 코드에 없는 동작을 추측으로 설명하지 않는다. 확인 못 한 부분은 "미확인"으로 표시한다.
- 설명하다 발견한 위험(하드코딩된 호스트, 에러 무시, 무제한 DELETE 등)은
  설명과 별개로 위험 목록으로 분리해 보고한다.

## 점검 절차 (script-review)

- 아래를 순서대로 본다.
  - 대상 범위 제한이 있는가 (WHERE, LIMIT, 대상 클러스터 명시)
  - 실패 시 중간 상태가 남는가, 재실행하면 안전한가 (멱등성)
  - 잠금/부하 영향: 긴 트랜잭션, 풀 스캔, 메타데이터 락 가능성
  - 자격증명이 코드에 박혀 있는가
  - 로그에 개인정보나 쿼리 리터럴이 남는가
- 점검 결과는 "통과/조건부/반려"와 근거로 적는다. 근거 없는 통과는 없다.

## 유지 규칙

- 스크립트가 바뀌면 항목의 버전/해시와 검증일을 같이 갱신한다.
- 안 쓰는 스크립트는 지우지 말고 `status: deprecated`와 대체 항목을 적는다.
- 검증일 6개월 지난 항목은 재검증 전까지 "검증 오래됨" 표시를 단다.

## 검증 skill (엔진별)

- 자주 검증하는 엔진/대상마다 검증 절차를 skill로 굳힌다.
  구성은 접속 확인, 상태 점검(doctor), 실행(drive), 증거 수집, 정리(cleanup) 순서다.
- 검증 skill 자체를 한 번 끝까지 돌려 증명한 뒤에만 등록한다.
  증명에 실패한 검증 skill은 쓰지 않는다.
- agent용 CLI/스크립트는 아래를 갖추면 좋다.
  작은 명령 조합, 파괴적 동작의 `--dry-run`, JSON 같은 기계가 읽는 출력,
  다음 행동을 알려주는 에러 메시지, 풍부한 `--help`.
- 같은 수작업을 반복하게 되면 그 일을 하는 도구/skill을 만드는 것이 산출물이다.
  리뷰어는 그 도구를 다시 돌려 확인할 수 있어야 한다.
