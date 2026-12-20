# 증거 패킷 양식

완료 보고는 요약문이 아니라 이 패킷으로 받는다.
"완료했습니다" 한 줄은 보고가 아니다.

```yaml
task_id:
classification:          # 예: B-inquiry/schema-change
approval_level:          # L0~L4
target:                  # 환경 / 클러스터 / DB
requested_action:
approved_scope:          # 승인받은 범위. 실제 작업이 이 안에 있었는가
approver:                # 이름과 승인 시각, 기록 링크
script_id:
script_version_or_hash:
executor:
started_at:
finished_at:
exit_code:
before_state:            # 변경 전 지표/상태
after_state:             # 변경 후 지표/상태
success_criteria:
verification_method:
verification_result:     # 확인됨 / 미확인 / 반증됨
side_effects_checked:    # 복제 지연, 에러율, 잠금 등 확인한 것
not_checked:             # 확인 못 한 것. 비워 두지 말고 명시한다
rollback_needed:
remaining_risks:
evidence_links:          # 원본 로그/대시보드/티켓으로 돌아갈 수 있는 링크
record_links:            # 카탈로그/knowledge 항목 링크
```

## 표현 규칙

- 확인함: 직접 조회한 사실. 근거를 붙인다.
- 추정함: 근거는 있으나 직접 확인 안 함.
- 확인 못 함: 접근 불가, 정보 부족.
- 부분 완료: 일부 대상만 완료. 남은 대상을 적는다.
- "정상입니다", "영향 없습니다", "승인받았습니다"는
  지표/비교/기록이 붙을 때만 쓸 수 있다.
