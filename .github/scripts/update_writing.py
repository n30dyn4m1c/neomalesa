#!/usr/bin/env python3
"""Fetch the latest posts from Neo Malesa's Medium feed into writing.json.

Posts listed in writing-pinned.json are merged in with the feed, so
articles the Medium profile feed leaves out still appear in the Writing
section and survive the scheduled refresh.

When index.html or writing/index.html carry <!-- WRITING:START --> /
<!-- WRITING:END --> markers inside #writing-list, static fallback <li>
elements are injected so the Writing lists render even with JS disabled.

Runs in the GitHub Action (and locally) with no third-party dependencies.
"""

import argparse
import html
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree as ET

FEED_URL = "https://medium.com/feed/@neomalesa"
PINNED_INPUT = "writing-pinned.json"
OUTPUT = "writing.json"
JS_OUTPUT = "writing-data.js"
HTML_TARGETS = ("index.html", "writing/index.html")
MAX_POSTS = 10
EXCERPT_MAX = 220
CONTENT_NS = "{http://purl.org/rss/1.0/modules/content/}"

FIGURE_RE = re.compile(r"<figure\b[^>]*>.*?</figure>", re.S | re.I)
FIGCAPTION_RE = re.compile(r"<figcaption\b[^>]*>.*?</figcaption>", re.S | re.I)
SCRIPT_STYLE_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1>", re.S | re.I)
BLOCK_SPLIT_RE = re.compile(
    r"</?(?:p|h[1-6]|div|li|blockquote|pre|ul|ol|section|article|br)\b[^>]*>",
    re.I,
)
BOILERPLATE_CLAUSE_RE = re.compile(
    r"(?:^|(?<=[.!?]\s))"
    r"(?:"
    r"Research\s+compiled|"
    r"Compiled\s+by|"
    r"Written\s+with\s+assistance|"
    r"Drafted\s+with|"
    r"Researched\s+and\s+drafted|"
    r"This\s+post\s+was\s+researched|"
    r"Initial\s+research\s+and\s+drafting|"
    r"Claims\s+checked\s+against\s+the\s+named\s+sources|"
    r"Citation\s+stubs\s+replaced"
    r")\b[^.!?]*(?:[.!?]+|$)",
    re.I,
)
WRITING_BLOCK_RE = re.compile(
    r"(?P<indent>[ \t]*)(?P<ul_open><ul\b(?P<attrs>[^>]*)>)"
    r"(?P<start>\s*<!-- WRITING:START[^>]*-->)"
    r"(?P<body>[\s\S]*?)"
    r"(?P<end>[ \t]*<!-- WRITING:END -->)",
)
DATA_LIMIT_RE = re.compile(r'\bdata-limit\s*=\s*["\'](\d+)["\']', re.I)


def strip_html(text):
    if not text:
        return ""
    text = FIGURE_RE.sub(" ", text)
    text = FIGCAPTION_RE.sub(" ", text)
    text = SCRIPT_STYLE_RE.sub(" ", text)

    cleaned_blocks = []
    for raw_block in BLOCK_SPLIT_RE.split(text):
        plain = re.sub(r"<[^>]+>", " ", raw_block)
        plain = html.unescape(plain)
        plain = " ".join(plain.split())
        if not plain:
            continue
        plain = BOILERPLATE_CLAUSE_RE.sub("", plain)
        plain = " ".join(plain.split())
        if plain:
            cleaned_blocks.append(plain)
    return " ".join(cleaned_blocks)


def sort_key(post):
    """Publication time for sorting; posts with no usable date sort last."""
    try:
        when = parsedate_to_datetime(post["date"])
    except (TypeError, ValueError):
        return datetime.min.replace(tzinfo=timezone.utc)
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return when


def format_date_html(raw_date):
    if not raw_date:
        return ""
    try:
        dt = parsedate_to_datetime(raw_date)
    except (TypeError, ValueError):
        return ""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    dt_utc = dt.astimezone(timezone.utc)
    iso = dt_utc.strftime("%Y-%m-%d")
    pretty = f"{dt_utc.day} {dt_utc:%b} {dt_utc.year}"
    return f'<time class="writing__date" datetime="{iso}">{pretty}</time>'


def select_posts(posts, limit=None):
    valid = [p for p in posts if p and p.get("title") and p.get("url")]
    if limit is None:
        return valid
    featured = [p for p in valid if p.get("featured") is True]
    others = [p for p in valid if p.get("featured") is not True]
    return (featured + others)[:limit]


def render_items_html(posts, indent="        "):
    item_indent = indent + "  "
    link_indent = item_indent + "  "
    inner_indent = link_indent + "  "
    lines = []
    for post in posts:
        url = html.escape(post["url"], quote=True)
        title = html.escape(post["title"], quote=True)
        excerpt = (post.get("excerpt") or "").strip()
        time_html = format_date_html(post.get("date", ""))

        lines.append(f'{item_indent}<li class="writing__item">')
        lines.append(
            f'{link_indent}<a class="writing__link" href="{url}" '
            f'target="_blank" rel="noopener noreferrer" '
            f'aria-label="Read: {title} (opens in a new tab)">'
        )
        if time_html:
            lines.append(f"{inner_indent}{time_html}")
        lines.append(f'{inner_indent}<span class="writing__title">{title}</span>')
        if excerpt:
            lines.append(
                f'{inner_indent}<span class="writing__excerpt">'
                f"{html.escape(excerpt, quote=False)}</span>"
            )
        lines.append(f'{inner_indent}<span class="writing__arrow" aria-hidden="true">→</span>')
        lines.append(f"{link_indent}</a>")
        lines.append(f"{item_indent}</li>")
    return "\n".join(lines)


