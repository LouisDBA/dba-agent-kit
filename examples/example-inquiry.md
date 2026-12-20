# 예시: 문의 접수 → 분석 → knowledge 마감

실제 문의가 아니라 양식 사용법을 보여주는 예시다.

## 1. 들어온 문의 (원문)
"주문 조회가 느려요. 빨리 봐주세요."

## 2. 분류 (dba-router 출력)
```yaml
primary: B-inquiry/slow-query
secondary: []
engine: unknown
environment: unknown
action: read
approval_level: L0
confidence: low
missing_information: [환경, 엔진/버전, 대상 클러스터, 마스킹된 쿼리, 발생 시각, 영향 범위, 최근 변경]
sensitive_data_found: false
next_agent: dba-inquiry-agent
```
→ 분석 시작 전에 빠진 항목을 한 번에 모아 묻는다.

## 3. 필수 항목이 채워진 뒤
- 환경 production, Aurora MySQL 8.0, 대상 클러스터 식별자 확인
- 마스킹된 쿼리와 fingerprint, p95 2.3s (14:00~14:10 KST), 평소 0.2s
- 최근 변경: 같은 날 13:30 애플리케이션 배포

## 4. 분석 규칙 적용
- 증상(느림)과 원인 후보를 분리한다. 배포 이후인지, 데이터 증가인지,
  실행계획 변화인지를 증거로 가른다.
- 기존 knowledge에서 같은 fingerprint 패턴을 먼저 찾는다.
- 조치안은 즉시 조치와 근본 조치로 나눠 비용·위험과 함께 제시한다.
  인덱스 추가가 필요해지면 그때부터 B-inquiry/schema-change, L3 승인 절차로 넘어간다.

## 5. 마감
- 해결 후 knowledge 항목을 만들거나 기존 항목 발생 이력에 추가한다.
- 증거 패킷에 before/after 지표, 검증 방법, 확인 못 한 것을 적는다.
- 새 점검 스크립트가 생겼으면 A갈래 카탈로그에 등록하고 양쪽 링크한다.
