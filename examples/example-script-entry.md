---
id: SCR-0001
title: 복제 지연 점검 (예시)
status: approved
owner: DBA팀
engines: [aurora-mysql, percona-mysql]
engine_versions: "8.0"
environments: [dev, staging, production]
source_path: scripts/check_replication.py
version_or_hash: 예시값-실제해시로교체
approval_level: L0
last_verified_at: 2026-12-20
review_due_at: 2027-06-20
---

# 복제 지연 점검 (예시 항목 — 실제 스크립트로 교체할 것)

## 목적
리더/라이터 간 복제 지연과 복제 스레드 상태를 읽기 전용으로 확인한다.

## 사용법
`python3 check_replication.py --cluster <클러스터식별자> --threshold-seconds 30`

## 입력과 전제조건
- 필수 입력: 클러스터 식별자
- 사전 확인 조건: 대상 환경(dev/staging/production) 표시 확인
- 실행 금지 조건: 없음. 단, 프로덕션에서는 조회 부하를 고려해 1분 간격 이상으로 실행

## 필요한 권한
읽기 전용 조회 권한. 쓰기/관리 권한 불필요.

## 부작용
- 읽기/쓰기: 읽기 전용. 쓰기 경로 없음을 코드에서 확인함
- 변경 대상과 예상 행 수 산정 방법: 없음
- 잠금 종류와 예상 점유 시간: 없음
- 복제 지연 / 부하 영향: 상태 조회 수준으로 미미
- 실패 시 남는 중간 상태: 없음

## 안전장치
- dry-run: 해당 없음 (읽기 전용)
- 멱등성: 재실행 안전. 상태 변경 없음
- 롤백: 해당 없음
- 타임아웃과 중단 방법: 30초 타임아웃, Ctrl+C
- 중단 기준: 해당 없음

## 출력과 성공 판정
- 정상 출력 예시: `lag_seconds=2, replica_io=running, replica_sql=running`
- 성공 기준: 지연이 임계치 이하이고 두 스레드 모두 running
- 실패 신호: 스레드 stopped, 지연 임계치 초과, 접속 실패

## 검증 증거
- 테스트 환경과 데이터 규모: 예시 — 실제 검증 환경으로 교체
- 마지막 실제 사용 사례: 예시
- 알려진 제한사항: 엔진별 상태 컬럼 차이는 버전 업그레이드 시 재검증 필요

## 관련 링크
- 문의/knowledge: KB-0001 (예시)
