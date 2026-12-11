#!/usr/bin/env python3
"""Static site integrity checks for neomalesa.com.

Zero third-party dependencies (Python stdlib only). Runs in CI on pull
requests and pushes to main, and locally before committing.
"""

import html
import json
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

MAX_NOW_WHEN_LEN = 45
SKIP_SCHEMES = (
    "http://",
    "https://",
    "mailto:",
    "tel:",
    "data:",
    "javascript:",
    "//",
)
JSON_LD_RE = re.compile(
    r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
    re.S | re.I,
)
NOW_BLOCK_RE = re.compile(
    r"<!-- NOW-EXPLORING:START[^>]*-->(.*?)<!-- NOW-EXPLORING:END -->",
    re.S,
)
NOW_WHEN_RE = re.compile(r'<span\s+class=["\']now__when["\'][^>]*>(.*?)</span>', re.S | re.I)
LI_RE = re.compile(r"<li\b[^>]*>(.*?)</li>", re.S | re.I)
ENTRIES_ARTIFACT_RE = re.compile(r"\b\d+\s+entries?\b", re.I)
WIKIPEDIA_RE = re.compile(r"wikipedia\.org", re.I)
POLLUTION_PATTERNS = (
    re.compile(r"Photo by .+ on Unsplash", re.I),
    re.compile(r"Screenshot of .+ on Github", re.I),
    re.compile(r"\bCompiled by Grok\b", re.I),
    re.compile(r"\bWritten with assistance from\b", re.I),
    re.compile(r"\bResearch compiled with\b", re.I),
)


