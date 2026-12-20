---
id: SCR-0000
title:
status: draft            # draft | reviewed | approved | deprecated | blocked
owner:                   # 유지보수 담당 역할/팀
engines: []              # 예: aurora-mysql, percona-mysql, aurora-postgresql, documentdb, mongodb
engine_versions:
environments: []         # dev | staging | production
source_path:             # 원본 레포 경로. 코드는 여기에 복사하지 않는다
version_or_hash:
approval_level: L0       # 이 스크립트 실행 시 기본 승인등급
last_verified_at:
review_due_at:
---

# <스크립트 이름>

## 목적
<!-- 한 문단. 무엇을, 왜 하는가 -->

## 사용법
<!-- 명령어와 필수/선택 입력. 리터럴은 마스킹 -->

## 입력과 전제조건
- 필수 입력:
- 사전 확인 조건:
- 실행 금지 조건: <!-- 복제 지연 임계치, 피크 시간, 백업 중 등 -->

## 필요한 권한
<!-- 최소 권한. 읽기 전용인지, 쓰기/관리 권한이 필요한지 -->

## 부작용
- 읽기/쓰기:
- 변경 대상과 예상 행 수 산정 방법:
- 잠금 종류와 예상 점유 시간:
- 복제 지연 / 부하 영향:
- 실패 시 남는 중간 상태:

## 안전장치
- dry-run: <!-- 있음/없음, 기본값인지, dry-run으로 확인 가능한 것 -->
- 멱등성: <!-- 재실행 안전 여부와 보장 방법 -->
- 롤백: <!-- 가능 여부, 방법, 가능 시간 범위, 데이터 손실 여부 -->
- 타임아웃과 중단 방법:
- 중단 기준: <!-- 복제 지연, 에러율 등 숫자로 -->

## 출력과 성공 판정
- 정상 출력 예시:
- 성공 기준:
- 실패 신호:

## 검증 증거
- 테스트 환경과 데이터 규모:
- 마지막 실제 사용 사례:
- 알려진 제한사항:

## 관련 링크
- 문의/knowledge:
- 대체 항목 (deprecated인 경우):
