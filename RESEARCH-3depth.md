# 3뎁스 조사 기록 — 무엇을 확인했고, 무엇을 적용했고, 무엇을 안 했는가

조사일: 2026-12-20. 원본 영상을 직접 열어 설명란과 스크립트 패널까지 확인했다.
자동 생성 자막이라 고유명사 오인식이 섞여 있어, 철자는 원출처로 대조했다.

## 1뎁스: 원본 영상

- IT덕후 「AI 공부 하지말고, 챗GPT 딱 3가지만 세팅하세요」
  https://youtu.be/1cio5JT9oHw
- 챕터: 컴퓨터 사용 / Chrome 확장 / 원격제어 / 권한 설정 / 커넥터 /
  AGENTS.md / 레퍼런스 / 기록 / 업무 나누기 / 서브에이전트 / Open API /
  20:28 포테토 모드로 허위보고 줄이기
- 같은 채널의 다른 글(맥미니로 AI에게 일 맡기는 법, it-dukhu.com)에서도
  컴퓨터 유즈, 서브에이전트, 커넥터, 업무 규칙 누적이 반복되는 주제임을 확인했다.
  "고칠 때마다 규칙으로 적어 두면 다음부터 그대로 한다"가 이 채널의 핵심 주장이다.

## 2뎁스: 포테토가 무엇인가

- 포테토는 Lauren Tan(@poteto)의 핸들이다. Cursor, Meta, Netflix를 거친 엔지니어.
- 그녀의 작업 방식을 묶은 오픈소스 플러그인이 **pstack**이고,
  핵심 입구가 **/poteto-mode**다. MIT 라이선스, cursor/plugins 저장소에 있다.
- 한국어 정리 글(shnea.kr, 2026-12-17 기준 공식 문서 정리)로 구조를 먼저 확인했다.
  플레이북 22개, 원칙 24개, 보조 스킬 수십 개.

## 3뎁스: 원문 확인

공식 저장소 cursor/plugins의 pstack 원문을 직접 읽었다.

- `skills/poteto-mode/SKILL.md`: 목표 재진술과 가장 작은 변경부터,
  원칙을 이름으로 밝히고 바꾼 결정을 적기, 플레이북 단계를 할 일 목록에 복사,
  자율성 규칙, 서브에이전트 기본값, 증거/추정/추측 라벨을 붙이는 보고 방식.
- `docs/guide/08-principles.md`: 원칙 24개. Prove It Works, Explain the Number,
  Encode Lessons in Structure, Build the Lever 등.
- `docs/guide/06-verify-and-ship.md`: 완료 기준을 첫 프롬프트에 판정 가능하게,
  실제 결과물로 검증, benchmark-checklist 7문항, 검증 skill 생성/유지,
  판단하는 agent는 만든 agent가 아니어야 한다는 규칙.

## 다른 영상·프롬프트·skill 생태계

- Matt Pocock의 skills (grill-me / grill-with-docs): 결정 트리를 가지마다
  인터뷰로 풀고, 코드로 답할 수 있는 건 묻지 않으며, 확정된 용어와 결정을
  문서(GLOSSARY/ADR)에 바로 남기는 방식. 다른 영상에서도 pstack과 함께
  양대 skill 생태계로 다뤄지는 것을 확인했다.
- Agent Skills 표준(agentskills.io, Anthropic에서 시작해 개방 표준):
  SKILL.md frontmatter의 name/description이 필수이고 name은 폴더명과 같아야 하며,
  description이 곧 트리거다. 단계적 로딩(progressive disclosure)으로
  메타데이터만 먼저 읽고 본문과 참조 파일은 필요할 때 읽는다.
- Codex 기준: AGENTS.md는 항상 읽히는 짧은 규칙, skill은 필요할 때 불러오는 절차.
  레포 skill은 `.agents/skills/`에 둔다. AGENTS.md는 전역→레포→하위 폴더로 겹쳐 읽힌다.

## 적용한 것

- 모든 SKILL.md에 표준 frontmatter(name/description, 트리거와 비사용 조건 포함) 추가.
  검증 스크립트도 frontmatter를 검사하도록 바꿨다. (Encode Lessons in Structure)
- AGENTS.md 7장 신설: 목표 재진술, 가장 작은 변경, 플레이북 단계 복사, skip 표시,
  좋은 요청 다섯 가지, 원칙 이름으로 밝히기.
- dba-verifier에 Prove It Works, 판정 불가(inconclusive) 표기,
  측정 수치 7문항, 적대적 교차 리뷰(interrogate) 추가.
- dba-inquiry-desk에 grill 방식 추가. 사실은 한 번에, 결정은 가지마다,
  질문에는 추천 답을 같이.
- dba-script-catalog에 엔진별 검증 skill과 agent용 CLI 기준 추가.
- README에 설치 위치(.agents/skills)와 단계적 로딩 설명 추가.

## 일부러 적용하지 않은 것

- 포테토 모드의 자율성("되돌릴 수 있으면 묻지 말고 진행")을 프로덕션 변경에
  그대로 가져오지 않았다. DBA는 승인 경계가 먼저다. L0~L1에만 적용한다.
- 다중 모델 리뷰 패널 기본값은 비용이 커서 상시 적용하지 않는다.
  L3 이상과 설계가 갈릴 때만 적대적 리뷰를 쓴다.
- Cursor 전용 기능과 모델 이름 지정은 회사 환경이 확정되기 전이라 넣지 않았다.
- 플레이북 22개를 통째로 복제하지 않았다. DBA 분류 체계(A/B)와 겹치는
  조사·버그·성능·배송 흐름은 이미 skill 안에 있고, 나머지는 DBA 업무 밖이다.

## 직접 확인으로 확정/추가된 것

- 영상 제목은 「AI 공부 끝, 챗GPT 딱 3가지만 세팅하세요」이고,
  챕터 표기는 한글 포테토가 아니라 영문 poteto mode다.
- 영상 발언과 원출처가 일치한다. poteto는 Lauren Tan의 닉네임에서 온
  플러그인 모드 이름이고, 별도 프롬프트 문장을 주는 구간이 아니다.
  핵심은 실행 증거를 요구하는 규칙과 수치·근거를 요구하는 습관이다.
- 영상에서 추가로 가져와 적용한 것: 기록 세 층(원본/요약본/업무 규칙),
  세션 시작 시 규칙과 요약본 먼저 읽기, 같은 실수 반복 시 원인 분석 후
  규칙에 추가하기, 외부 발송과 중요 파일 삭제 전 확인.
- Open API 구간은 특정 도구 이름 없이 개념 설명 수준이라 적용할 항목이 없었다.
