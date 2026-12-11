#!/usr/bin/env python3
"""Fail if any post FAQ answer still contains overflow from the article body."""

import argparse
import re
import sys
from pathlib import Path

from changed_posts import changed_posts

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "_posts"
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
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--base",
        help="Only check posts added or modified relative to this git ref.",
    )
    args = parser.parse_args()
    if args.base:
        paths = [ROOT / rel for rel in changed_posts(args.base)]
    else:
        paths = sorted(POSTS.glob("*.md"))
    hits = []
    for path in paths:
        fm = front_matter(path.read_text())
        if not fm:
            continue
        for answer in answers(fm):
            present = [marker for marker in MARKERS if marker in answer]
            if present:
                hits.append((path.relative_to(ROOT).as_posix(), present, answer[:160]))
    if hits:
        print(f"FAIL {len(hits)} faq answers")
        for name, present, preview in hits:
            print(f"{name} {present}")
            print(f"  {preview}")
        return 1
    scope = "changed posts" if args.base else "posts"
    print(f"checked {len(paths)} {scope}")
    print("OK 0 faq answers contain ---, 關於作者, 延伸閱讀, or ![")
    return 0


if __name__ == "__main__":
    sys.exit(main())
