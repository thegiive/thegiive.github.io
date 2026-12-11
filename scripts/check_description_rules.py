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

from changed_posts import changed_posts, merge_base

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
    return bool(trimmed) and trimmed[-1] in "。！.!"


DOTTED = re.compile(r"[A-Za-z0-9_]\. [A-Za-z]")
DOTTED_EXT = re.compile(
    r"^(?:md|ai|com|club|io|org|net|js|py)\b", re.IGNORECASE
)


def normalize_prose(text):
    # Drop images completely. Converting links first would leave "!alt".
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<!\*)\*(?!\*)([^*]+)(?<!\*)\*(?!\*)", r"\1", text)
    text = re.sub(
        r"(?<![A-Za-z0-9])_([^_\n]+)_(?![A-Za-z0-9])", r"\1", text
    )
    text = re.sub(r"[\u200b\u200c\u200d\u2060\ufeff]", "", text)
    text = re.sub(r"^>\s*", "", text, flags=re.M)
    text = re.sub(r"^#{1,6}\s*", "", text, flags=re.M)
    return re.sub(r"\s+", " ", text).strip()


# A space after full-width punctuation is stray. Comparisons ignore it so a
# sentence that only had a blank line in the post still matches.
PUNCT_SPACE = re.compile(r"([，。！？、：；「」『』（）》】〉]) +")


def squeeze_punct_space(text):
    return PUNCT_SPACE.sub(r"\1", text)


def _line_kind(stripped):
    """Return how a line breaks a section, or None if it stays inside one.

    Blank lines do not break a section. An image, heading, list, quote,
    table, question line, or code fence does.
    """
    if not stripped:
        return None
    if stripped.startswith("```") or stripped.startswith("~~~"):
        return "fence"
    if "![" in stripped:
        return "image"
    if stripped == "---" or re.match(r"^#{1,6}\s+", stripped):
        return "boundary"
    if stripped.startswith((">", "|", "{%", "<")):
        return "boundary"
    if re.match(r"^[-*]\s+", stripped) or re.match(r"^\d+\.\s+", stripped):
        return "boundary"
    if re.match(r"^\*\*\d+\.", stripped):
        return "boundary"
    if stripped in ("目錄", "Table of contents", "TL;DR", "TLDR"):
        return "boundary"
    if re.search(r"[？?]\s*$", stripped) and "。" not in stripped and "！" not in stripped:
        return "boundary"
    return None


def paragraphs_of(body):
    """One section: prose separated only by blank lines.

    An image, heading, list, quote, table, question line, or code fence
    starts a new section and is not included.
    """
    chunks = []
    buf = []
    in_code = False
    fence = ""

    def flush():
        if buf:
            cleaned = normalize_prose("\n".join(buf))
            if cleaned:
                chunks.append(cleaned)
            buf.clear()

    for line in body.splitlines():
        stripped = line.strip()
        if in_code:
            if fence and stripped.startswith(fence):
                in_code = False
                fence = ""
            continue
        kind = _line_kind(stripped)
        if kind == "fence":
            flush()
            in_code = True
            fence = "~~~" if stripped.startswith("~~~") else "```"
            continue
        if kind == "image":
            parts = re.split(r"!\[[^\]]*\]\([^)]*\)", line)
            for i, part in enumerate(parts):
                if part.strip():
                    buf.append(part)
                if i != len(parts) - 1:
                    flush()
            continue
        if kind == "boundary":
            flush()
            continue
        buf.append(line)
    flush()
    return chunks


def body_of(text):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1 :])
    return text


def _exception_names(kind):
    path = ROOT / "scripts" / "description_substring_exceptions.txt"
    if not path.exists():
        return set()
    names = set()
    prefix = kind
    for raw in path.read_text().splitlines():
        line = raw.split("#", 1)[0].strip()
        if line.startswith(prefix):
            names.add(Path(line[len(prefix) :].strip()).name)
    return names


def substring_exceptions():
    """Filenames marked 摘要 skip the substring check.

    空行連接 entries are original sentences joined only by blank lines.
    Those are accepted by paragraphs_of and are not skipped. A 空行連接
    entry still fails when an image sits between the joined parts.
    """
    return _exception_names("摘要")


def blank_join_names():
    return _exception_names("空行連接")


