"""Markdown posts added or modified relative to a git base.

Deleted posts are left out. The diff is the base tree against the working
tree, so a clean checkout compares the base to HEAD.
"""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def changed_posts(base):
    out = subprocess.check_output(
        [
            "git",
            "diff",
            "--name-status",
            "--find-renames",
            "--diff-filter=AMR",
            base,
            "--",
            "_posts",
        ],
        cwd=ROOT,
        text=True,
    )
    found = []
    for line in out.splitlines():
        if not line.strip():
            continue
        path = line.split("\t")[-1]
        if path.endswith(".md") and (ROOT / path).is_file():
            found.append(path)
    return found
