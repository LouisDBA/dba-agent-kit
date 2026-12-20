#!/usr/bin/env python3
"""DBA Agent Kit 검증: 필수 파일, 양식 필수 항목, 분류 코드 일관성, 민감정보 패턴."""
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "README.md", "AGENTS.md", "taxonomy.yaml", "CHECKLIST-회사적용.md",
    "skills/dba-classifier/SKILL.md",
    "skills/dba-script-catalog/SKILL.md",
    "skills/dba-inquiry-desk/SKILL.md",
    "skills/dba-knowledge-capture/SKILL.md",
    "skills/dba-verifier/SKILL.md",
    "agents/dba-router.md", "agents/dba-skill-librarian.md",
    "agents/dba-inquiry-agent.md", "agents/dba-verifier-agent.md",
    "templates/script-entry.md", "templates/inquiry-intake.md",
    "templates/knowledge-entry.md", "templates/approval-request.md",
    "templates/approvers.yaml", "templates/evidence-packet.md",
    "examples/classification-tests.md",
    "examples/example-script-entry.md", "examples/example-inquiry.md",
]

# 양식/예시에 반드시 있어야 하는 문자열
REQUIRED_STRINGS = {
    "templates/script-entry.md": ["dry-run", "멱등성", "롤백", "부작용", "last_verified_at"],
    "templates/inquiry-intake.md": ["환경", "엔진", "최근 변경", "검증 방법"],
    "templates/knowledge-entry.md": ["증상", "원인", "재발 방지", "last_verified_at"],
    "templates/approval-request.md": ["롤백", "중단 기준", "승인 유효 범위"],
    "templates/evidence-packet.md": ["before_state", "after_state", "not_checked"],
    "AGENTS.md": ["L0", "L4", "승인자도", "미확인"],
}

SECRET_PATTERNS = [
    r"(?i)(password|passwd|api[_-]?key|secret|token)\s*[:=]\s*\S+",
    r"AKIA[0-9A-Z]{16}",
    r"-----BEGIN (RSA |EC )?PRIVATE KEY-----",
]


def main(root: Path) -> int:
    errors, warnings = [], []

    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            errors.append(f"필수 파일 없음: {rel}")

    for rel, needles in REQUIRED_STRINGS.items():
        p = root / rel
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8")
        for n in needles:
            if n not in text:
                errors.append(f"{rel}: 필수 항목 '{n}' 없음")

    # taxonomy 코드가 테스트/skill에서 참조되는지, 없는 코드를 쓰는지
    tax = (root / "taxonomy.yaml").read_text(encoding="utf-8") if (root / "taxonomy.yaml").is_file() else ""
    codes = set(re.findall(r"^\s{6}([a-z-]+):", tax, re.M))
    if not codes:
        errors.append("taxonomy.yaml에서 세부 분류 코드를 찾지 못함")
    used = set()
    for p in root.rglob("*.md"):
        for m in re.findall(r"[AB]-(?:asset|inquiry)/([a-z-]+)", p.read_text(encoding="utf-8")):
            used.add(m)
    unknown = used - codes
    if unknown:
        errors.append(f"taxonomy에 없는 분류 코드 사용: {sorted(unknown)}")

    # SKILL.md frontmatter (Agent Skills 표준: name은 폴더명과 일치, description 필수)
    for skill_dir in sorted((root / "skills").iterdir()):
        f = skill_dir / "SKILL.md"
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8")
        m = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---", text)
        if not m:
            errors.append(f"{f.relative_to(root)}: frontmatter(name/description) 없음")
        else:
            if m.group(1) != skill_dir.name:
                errors.append(f"{f.relative_to(root)}: name이 폴더명과 다름")
            if len(m.group(2)) > 1024:
                errors.append(f"{f.relative_to(root)}: description 1024자 초과")

    # 승인자 빈칸은 경고 (회사에서 채울 것)
    appr = root / "templates/approvers.yaml"
    if appr.is_file() and "TODO" in appr.read_text(encoding="utf-8"):
        warnings.append("approvers.yaml에 TODO 빈칸이 남아 있음 (회사 적용 전 채울 것)")

    # 민감정보 패턴
    for p in list(root.rglob("*.md")) + list(root.rglob("*.yaml")):
        text = p.read_text(encoding="utf-8")
        for pat in SECRET_PATTERNS:
            if re.search(pat, text):
                errors.append(f"{p.relative_to(root)}: 민감정보로 보이는 패턴 발견")

    # 분류 테스트 케이스 수
    tests = root / "examples/classification-tests.md"
    if tests.is_file():
        n = len(re.findall(r"^\| \d+ \|", tests.read_text(encoding="utf-8"), re.M))
        if n < 20:
            errors.append(f"분류 테스트 케이스 부족: {n}개 (20개 이상 필요)")
        else:
            print(f"분류 테스트 케이스: {n}개")

    for w in warnings:
        print(f"경고: {w}")
    if errors:
        for e in errors:
            print(f"오류: {e}")
        print(f"실패: 오류 {len(errors)}건")
        return 1
    print("통과: 필수 파일, 양식 항목, 분류 코드 일관성, 민감정보 패턴 검사 완료")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