def image_between_blank_join(desc, post_text, rel):
    """Fail a 空行連接 when an image sits between the joined parts.

    A line that holds both an image and prose is part of the join. The check
    looks at that line, not at images that only appear earlier in the post.
    """
    if Path(rel).name not in blank_join_names():
        return None
    needle = squeeze_punct_space(normalize_prose(desc))
    if not needle:
        return None
    lines = body_of(post_text).splitlines()
    buf = []
    pieces = []
    in_code = False
    fence = ""

    def flush():
        if not buf:
            return
        cleaned = squeeze_punct_space(normalize_prose("\n".join(buf)))
        if cleaned and needle in cleaned and at_sentence_start(cleaned, needle):
            acc = ""
            spans = []
            for part, image_line in pieces:
                prose = squeeze_punct_space(normalize_prose(part))
                if not prose:
                    continue
                if acc and not acc.endswith(" "):
                    acc += " "
                start = len(acc)
                acc += prose
                spans.append((start, len(acc), image_line))
            at = acc.find(needle)
            if at >= 0:
                end = at + len(needle)
                if any(image and start < end and at < stop for start, stop, image in spans):
                    buf.clear()
                    pieces.clear()
                    return "image between blank-joined parts"
        buf.clear()
        pieces.clear()
        return None

    found = None
    for line in lines:
        stripped = line.strip()
        if in_code:
            if fence and stripped.startswith(fence):
                in_code = False
                fence = ""
            continue
        kind = _line_kind(stripped)
        if kind == "fence":
            hit = flush()
            if hit:
                return hit
            in_code = True
            fence = "~~~" if stripped.startswith("~~~") else "```"
            continue
        if kind == "image":
            parts = re.split(r"!\[[^\]]*\]\([^)]*\)", line)
            for i, part in enumerate(parts):
                if part.strip():
                    buf.append(part)
                    pieces.append((part, True))
                if i != len(parts) - 1:
                    hit = flush()
                    if hit:
                        return hit
            continue
        if kind == "boundary":
            hit = flush()
            if hit:
                return hit
            continue
        buf.append(line)
        pieces.append((line, "![" in line))
    hit = flush()
    return hit


def dotted_problems(desc, post_text, is_en):
    found = []
    paras = paragraphs_of(body_of(post_text))
    for match in DOTTED.finditer(desc):
        rest = desc[match.end() - 1 :]
        in_source = any(match.group(0) in para for para in paras)
        # A space that is already in the post is not one we inserted.
        # English file and domain endings stay flagged, because those are the
        # names this check was written to catch.
        if in_source and not (is_en and DOTTED_EXT.match(rest)):
            continue
        found.append(f"split name:{match.group(0)}")
    return found


def at_sentence_start(para, needle):
    """True when some copy of needle begins a sentence in this paragraph."""
    start = 0
    while True:
        idx = para.find(needle, start)
        if idx < 0:
            return False
        if idx == 0:
            return True
        core = para[:idx].rstrip()
        while core and core[-1] in CLOSERS:
            core = core[:-1].rstrip()
        if not core:
            return True
        last = core[-1]
        if last in "。！？!?":
            return True
        if last == ".":
            between = para[len(core) : idx]
            prev = core[-2] if len(core) > 1 else ""
            # "1.73" and "file.ts" have no space after the dot. "End. Next" does.
            if any(ch.isspace() for ch in between) and not (
                prev.isdigit() and needle[:1].isdigit()
            ):
                return True
        start = idx + 1