def inject_static_html(posts, targets=HTML_TARGETS):
    """Inject static fallback <li> markup into HTML files containing WRITING markers."""
    updated = []
    for path in targets:
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as fh:
            page = fh.read()

        if "<!-- WRITING:START" not in page or "<!-- WRITING:END -->" not in page:
            continue

        def replace_block(match):
            indent = match.group("indent")
            attrs = match.group("attrs")
            limit_match = DATA_LIMIT_RE.search(attrs)
            limit = int(limit_match.group(1)) if limit_match else None
            chosen = select_posts(posts, limit=limit)
            rendered = render_items_html(chosen, indent=indent)
            marker_indent = indent + "  "
            return (
                f"{indent}{match.group('ul_open')}{match.group('start')}\n"
                f"{rendered}\n"
                f"{marker_indent}<!-- WRITING:END -->"
            )

        new_page, count = WRITING_BLOCK_RE.subn(replace_block, page, count=1)
        if count and new_page != page:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(new_page)
            updated.append(path)
    return updated


def load_pinned():
    """Read the hand-curated entries that are always merged with the feed.

    Medium's profile feed does not return every post, so those are kept in
    writing-pinned.json and merged in on each run.
    """
    try:
        with open(PINNED_INPUT, encoding="utf-8") as fh:
            entries = json.load(fh)
    except FileNotFoundError:
        return []

    pinned = []
    for entry in entries:
        title = " ".join((entry.get("title") or "").split())
        link = (entry.get("url") or "").strip().split("?", 1)[0]
        if not title or not link:
            continue
        item = {
            "title": title,
            "url": link,
            "date": (entry.get("date") or "").strip(),
            "excerpt": (entry.get("excerpt") or "").strip(),
        }
        if entry.get("featured") is True:
            item["featured"] = True
        pinned.append(item)
    return pinned


def read_feed(feed_source):
    if feed_source and not re.match(r"^https?://", feed_source, re.I):
        with open(feed_source, "rb") as fh:
            return fh.read()
    url = feed_source or FEED_URL
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "neomalesa.com/1.0 (+https://neomalesa.com)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Update writing.json, writing-data.js, and static Writing fallbacks from Medium RSS."
    )
    parser.add_argument(
        "--feed",
        default=FEED_URL,
        help=f"Local RSS XML path or feed URL (default: {FEED_URL}).",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    raw_xml = read_feed(args.feed)
    root = ET.fromstring(raw_xml)

    posts = []
    for item in root.iter("item"):
        title = " ".join((item.findtext("title") or "").split())
        link = (item.findtext("link") or "").strip()
        if not title or not link:
            continue
        # Drop Medium's RSS tracking params (e.g. ?source=rss-...)
        link = link.split("?", 1)[0]
        content = item.findtext(CONTENT_NS + "encoded")
        excerpt = strip_html(content) if content else ""
        if len(excerpt) > EXCERPT_MAX:
            cut = excerpt[:EXCERPT_MAX]
            prefix = cut.rsplit(" ", 1)[0].rstrip()
            excerpt = prefix if prefix.endswith((".", "!", "?")) else prefix + "\u2026"
        posts.append(
            {
                "title": title,
                "url": link,
                "date": (item.findtext("pubDate") or "").strip(),
                "excerpt": excerpt,
            }
        )
        if len(posts) >= MAX_POSTS:
            break

    if not posts:
        print("No posts found in feed; leaving writing files untouched.", file=sys.stderr)
        return 1

    pinned = load_pinned()
    by_url = {entry["url"]: entry for entry in pinned}

    # A pinned post that also reaches the feed keeps its curated wording and
    # picks up the date or excerpt from the feed wherever it was left blank.
    for post in posts:
        curated = by_url.get(post["url"])
        if curated is None:
            continue
        for field in ("date", "excerpt"):
            if not curated[field]:
                curated[field] = post[field]

    # Newest first, regardless of whether a post came from the feed or the
    # pinned list. sorted() is stable, so undated posts keep their order.
    posts = sorted(
        pinned + [post for post in posts if post["url"] not in by_url],
        key=sort_key,
        reverse=True,
    )

    payload = json.dumps(posts, ensure_ascii=False, indent=2)

    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(payload + "\n")

    # Script-tag copy so the page can read the posts without fetch(),
    # which works when index.html is opened directly from disk.
    with open(JS_OUTPUT, "w", encoding="utf-8") as fh:
        fh.write("window.NEO_WRITING = " + payload + ";\n")

    updated_html = inject_static_html(posts)
    html_note = f"; updated {', '.join(updated_html)}" if updated_html else ""
    print(
        f"Wrote {len(posts)} posts ({len(pinned)} pinned) "
        f"to {OUTPUT} and {JS_OUTPUT}{html_note}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
