# DBA Agent Kit — 회사 적용용

> 보안 주의: 이 레포는 공개 템플릿이다. 실제 승인자 이름, 사내 클러스터/링크, 자격증명을 채운 버전은 공개 레포에 push하지 말고 회사 내부 레포에만 둔다.

참고 영상 「AI 공부 하지말고, 챗GPT 딱 3가지만 세팅하세요」(IT덕후)을
DBA 업무에 맞게 번역한 패키지다. 핵심은 새 기능을 외우는 게 아니라,
**매일 하는 일을 agent가 반복할 수 있게 규칙·기록·승인 경계를 파일로 남기는 것**이다.

## 영상에서 가져온 것, DBA로 바꾼 것

| 영상 요소 | DBA 번역 |
|---|---|
| 3가지 세팅: 컴퓨터 사용 / Chrome 확장 / 원격제어 | 실행 수단은 회사 정책이 허용한 것만. 이 패키지는 수단이 아니라 **무엇을 맡길지**를 정한다 |
| 권한 설정 (매번 묻지 않게) | 반대로 DBA는 **등급별로 묻는 지점을 고정**한다. 읽기 전용은 묻지 않고, 프로덕션 변경은 반드시 묻는다 (`AGENTS.md` 승인 등급 L0~L4) |
| 커넥터 (Gmail, Drive) | 사내 위키·티켓·모니터링·레포 연결. 단, 연결 전에 분류와 마스킹 규칙이 먼저다 |
| 업무 규칙 AGENTS.md | 이 패키지의 `AGENTS.md`가 그 자리다. 레포 루트에 복사해서 쓴다 |
| 레퍼런스 (잘된 예시를 주고 시키기) | `examples/`의 예시 2개가 기준점이다. 새 항목은 예시와 같은 모양으로만 등록한다 |
| 기록이 중요한 이유: AI는 잊는다 | 문의가 끝나면 knowledge로, 스크립트를 고치면 카탈로그로 **반드시 되돌려 적는다**. 대화에만 남긴 건 없는 것으로 친다 |
| 맡길 업무 나누기 | 크게 2갈래로 나눈다. 아래 분류가 전부다 |
| 서브에이전트 동시 작업 | 라우터 1 + 전문 agent 2 + 검증 agent 1. 검증은 작성자와 분리한다 |
| 허위보고 줄이기 (poteto mode) | `dba-verifier` skill: 실행했다고 말하려면 증거(출력·링크·수치)가 있어야 한다. 증거 없으면 "미확인"으로 적는다 |

## 크게 두 가지

### A. Skill / Script 자산 (`A-asset`)
DBA가 쓰는 skill과 스크립트의 사용법·내용을 정리한다.
"이 스크립트 뭐 하는 거야", "새 스크립트 등록해줘", "사용법 문서 만들어줘"가 여기다.
담당: `dba-skill-librarian` agent + `dba-script-catalog` skill

### B. Inquiry / Knowledge (`B-inquiry`)
DBA에게 들어오는 문의의 지식, 승인자, 반드시 넣어야 하는 항목을 다룬다.
"이 쿼리 느려요", "인덱스 추가 승인해주세요", "장애 원인 봐주세요"가 여기다.
담당: `dba-inquiry-agent` + `dba-inquiry-desk` skill

둘 다 아닌 것(잡담, 일반 질문)은 분류하지 않고 그냥 답한다.
둘 다 걸리는 것(예: 문의 해결하다 새 스크립트가 생김)은 **B로 시작해 A로 마감**한다.
문의 기록에 스크립트 링크를 남기고, 스크립트 항목에 문의 링크를 남긴다.

## 파일 구성

```
dba-agent-kit/
  AGENTS.md                  회사 레포 루트에 복사할 전역 규칙
  taxonomy.yaml              분류 코드의 원본 (사람과 agent 공용)
  skills/
    dba-classifier/          분류 skill (모든 요청의 입구)
    dba-script-catalog/      A갈래: 스크립트 등록·설명·점검
    dba-inquiry-desk/        B갈래: 문의 접수·필수항목·승인 라우팅
    dba-knowledge-capture/   끝난 문의를 knowledge로 굳히기
    dba-verifier/            허위보고 방지 검증
  agents/
    dba-router.md            분류만 하는 agent
    dba-skill-librarian.md   A갈래 전문 agent
    dba-inquiry-agent.md     B갈래 전문 agent
    dba-verifier-agent.md    검증 전용 agent
  templates/
    script-entry.md          스크립트 카탈로그 항목 양식
    inquiry-intake.md        문의 접수 양식 (필수 항목 포함)
    knowledge-entry.md       knowledge 항목 양식
    approval-request.md      승인 요청 양식
    approvers.yaml           승인자 매트릭스 (회사 값으로 채울 것)
    evidence-packet.md       완료 보고 증거 패킷 양식
  examples/
    classification-tests.md  분류 테스트 24케이스 (정답 포함)
    example-script-entry.md  작성 예시
    example-inquiry.md       작성 예시
  scripts/validate_kit.py    양식·필수항목·링크 검증
  CHECKLIST-회사적용.md       회사에 넣기 전 채워야 할 빈칸 목록
```

## 쓰는 순서

1. `CHECKLIST-회사적용.md`의 빈칸(승인자, 레포 경로, 허용 커넥터)부터 채운다.
   빈칸인 채로 agent에게 프로덕션 일을 맡기지 않는다.
2. `AGENTS.md`를 작업 레포 루트에 두고, `skills/`와 `templates/`를 같은 레포에 넣는다.
3. 모든 요청은 `dba-classifier`로 먼저 분류한다. 분류 결과 한 줄
   (`A-asset/script-register, L1` 같은 형태)을 답 맨 앞에 적는다.
4. 작업이 끝나면 기록을 남긴다. A면 카탈로그 항목, B면 knowledge 항목.
   기록 없는 완료 보고는 완료가 아니다.
5. `python3 scripts/validate_kit.py .` 로 양식이 깨지지 않았는지 확인한다.

## 일부러 비워 둔 것

회사 내부 승인자 이름, 클러스터 목록, 사내 링크, 실제 스크립트 내용은
지어내지 않았다. `templates/approvers.yaml`과 체크리스트에 빈칸으로 표시했다.
그 빈칸을 채우는 게 회사 적용의 첫 작업이다.

## 설치 위치와 skill 표준

- 이 kit의 SKILL.md는 Agent Skills 표준(agentskills.io)을 따른다.
  frontmatter의 `name`은 폴더명과 같고, `description`이 트리거이며
  언제 쓰지 않는지도 적혀 있다. 본문과 참조 파일은 필요할 때만 읽힌다.
- Codex 기준 레포 skill 위치는 `.agents/skills/`다.
  회사 레포에 넣을 때 `skills/` 폴더를 `.agents/skills/`로 복사하면 된다.
  개인용은 `~/.agents/skills/`에 둔다.
- AGENTS.md는 항상 읽히는 짧은 규칙, skill은 필요할 때 불러오는 절차다.
  둘을 섞지 않는다. AGENTS.md가 길어지면 절차를 skill로 내린다.
- 조사 근거와 적용/미적용 판단은 `RESEARCH-3depth.md`에 있다.
