#!/usr/bin/env python3
"""Fill the Exploring rows on now.html from the GitHub profile README.

The profile README (n30dyn4m1c/n30dyn4m1c) keeps a "currently exploring"
row and an "old exploring" row, marked <!--row:exploring--> and
<!--row:explored-->. This script reads both and rewrites the block between
the NOW-EXPLORING markers in now.html. The "Updated" date changes only when
the list does.

Runs in the GitHub Action (and locally) with no third-party dependencies.
"""

import argparse
import html
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

README_URL = "https://raw.githubusercontent.com/n30dyn4m1c/n30dyn4m1c/main/README.md"
PAGE = "now.html"
MAX_EXPLORED = 10
MAX_WHEN_LEN = 45
PNG_TZ = timezone(timedelta(hours=10))  # Port Moresby, UTC+10

BLOCK_RE = re.compile(
    r"(<!-- NOW-EXPLORING:START[^>]*-->\n)(.*?)(\n[ \t]*<!-- NOW-EXPLORING:END -->)",
    re.S,
)
UPDATED_RE = re.compile(
    r"(<!-- NOW-UPDATED:START -->)(.*?)(<!-- NOW-UPDATED:END -->)",
    re.S,
)
SUMMARY_RE = re.compile(r"<summary\b[^>]*>.*?</summary>", re.S | re.I)
DETAILS_TAG_RE = re.compile(r"</?details\b[^>]*>", re.I)
ITEM_SPLIT_RE = re.compile(r"<br\s*/?>|</?li\b[^>]*>|&middot;|·", re.I)
SUB_TAG_RE = re.compile(r"<sub\b[^>]*>", re.I)
TRAILING_SUB_RE = re.compile(r"^\s*(.*?)\s*<sub\b[^>]*>(.*?)</sub>\s*$", re.S | re.I)
ENTRIES_ARTIFACT_RE = re.compile(r"\b\d+\s+entries?\b", re.I)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "neomalesa-site-update"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def row_cell(readme, name):
    """Return the inner HTML of the second <td> in a marked README row."""
    m = re.search(r"<!--row:%s-->\s*<tr>(.*?)</tr>" % re.escape(name), readme, re.S)
    if not m:
        return None
    cells = re.findall(r"<td[^>]*>(.*?)</td>", m.group(1), re.S)
    return cells[1] if len(cells) > 1 else None


def text(fragment):
    fragment = re.sub(r"<[^>]+>", " ", fragment)
    return " ".join(html.unescape(fragment).split())


def parse_items(cell):
    """Split an HTML cell into (name, when) pairs.

    Supports <br>, <li>, and middot-separated items, and strips collapsible
    <details><summary>...</summary>...</details> chrome before splitting.
    """
    items = []
    if not cell:
        return items

    cleaned = SUMMARY_RE.sub("", cell)
    cleaned = DETAILS_TAG_RE.sub("", cleaned)

    for part in ITEM_SPLIT_RE.split(cleaned):
        if len(SUB_TAG_RE.findall(part)) > 1:
            raise ValueError(
                f"multiple <sub> tags in one item (unrecognised separator?): {text(part)!r}"
            )
        m = TRAILING_SUB_RE.match(part)
        name, when = (m.group(1), m.group(2)) if m else (part, "")
        name, when = text(name), text(when)
        if not name:
            continue
        items.append((name, when))
    return items


def validate_items(exploring, explored):
    """Raise ValueError if parsed items look empty or malformed."""
    all_items = list(exploring) + list(explored)
    if not all_items:
        raise ValueError("zero items parsed from README")

    for name, when in all_items:
        if len(when) > MAX_WHEN_LEN:
            raise ValueError(
                f"parsed 'when' exceeds {MAX_WHEN_LEN} chars ({len(when)}): {when!r}"
            )
        if ENTRIES_ARTIFACT_RE.search(name) or ENTRIES_ARTIFACT_RE.search(when):
            raise ValueError(
                f"summary artifact found in parsed item: ({name!r}, {when!r})"
            )


def render_group(label, items, indent="          "):
    lines = [
        f'{indent}<li class="now__item">',
        f'{indent}  <p class="now__label">{label}</p>',
        f'{indent}  <ul class="now__sub-list" role="list">',
    ]
    for name, when in items:
        li = html.escape(name, quote=False)
        if when:
            li += f' <span class="now__when">{html.escape(when, quote=False)}</span>'
        lines.append(f"{indent}    <li>{li}</li>")
    lines += [f"{indent}  </ul>", f"{indent}</li>"]
    return "\n".join(lines)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Update now.html Exploring rows from the GitHub profile README."
    )
    parser.add_argument(
        "--input",
        dest="input_path",
        help=f"Read profile README from a local file instead of fetching {README_URL}.",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        if args.input_path:
            with open(args.input_path, encoding="utf-8") as fh:
                readme = fh.read()
        else:
            readme = fetch(README_URL)
    except Exception as exc:  # network or IO failure: leave the page as it is
        print(f"could not read README: {exc}", file=sys.stderr)
        return 1

    try:
        exploring = parse_items(row_cell(readme, "exploring"))
        explored = parse_items(row_cell(readme, "explored"))[:MAX_EXPLORED]
        validate_items(exploring, explored)
    except ValueError as exc:
        print(f"sanity check failed — page left unchanged: {exc}", file=sys.stderr)
        return 1

    groups = []
    if exploring:
        groups.append(render_group("Exploring", exploring))
    if explored:
        groups.append(render_group("Recently explored", explored))
    block = "\n".join(groups)

    with open(PAGE, encoding="utf-8") as fh:
        page = fh.read()
    if not BLOCK_RE.search(page):
        print("NOW-EXPLORING markers missing from now.html", file=sys.stderr)
        return 1

    new_page = BLOCK_RE.sub(lambda m: m.group(1) + block + m.group(3), page, count=1)
    if new_page == page:
        print("now.html unchanged")
        return 0

    today = datetime.now(PNG_TZ)
    stamp = f"Updated {today.day} {today:%B %Y}"
    new_page = UPDATED_RE.sub(lambda m: m.group(1) + stamp + m.group(3), new_page, count=1)
    with open(PAGE, "w", encoding="utf-8") as fh:
        fh.write(new_page)
    print(f"now.html updated: {len(exploring)} exploring, {len(explored)} explored")
    return 0


if __name__ == "__main__":
    sys.exit(main())
