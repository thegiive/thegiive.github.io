"""Markdown posts added or modified since the merge-base with a git ref.

Deleted posts are left out. The comparison is the merge-base of `base` and
HEAD against the working tree, so a branch that is behind `base` is not
charged for commits that landed only on `base`.
"""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def merge_base(base):
    return subprocess.check_output(
        ["git", "merge-base", base, "HEAD"],
        cwd=ROOT,
        text=True,
    ).strip()


def changed_posts(base):
    start = merge_base(base)
    out = subprocess.check_output(
        [
            "git",
            "diff",
            "-z",
            "--name-status",
            "--find-renames",
            "--diff-filter=AMR",
            start,
            "--",
            "_posts",
        ],
        cwd=ROOT,
    )
    parts = out.split(b"\0")
    found = []
    i = 0
    while i < len(parts):
        status = parts[i].decode()
        if not status:
            i += 1
            continue
        if status[0] in ("R", "C"):
            if i + 2 >= len(parts):
                break
            path = parts[i + 2].decode()
            i += 3
        else:
            if i + 1 >= len(parts):
                break
            path = parts[i + 1].decode()
            i += 2
        if path.endswith(".md") and (ROOT / path).is_file():
            found.append(path)
    return found
