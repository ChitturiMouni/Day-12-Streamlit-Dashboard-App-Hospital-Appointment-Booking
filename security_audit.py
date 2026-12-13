from pathlib import Path
import re
ROOT = Path(__file__).parent
PATTERNS = [re.compile(r"(?i)(api[_-]?key|password|secret)\\s*=\\s*['\"][^'\"]+['\"]"),
            re.compile(r"\\beval\\s*\\("), re.compile(r"\\bexec\\s*\\("),
            re.compile(r"shell\\s*=\\s*True")]
issues = []
for path in ROOT.rglob("*.py"):
    if ".venv" in path.parts or "__pycache__" in path.parts:
        continue
    content = path.read_text(encoding="utf-8")
    for pattern in PATTERNS:
        if pattern.search(content):
            issues.append(f"Potential risky pattern in {path.relative_to(ROOT)}: {pattern.pattern}")
if issues:
    print("\\n".join(issues))
    raise SystemExit(1)
print("Basic static security scan passed. This is not a full security assessment.")
