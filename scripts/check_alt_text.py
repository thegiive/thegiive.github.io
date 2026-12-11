#!/usr/bin/env python3
"""Check alt text on posts that differ from a git base.

The rules are the ones used when alt text was added: an alt may be empty,
it must not be the image filename (or another filename-like label), and the
same non-empty alt is not reused for two figures in one post. Posts that
are not in the diff are not checked.
"""

import argparse
import re
import sys
from pathlib import Path

from changed_posts import changed_posts

ROOT = Path(__file__).resolve().parent.parent
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMAGE_EXT = re.compile(r"\.(?:webp|png|jpe?g|gif|svg|avif)$", re.IGNORECASE)
FILENAME_ALT = re.compile(
    r"^(?:image(?:-\d+)*|generated[-_ ]image.*|s__\d+.*)$",
    re.IGNORECASE,
)


def body_of(text):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1 :])
    return text


def visible_lines(text):
    in_code = False
    fence = ""
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            if not in_code:
                in_code = True
                fence = stripped[:3]
            elif stripped.startswith(fence):
                in_code = False
            continue
        if not in_code:
            yield line


def image_alt_field(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return ""
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            break
        line = lines[i]
        if not line.startswith("image_alt:"):
            continue
        rest = line[len("image_alt:") :].strip()
        if rest.startswith('"') and rest.endswith('"') and len(rest) > 1:
            return rest[1:-1].replace('\\"', '"')
        return rest
    return ""


def filename_like(alt, src):
    alt = alt.strip()
    if not alt:
        return False
    name = src.split("?", 1)[0].split("/")[-1]
    stem = name.rsplit(".", 1)[0] if "." in name else name
    if IMAGE_EXT.search(alt):
        return True
    if alt == name or alt == stem:
        return True
    return bool(FILENAME_ALT.match(alt))


def problems_in(text):
    found = []
    cover = image_alt_field(text)
    if filename_like(cover, ""):
        found.append(f"filename-like image_alt:{cover}")
    seen = {}
    for line in visible_lines(body_of(text)):
        for match in IMAGE.finditer(line):
            alt = match.group(1).strip()
            src = match.group(2)
            if filename_like(alt, src):
                found.append(f"filename-like alt:{alt}")
                continue
            if not alt:
                continue
            if alt in seen:
                found.append(f"duplicate alt:{alt}")
            else:
                seen[alt] = src
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args()
    files = changed_posts(args.base)
    hits = []
    for rel in files:
        found = problems_in((ROOT / rel).read_text())
        if found:
            hits.append((rel, found))
    print(f"checked {len(files)} changed posts")
    if hits:
        print(f"FAIL {len(hits)}")
        for rel, found in hits:
            print(f"{rel} {found}")
        return 1
    print("OK 0 alt problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