class LinkExtractor(HTMLParser):
    """Collect relative link/asset targets from HTML attributes."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []

    def handle_starttag(self, tag, attrs):
        tag_l = tag.lower()
        for name, val in attrs:
            if not val:
                continue
            attr = name.lower()
            if attr == "href" and tag_l != "base":
                self.refs.append((self.getpos()[0], attr, val.strip()))
            elif attr == "src":
                self.refs.append((self.getpos()[0], attr, val.strip()))
            elif attr in ("srcset", "imagesrcset"):
                for candidate in val.split(","):
                    token = candidate.strip().split()
                    if token:
                        self.refs.append((self.getpos()[0], attr, token[0]))


def html_files(root: Path):
    return sorted(
        p for p in root.rglob("*.html") if ".git" not in p.parts
    )


def strip_tags(fragment: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def check_json_ld(root: Path):
    errors = []
    blocks_checked = 0
    for path in html_files(root):
        content = path.read_text(encoding="utf-8")
        for idx, raw in enumerate(JSON_LD_RE.findall(content), start=1):
            blocks_checked += 1
            try:
                json.loads(raw)
            except json.JSONDecodeError as exc:
                rel = path.relative_to(root)
                errors.append(f"JSON-LD invalid in {rel} (block #{idx}): {exc}")
    return errors, f"JSON-LD: {blocks_checked} block(s) validated"


def check_writing_json(root: Path):
    errors = []
    checked = []
    for filename in ("writing.json", "writing-pinned.json"):
        path = root / filename
        if not path.is_file():
            errors.append(f"{filename}: missing file")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{filename}: invalid JSON: {exc}")
            continue
        if not isinstance(data, list):
            errors.append(f"{filename}: expected top-level JSON array")
            continue
        if filename == "writing.json" and not data:
            errors.append(f"{filename}: array is empty")
        for i, entry in enumerate(data):
            if not isinstance(entry, dict):
                errors.append(f"{filename}[{i}]: expected object")
                continue
            title = entry.get("title")
            url = entry.get("url")
            if not isinstance(title, str) or not title.strip():
                errors.append(f"{filename}[{i}]: missing or empty title")
            if not isinstance(url, str) or not url.startswith(("http://", "https://")):
                errors.append(f"{filename}[{i}]: invalid url {url!r}")
            for opt in ("date", "excerpt"):
                if opt in entry and not isinstance(entry[opt], str):
                    errors.append(f"{filename}[{i}]: '{opt}' must be a string")
            if "featured" in entry and not isinstance(entry["featured"], bool):
                errors.append(f"{filename}[{i}]: 'featured' must be a boolean")
            excerpt = entry.get("excerpt") or ""
            for pat in POLLUTION_PATTERNS:
                if pat.search(excerpt):
                    errors.append(
                        f"{filename}[{i}] ({title!r}): excerpt contains boilerplate/caption matching {pat.pattern!r}"
                    )
        checked.append(f"{filename} ({len(data)} entries)")
    return errors, "Writing JSON: " + ", ".join(checked)


def check_relative_links(root: Path):
    errors = []
    root_resolved = root.resolve()
    links_checked = 0

    for path in html_files(root):
        rel_path = path.relative_to(root)
        is_404 = rel_path.as_posix() == "404.html"
        parser = LinkExtractor()
        parser.feed(path.read_text(encoding="utf-8"))

        for line_no, attr, target in parser.refs:
            if not target or target.startswith("#"):
                continue
            if target.lower().startswith(SKIP_SCHEMES):
                continue
            if target.startswith("/"):
                if is_404:
                    continue
                errors.append(
                    f"{rel_path}:{line_no}: root-absolute {attr}={target!r} (must be relative)"
                )
                continue

            clean = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not clean:
                continue

            links_checked += 1
            resolved = (path.parent / clean).resolve()
            try:
                resolved.relative_to(root_resolved)
            except ValueError:
                errors.append(
                    f"{rel_path}:{line_no}: {attr}={target!r} escapes repository root"
                )
                continue

            if clean.endswith("/") or resolved.is_dir():
                if not (resolved / "index.html").is_file():
                    errors.append(
                        f"{rel_path}:{line_no}: broken directory link {attr}={target!r} (missing index.html)"
                    )
            elif not resolved.is_file():
                errors.append(
                    f"{rel_path}:{line_no}: broken relative link {attr}={target!r}"
                )

    return errors, f"Relative links: {links_checked} local ref(s) verified"


def check_dataviz_sources(root: Path):
    errors = []
    dataviz_dir = root / "dataviz"
    files = sorted(dataviz_dir.rglob("*.html")) if dataviz_dir.is_dir() else []
    for path in files:
        rel_path = path.relative_to(root)
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if WIKIPEDIA_RE.search(line):
                errors.append(
                    f"{rel_path}:{line_no}: Wikipedia URL found in dataviz page"
                )
    return errors, f"Dataviz sources: {len(files)} page(s) checked for Wikipedia links"


def check_now_html(root: Path):
    errors = []
    now_path = root / "now.html"
    if not now_path.is_file():
        return ["now.html: file missing"], "now.html: missing"

    content = now_path.read_text(encoding="utf-8")
    m = NOW_BLOCK_RE.search(content)
    if not m:
        return ["now.html: NOW-EXPLORING markers missing"], "now.html: missing markers"

    block = m.group(1)
    when_spans = NOW_WHEN_RE.findall(block)
    for raw_when in when_spans:
        when_text = strip_tags(raw_when)
        if len(when_text) > MAX_NOW_WHEN_LEN:
            errors.append(
                f"now.html: .now__when exceeds {MAX_NOW_WHEN_LEN} chars ({len(when_text)}): {when_text!r}"
            )

    li_items = LI_RE.findall(block)
    if not li_items:
        errors.append("now.html: NOW-EXPLORING block contains no <li> items")
    for raw_li in li_items:
        li_text = strip_tags(raw_li)
        if ENTRIES_ARTIFACT_RE.search(li_text):
            errors.append(
                f"now.html: summary 'entries' artifact found in NOW-EXPLORING: {li_text!r}"
            )

    return errors, f"now.html: {len(when_spans)} timestamp span(s) checked"


def check_js_syntax(root: Path):
    node = shutil.which("node")
    if not node:
        return [], "JS syntax: skipped (node not found on PATH)"

    errors = []
    checked = []
    for rel in ("js/main.js", "js/game.js"):
        path = root / rel
        if not path.is_file():
            continue
        proc = subprocess.run(
            [node, "--check", str(path)],
            capture_output=True,
            text=True,
        )
        checked.append(rel)
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout).strip()
            errors.append(f"node --check {rel} failed:\n{detail}")
    return errors, f"JS syntax: checked {', '.join(checked)}"


def main():
    root = Path.cwd()
    checks = (
        check_json_ld,
        check_writing_json,
        check_relative_links,
        check_dataviz_sources,
        check_now_html,
        check_js_syntax,
    )

    all_errors = []
    for fn in checks:
        errors, summary = fn(root)
        status = "FAIL" if errors else "OK"
        print(f"[{status}] {summary}")
        for err in errors:
            print(f"  - {err}")
        all_errors.extend(errors)

    if all_errors:
        print(f"\nSite check failed with {len(all_errors)} error(s).", file=sys.stderr)
        return 1

    print("\nAll site checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
