#!/usr/bin/env python3
"""Fail if any post FAQ answer still contains overflow from the article body."""

import re
import sys
from pathlib import Path

POSTS = Path(__file__).resolve().parent.parent / "_posts"
MARKERS = ("---", "關於作者", "延伸閱讀", "![")


def front_matter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i]
    return None


def answers(fm_lines):
    found = []
    in_faq = False
    for line in fm_lines:
        if re.match(r"^faq:\s*$", line):
            in_faq = True
            continue
        if in_faq and line and not line[0].isspace() and not line.startswith("-"):
            in_faq = False
        if not in_faq:
            continue
        match = re.match(r'\s+answer:\s*"(.*)"\s*$', line)
        if match:
            found.append(match.group(1).replace('\\"', '"'))
    return found


def main():
    hits = []
    for path in sorted(POSTS.glob("*.md")):
        fm = front_matter(path.read_text())
        if not fm:
            continue
        for answer in answers(fm):
            present = [marker for marker in MARKERS if marker in answer]
            if present:
                hits.append((path.name, present, answer[:160]))
    if hits:
        print(f"FAIL {len(hits)} faq answers")
        for name, present, preview in hits:
            print(f"{name} {present}")
            print(f"  {preview}")
        return 1
    print("OK 0 faq answers contain ---, 關於作者, 延伸閱讀, or ![")
    return 0


if __name__ == "__main__":
    sys.exit(main())
