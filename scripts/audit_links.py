#!/usr/bin/env python3
"""Report broken links, missing images, and posts no other post links to.

Does not modify posts. External HTTP checks are best-effort.
"""

import argparse
import re
import ssl
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from difflib import get_close_matches
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "_posts"
SITE_HOSTS = {"ai-coding.wiselychen.com", "www.ai-coding.wiselychen.com"}
STATIC_PAGES = {
    "/",
    "/archive/",
    "/tags/",
    "/categories/",
    "/about/",
    "/faq/",
    "/404.html",
    "/openclaw-gog/",
    "/feed.xml",
    "/sitemap.xml",
    "/robots.txt",
    "/llms.txt",
    "/favicon.ico",
}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".ico"}
LINK = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HREF = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.I)
DATE_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-(.+)\.md$")


def front_matter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return [], text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1 :])
    return [], text


def field(fm_lines, key):
    for i, line in enumerate(fm_lines):
        if line.startswith(key + ":"):
            return line.split(":", 1)[1].strip().strip("'\"")
    return ""


def list_field(fm_lines, key):
    values = []
    inline = field(fm_lines, key)
    if inline.startswith("[") and inline.endswith("]"):
        inner = inline[1:-1].strip()
        if inner:
            values.extend(part.strip().strip("'\"") for part in inner.split(","))
        return values
    if inline:
        values.append(inline.strip("'\""))
        return values
    capturing = False
    for line in fm_lines:
        if line.startswith(key + ":"):
            capturing = True
            continue
        if capturing:
            if re.match(r"^\s+-\s+", line):
                values.append(re.sub(r"^\s+-\s+", "", line).strip().strip("'\""))
            elif line and not line[0].isspace():
                break
    return values


def norm_path(path):
    path = path.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return ""
    if not path.startswith("/"):
        path = "/" + path
    if path != "/" and not Path(path).suffix and not path.endswith("/"):
        path += "/"
    return path


def slug_from_name(name):
    match = DATE_NAME.match(name)
    if not match:
        return "/" + name
    slug = match.group(2)
    if slug.endswith(".en"):
        slug = slug[:-3]
    return "/" + slug + "/"


def visible_text(text):
    lines = []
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
        if not in_code and not stripped.startswith("<!--"):
            lines.append(line)
    return "\n".join(lines)


def classify_url(raw):
    raw = raw.strip()
    if not raw or raw.startswith(("#", "mailto:", "javascript:", "{{")):
        return None
    if raw.startswith("//"):
        raw = "https:" + raw
    if raw.startswith("http://") or raw.startswith("https://"):
        host = re.sub(r"^https?://", "", raw).split("/", 1)[0].split(":", 1)[0].lower()
        if host in SITE_HOSTS:
            rest = re.sub(r"^https?://[^/]+", "", raw) or "/"
            return ("internal", norm_path(rest), raw)
        return ("external", raw, raw)
    if raw.startswith("/"):
        return ("internal", norm_path(raw), raw)
    return None


