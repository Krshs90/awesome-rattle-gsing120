#!/usr/bin/env python3
"""Validate awesome-rattle README entries.

Checks, offline:
- list entries under category headings follow
  `- [Name](https://...) - Description.`
- descriptions end with a period
- no duplicate URLs (fragments count as distinct)
- required categories exist

Exit 0 clean, 1 findings, 2 unreadable file.
"""
import re
import sys

ENTRY = re.compile(r"^- \[([^\]]+)\]\((https?://[^)\s]+)\) - (.+)$")
REQUIRED = ["Official", "Tools", "Learn", "Contract templates", "Community"]


def check(text):
    findings = []
    seen = {}
    categories = []
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("## "):
            categories.append(line[3:].strip())
            continue
        if not line.startswith("- "):
            continue
        m = ENTRY.match(line)
        if not m:
            findings.append(f"{lineno}: malformed entry: {line[:80]}")
            continue
        _name, url, desc = m.groups()
        if not desc.rstrip().endswith("."):
            findings.append(f"{lineno}: description must end with a period")
        if url in seen:
            findings.append(
                f"{lineno}: duplicate URL {url} (first on line {seen[url]})"
            )
        else:
            seen[url] = lineno
    for cat in REQUIRED:
        if cat not in categories:
            findings.append(f"missing category: {cat}")
    return findings, len(seen)


def main(argv):
    path = argv[1] if len(argv) > 1 else "README.md"
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"awesome-rattle check: cannot read {path}: {e}")
        return 2
    findings, count = check(text)
    for f in findings:
        print(f"[ERROR] {path}:{f}")
    if findings:
        print(f"awesome-rattle check: {len(findings)} problem(s), {count} entries")
        return 1
    print(f"awesome-rattle check: OK, {count} entries, format and URLs clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
