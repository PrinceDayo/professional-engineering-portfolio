"""Offline repository checks: local Markdown links and synthetic CSV fixtures."""
from pathlib import Path
import csv
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]

def check(root):
    errors = []
    for path in root.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if "://" in target or target.startswith(("#", "mailto:")):
                continue
            relative = unquote(target.split("#", 1)[0])
            if relative and not (path.parent / relative).exists():
                errors.append(f"{path.relative_to(root)}: missing {relative}")
    for path in (root / "powershell-automation").glob("sample-*.csv"):
        with path.open(newline="", encoding="utf-8") as stream:
            rows = list(csv.reader(stream))
        if not rows or any(len(row) != len(rows[0]) for row in rows):
            errors.append(f"{path.name}: inconsistent CSV columns")
    return errors

if __name__ == "__main__":
    errors = check(ROOT)
    print("\n".join(errors) if errors else "Portfolio checks passed")
    sys.exit(bool(errors))