def contiguous_problem(desc, post_text, rel=""):
    name = Path(rel).name if rel else ""
    if name in substring_exceptions():
        return None
    needle = squeeze_punct_space(normalize_prose(desc))
    if not needle:
        return "empty description"
    paras = [squeeze_punct_space(para) for para in paragraphs_of(body_of(post_text))]
    if any(needle in para and at_sentence_start(para, needle) for para in paras):
        return None
    if any(needle in para for para in paras):
        return "does not start at a sentence boundary"
    return "not a contiguous substring of one paragraph"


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
    if (
        stripped.startswith(
            (
                "嗨",
                "大家好",
                "上一篇",
                "但",
                "因為",
                "後來",
                "更厲害的是",
                "這就是",
                "這不是",
            )
        )
        or stripped.startswith(
            (
                "所以",
                "而且",
                "因此",
                "然後",
                "另外",
                "不過",
                "於是",
                "並且",
                "同時",
                "第二",
                "第三",
                "這個",
                "這些",
                "上面",
                "聽到這裡",
                "附圖",
            )
        )
        or stripped.startswith(
            (
                "它",
                "他",
                "那",
                "像",
                "這是",
                "這就像",
                "這段",
                "這篇",
                "這裡",
                "這三個",
                "換句話說",
                "另一",
                "直翻",
                "在這種情況下",
                "當時",
                "這樣",
                "舉例",
                "內容是",
            )
        )
        or re.match(r"^而", stripped)
        or re.match(r"^[Bb]ut\b", stripped)
        or re.match(r"^(?:However|Therefore|Also)\b", stripped)
        or re.match(r"^It['’]s\b", stripped)
        or re.match(r"^[a-z]", stripped)
    ):
        found.append("dangling or spoken opening")
    if PUNCT_SPACE.search(text):
        found.append("space after full-width punctuation")
    if re.search(r"上面|那張圖|後者|前者", text):
        found.append("points at something outside the description")
    if re.match(
        r"^[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]",
        stripped,
    ):
        found.append("opens with an emoji")
    if re.match(r"^(?:/|\./|\.\./)", stripped):
        found.append("opens with a file path")
    label = re.match(r"^([^。！？，「」『』\n]{1,12})[：:]", stripped)
    if label:
        prefix = label.group(1).strip()
        if prefix and not any(ch in prefix for ch in "是不我你他它有在把被就而或但這那像"):
            found.append("opens with a label")
    if re.search(r"[\u200b\u200c\u200d\u2060\ufeff]", text):
        found.append("zero-width character")
    if (
        re.match(r"^\d+[。，、；：！？]", stripped)
        or re.match(r"^\d{1,3}\s", stripped)
        or re.match(r"^\d+[萬億元倍]", stripped)
        or re.match(r"^\d+\s*[,，×]", stripped)
        or re.match(r"^\d+×", stripped)
    ):
        found.append("starts mid-number")
    if re.match(r"^[A-Za-z]{1,8}。", stripped):
        found.append("starts mid-filename")
    if re.search(r"(?<!\*)\*(?!\*)[^*\n]+(?<!\*)\*(?!\*)", text):
        found.append("italics")
    if re.search(r"(?<![A-Za-z0-9_])_[^_\n]+_(?![A-Za-z0-9_])", text):
        found.append("italics")
    end = text.rstrip("".join(CLOSERS))
    if end.endswith(("？", "?")):
        found.append("ends with a question")
    if "|" in text:
        found.append("table fragment")
    if "!" in text and not (
        text.rstrip("".join(CLOSERS)).endswith("!") and " !" not in text and "![" not in text
    ):
        found.append("leftover image mark")
    if (
        stripped.startswith("目錄")
        or "TL;DR" in text
        or "TLDR" in text
        or "Table of contents" in text
    ):
        found.append("table of contents or tldr")
    if re.search(r"(?:^|\s)\d+\.\s+\S", text):
        found.append("numbered list")
    if re.search(r"\d+\.$", end):
        found.append("cut-off decimal or version")
    if re.search(r" - ", text):
        found.append("list dash")
    if re.match(r"^\d+\.\d+", stripped):
        found.append("bare version number")
    if re.search(
        r"上一篇|另一篇|下篇|前一篇|另外一篇|之前的文章|之前寫的|昨天寫|上週我寫|建議先看|請看：|請看:|詳見|延伸閱讀|我之前|那篇|我在 ?[Bb]log|In another post|the previous post|another post|In my [^.]{0,40}post",
        text,
    ):
        found.append("refers to another post")
    found.extend(balance(text))
    return found


def problems_for_post(desc, post_text, rel):
    found = problems(desc)
    extra = contiguous_problem(desc, post_text, rel)
    if extra:
        found.append(extra)
    image_gap = image_between_blank_join(desc, post_text, rel)
    if image_gap:
        found.append(image_gap)
    found.extend(dotted_problems(desc, post_text, rel.endswith(".en.md")))
    return found


def changed_files(base):
    """Posts whose description differs from the merge-base with `base`.

    Deleted posts are skipped. Paths are taken whole, so a space in the
    filename is not treated as a separator.
    """
    start = merge_base(base)
    files = []
    for rel in changed_posts(base):
        current_path = ROOT / rel
        if not current_path.is_file():
            continue
        current = current_path.read_text()
        try:
            previous = subprocess.check_output(
                ["git", "show", f"{start}:{rel}"],
                cwd=ROOT,
                text=True,
                stderr=subprocess.DEVNULL,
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
