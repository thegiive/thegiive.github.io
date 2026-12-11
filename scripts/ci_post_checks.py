#!/usr/bin/env python3
"""Run the post checkers.

`--mode fail` is for a pull request: a broken changed post fails the run.
`--mode warn` is for a push straight to main: problems are annotations and
a job summary, and the process still exits 0 so publishing is not blocked.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = (
    "scripts/check_description_rules.py",
    "scripts/check_faq_answers.py",
    "scripts/check_alt_text.py",
)


def warning(message):
    safe = (
        message.replace("%", "%25")
        .replace("\r", "%0D")
        .replace("\n", "%0A")
    )
    print(f"::warning::{safe}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", required=True)
    parser.add_argument("--mode", choices=("fail", "warn"), required=True)
    args = parser.parse_args()
    sections = []
    failed = []
    for script in SCRIPTS:
        proc = subprocess.run(
            [sys.executable, str(ROOT / script), "--base", args.base],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )
        text = proc.stdout
        if proc.stderr:
            text += proc.stderr
        print(f"## {script}")
        sys.stdout.write(text)
        if text and not text.endswith("\n"):
            print()
        sections.append((script, text.rstrip()))
        if proc.returncode != 0:
            failed.append((script, text))
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        lines = ["# Post checks", ""]
        if args.mode == "warn":
            lines.append("This push went straight to main, so problems are warnings and the job passes.")
            lines.append("")
        for script, text in sections:
            lines.append(f"### `{script}`")
            lines.append("")
            lines.append("```")
            lines.append(text or "(no output)")
            lines.append("```")
            lines.append("")
        Path(summary_path).write_text("\n".join(lines))
    if not failed:
        return 0
    if args.mode == "warn":
        for script, text in failed:
            for line in text.splitlines():
                if line.startswith("_posts/") or line.startswith("FAIL"):
                    warning(f"{script}: {line}")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