def load_posts():
    posts = []
    for path in sorted(POSTS.glob("*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        fm, body = front_matter(text)
        permalink = field(fm, "permalink") or slug_from_name(path.name)
        permalink = norm_path(permalink)
        redirects = [norm_path(item) for item in list_field(fm, "redirect_from") if item]
        image = field(fm, "image")
        tags = list_field(fm, "tags")
        date = field(fm, "date") or DATE_NAME.match(path.name).group(1)
        posts.append(
            {
                "path": path,
                "rel": path.relative_to(ROOT).as_posix(),
                "en": path.name.endswith(".en.md"),
                "permalink": permalink,
                "redirects": redirects,
                "image": image,
                "tags": tags,
                "date": date[:10],
                "fm": fm,
                "body": body,
                "text": text,
            }
        )
    return posts


def known_targets(posts):
    known = set(STATIC_PAGES)
    owners = {}
    for post in posts:
        for target in [post["permalink"], *post["redirects"]]:
            known.add(target)
            owners.setdefault(target, post["rel"])
    return known, owners


def extract_refs(post):
    refs = []
    if post["image"]:
        refs.append(("image", post["image"], post["image"]))
    blob = visible_text(post["text"])
    for match in LINK.finditer(blob):
        raw = match.group(2) or match.group(4)
        kind = "image" if match.group(2) else "link"
        refs.append((kind, raw, raw))
    for match in HREF.finditer(blob):
        refs.append(("html", match.group(1), match.group(1)))
    return refs


def is_image_path(path):
    return Path(path.split("?", 1)[0]).suffix.lower() in IMAGE_EXT


def file_for_path(path):
    rel = path.lstrip("/")
    candidate = ROOT / rel
    return candidate if candidate.is_file() else None


def suggest(path, known):
    keys = [item.rstrip("/") for item in known if item not in STATIC_PAGES]
    target = path.rstrip("/")
    match = get_close_matches(target, keys, n=1, cutoff=0.82)
    if not match:
        return ""
    return match[0] + "/"


def page_links(path):
    if not path.is_file():
        return set()
    found = set()
    for match in HREF.finditer(path.read_text(encoding="utf-8", errors="replace")):
        classified = classify_url(match.group(1))
        if classified and classified[0] == "internal":
            found.add(classified[1])
    for match in LINK.finditer(path.read_text(encoding="utf-8", errors="replace")):
        raw = match.group(2) or match.group(4)
        classified = classify_url(raw or "")
        if classified and classified[0] == "internal":
            found.add(classified[1])
    return found


def http_status(url):
    ctx = ssl.create_default_context()
    request = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "link-audit/1.0"},
    )
    try:
        with urllib.request.urlopen(request, timeout=8, context=ctx) as response:
            return response.status, ""
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 405, 501):
            try:
                get = urllib.request.Request(url, headers={"User-Agent": "link-audit/1.0"})
                with urllib.request.urlopen(get, timeout=8, context=ctx) as response:
                    return response.status, ""
            except Exception as inner:  # noqa: BLE001 best-effort
                return getattr(inner, "code", 0) or 0, type(inner).__name__
        return exc.code, ""
    except Exception as exc:  # noqa: BLE001 best-effort
        return 0, type(exc).__name__


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def table(headers, rows):
    if not rows:
        return "_None._\n"
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(cell(item) for item in row) + " |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="reports/link-audit-2026-12-11.md")
    parser.add_argument("--skip-http", action="store_true")
    args = parser.parse_args()

    posts = load_posts()
    known, owners = known_targets(posts)
    inbound = defaultdict(set)
    broken_links = []
    broken_images = []
    external = {}

    for post in posts:
        for kind, raw, _original in extract_refs(post):
            classified = classify_url(raw)
            if not classified:
                continue
            scope, value, original = classified
            if scope == "external":
                external.setdefault(original, set()).add(post["rel"])
                continue
            if is_image_path(value) or kind == "image" or value.startswith("/assets/"):
                if file_for_path(value) is None and value not in known:
                    broken_images.append((post["rel"], original, suggest(value, known)))
                continue
            if value in known or file_for_path(value) is not None:
                owner = owners.get(value)
                if owner and owner != post["rel"]:
                    inbound[owner].add(post["rel"])
                continue
            broken_links.append((post["rel"], original, suggest(value, known)))

    index_links = page_links(ROOT / "index.html")
    category_links = page_links(ROOT / "categories.html")
    newest = {post["rel"] for post in sorted(posts, key=lambda item: item["date"], reverse=True)[:12]}
    orphans = []
    for post in posts:
        if inbound.get(post["rel"]):
            continue
        on_index = post["rel"] in newest or post["permalink"] in index_links
        on_archive = True
        on_tags = bool(post["tags"])
        on_categories = post["permalink"] in category_links
        orphans.append(
            (
                post["rel"],
                post["permalink"],
                "yes" if on_index else "no",
                "yes" if on_archive else "no",
                "yes" if on_tags else "no",
                "yes" if on_categories else "no",
            )
        )

    statuses = {}
    if not args.skip_http and external:
        with ThreadPoolExecutor(max_workers=16) as pool:
            futures = {pool.submit(http_status, url): url for url in external}
            for future in as_completed(futures):
                statuses[futures[future]] = future.result()

    zh = sum(1 for post in posts if not post["en"])
    en = sum(1 for post in posts if post["en"])
    http_ok = sum(1 for code, _err in statuses.values() if 200 <= code < 400)
    http_bad = [
        (url, code or err, ", ".join(sorted(external[url])[:3]))
        for url, (code, err) in sorted(statuses.items())
        if not (200 <= code < 400)
    ]
    lines = [
        "# Link audit 2026-12-11",
        "",
        "Report only. No post was edited.",
        "",
        "## How the scan was done",
        "",
        "Script: `scripts/audit_links.py` (Python standard library).",
        "",
        f"Scanned every file in `_posts/` ({zh} Chinese, {en} English). "
        "A page exists when its path matches a post `permalink`, a `redirect_from` entry, "
        "or a site page (`/`, `/archive/`, `/tags/`, `/categories/`, `/about/`, `/faq/`, `/openclaw-gog/`). "
        "Paths are compared without a query string or fragment, with a trailing slash added when there is no file extension. "
        "Links inside fenced code blocks are ignored. "
        "An image is broken when the path is not a file under the repo. "
        "An orphan is a post that no other post links to. "
        "The archive page lists every post. The tags page lists every post that has a `tags` value. "
        "The index lists the 12 newest posts plus the links written in `index.html`. "
        "`categories.html` is a hand-written list, so a post is on it only when that file links to the permalink. "
        "External URLs were requested with HTTP HEAD (GET if HEAD was refused). Timeouts and TLS errors are recorded as best-effort, not as confirmed dead links.",
        "",
        "## Summary",
        "",
        f"- Posts scanned: {len(posts)} ({zh} zh, {en} en)",
        f"- Broken internal links: {len(broken_links)}",
        f"- Broken images: {len(broken_images)}",
        f"- Orphan posts (no inbound link from another post): {len(orphans)}",
        f"- Orphans also absent from the index's explicit links and the latest-12 list: {sum(1 for row in orphans if row[2] == 'no')}",
        f"- Orphans with no tag (absent from the tags page): {sum(1 for row in orphans if row[4] == 'no')}",
        f"- Orphans not linked from categories.html: {sum(1 for row in orphans if row[5] == 'no')}",
        f"- External URLs: {len(external)}",
        f"- External HTTP 2xx/3xx (best-effort): {http_ok}",
        f"- External not 2xx/3xx or request failed (best-effort): {len(http_bad)}",
        "",
        "## Broken internal links",
        "",
        table(["Source post", "Link", "Suggested target"], broken_links),
        "## Broken images and local assets",
        "",
        "Includes image files and other `/assets/` paths, such as video, that are not in the repo.",
        "",
        table(["Source post", "Path", "Suggested target"], broken_images),
        "## Orphan posts",
        "",
        "Every orphan is still listed on `/archive/` because that page loops over all posts.",
        "",
        table(
            ["Source post", "Permalink", "On index", "On archive", "On tags", "On categories"],
            orphans,
        ),
        "## External links (best-effort)",
        "",
        "Requests that did not return 2xx or 3xx. This is not a verdict that the URL is gone.",
        "",
        table(["URL", "Status or error", "Example sources"], http_bad),
        f"All {len(external)} external URLs were collected. {http_ok} returned 2xx or 3xx.",
        "",
    ]
    output = ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {output}")
    print(f"broken_links={len(broken_links)} broken_images={len(broken_images)} orphans={len(orphans)} external={len(external)} http_bad={len(http_bad)}")


if __name__ == "__main__":
    main()
