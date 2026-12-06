#!/usr/bin/env python3
"""Check post descriptions that differ from a git base.

Fails when a changed description is outside 120–200 characters, does not end
on sentence punctuation, has unbalanced quotes or brackets, contains markup
or a URL, starts like a list, a spoken intro, or 「上一篇」, or has double
spaces, bold markers, or a trailing ellipsis.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "_posts"
PAIRS = [("「", "」"), ("『", "』"), ("（", "）"), ("(", ")"), ("“", "”")]
CLOSERS = set("」』”’\"）)")


def front_matter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i]
    return None


def description_of(text):
    fm = front_matter(text)
    if not fm:
        return ""
    for i, line in enumerate(fm):
        if not line.startswith("description:"):
            continue
        rest = line[len("description:") :].strip()
        if rest.startswith('"'):
            buf = [rest]
            if rest.endswith('"') and len(rest) > 1 and not rest.endswith('\\"'):
                raw = rest[1:-1]
            else:
                for nxt in fm[i + 1 :]:
                    buf.append(nxt.strip())
                    if nxt.rstrip().endswith('"') and not nxt.rstrip().endswith('\\"'):
                        break
                raw = " ".join(buf)
                if raw.startswith('"') and raw.endswith('"'):
                    raw = raw[1:-1]
            return raw.replace('\\"', '"')
        return rest
    return ""


def balance(text):
    problems = []
    for opener, closer in PAIRS:
        if text.count(opener) != text.count(closer):
            problems.append(f"{opener}{closer}:{text.count(opener)}/{text.count(closer)}")
    if text.count('"') % 2:
        problems.append('":odd')
    opens = text.count("‘")
    closes = 0
    for i, ch in enumerate(text):
        if ch == "’" and not (i > 0 and text[i - 1].isalnum()):
            closes += 1
    if opens != closes:
        problems.append(f"‘’:{opens}/{closes}")
    return problems


def end_ok(text):
    trimmed = text.rstrip("".join(CLOSERS))
    return bool(trimmed) and trimmed[-1] in "。！？.!?"


DOTTED = re.compile(r"[A-Za-z0-9_]\. [A-Za-z]")
DOTTED_EXT = re.compile(
    r"^(?:md|ai|com|club|io|org|net|js|py)\b", re.IGNORECASE
)


def normalize_prose(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"^>\s*", "", text, flags=re.M)
    text = re.sub(r"^#{1,6}\s*", "", text, flags=re.M)
    return re.sub(r"\s+", " ", text).strip()


def body_of(text):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1 :])
    return text


def dotted_problems(desc, post_text, is_en):
    found = []
    body = normalize_prose(body_of(post_text))
    for match in DOTTED.finditer(desc):
        rest = desc[match.end() - 1 :]
        if is_en and not DOTTED_EXT.match(rest):
            # A spaced dot that is not a file or domain token is a sentence boundary
            # when the source also has that space.
            if match.group(0) in body:
                continue
        found.append(f"split name:{match.group(0)}")
    return found


def contiguous_problem(desc, post_text):
    body = normalize_prose(body_of(post_text))
    needle = normalize_prose(desc)
    if needle and needle not in body:
        return "not a contiguous substring of the post"
    return None


def problems(text):
    found = []
    if not (120 <= len(text) <= 200):
        found.append(f"length:{len(text)}")
    if text and not end_ok(text):
        found.append(f"ending:{text[-1]!r}")
    if "---" in text:
        found.append("contains ---")
    if "{%" in text or "%}" in text:
        found.append("contains {%")
    if re.search(r"(作者|Author|關鍵字|Keywords)\s*[:：]", text):
        found.append("author or keywords")
    if text.rstrip().endswith((",", "，")):
        found.append("trailing comma")
    if "](" in text:
        found.append("markdown link")
    if re.search(r"https?://", text):
        found.append("url")
    stripped = text.lstrip()
    if stripped.startswith(("-", "*")):
        found.append("leading list marker")
    if "**" in text:
        found.append("bold marker")
    if text.rstrip().endswith(("…", "...")):
        found.append("trailing ellipsis")
    if "  " in text:
        found.append("double space")
    if stripped.startswith(("嗨", "大家好", "上一篇")):
        found.append("spoken or previous-post opening")
    found.extend(balance(text))
    return found


def problems_for_post(desc, post_text, rel):
    found = problems(desc)
    extra = contiguous_problem(desc, post_text)
    if extra:
        found.append(extra)
    found.extend(dotted_problems(desc, post_text, rel.endswith(".en.md")))
    return found


def changed_files(base):
    out = subprocess.check_output(
        ["git", "diff", "--name-only", base, "--", "_posts"],
        cwd=ROOT,
        text=True,
    )
    files = []
    for rel in out.split():
        if not rel.endswith(".md"):
            continue
        current = (ROOT / rel).read_text()
        try:
            previous = subprocess.check_output(
                ["git", "show", f"{base}:{rel}"], cwd=ROOT, text=True
            )
        except subprocess.CalledProcessError:
            previous = ""
        if description_of(current) != description_of(previous):
            files.append(rel)
    return files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args()
    files = changed_files(args.base)
    hits = []
    for rel in files:
        post_text = (ROOT / rel).read_text()
        desc = description_of(post_text)
        found = problems_for_post(desc, post_text, rel)
        if found:
            hits.append((rel, found, desc[:120]))
    print(f"checked {len(files)} changed descriptions")
    if hits:
        print(f"FAIL {len(hits)}")
        for rel, found, preview in hits:
            print(f"{rel} {found}")
            print(f"  {preview}")
        return 1
    print("OK 0 rule failures")
    return 0


if __name__ == "__main__":
    sys.exit(main())
