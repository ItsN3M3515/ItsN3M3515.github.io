#!/usr/bin/env python3
"""Static checks for the portfolio site. No dependencies; exits non-zero on failure.

- Every visible text is at most 10 words except inside
  an element with class "explain": the written explanation under a scene.
- Every local href/src points at a file that exists.
- External links use https.
- The footer is only my name.
- Links to assets carry the current version (tools/stamp.py).
"""
from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
MAX_WORDS = 10
FOOTER = "Pablo Tamayo"
sys.path.insert(0, str(ROOT / "tools"))
from stamp import stamped  # noqa: E402

SKIP_TEXT_IN = {"script", "style", "title"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.texts = []
        self.refs = []
        self.footer = []

    def handle_starttag(self, tag, attrs):
        explain = "explain" in (dict(attrs).get("class") or "").split()
        self.stack.append((tag, explain))
        for name, value in attrs:
            if name in ("href", "src") and value is not None:
                self.refs.append(value)

    def handle_endtag(self, tag):
        while self.stack:
            if self.stack.pop()[0] == tag:
                break

    def handle_data(self, data):
        text = " ".join(data.split())
        tags = [t for t, _ in self.stack]
        if not text or any(t in SKIP_TEXT_IN for t in tags):
            return
        if not any(explain for _, explain in self.stack):
            self.texts.append(text)
        if "footer" in tags:
            self.footer.append(text)


def check(path):
    errors = []
    page = Page()
    text = path.read_text(encoding="utf-8")
    page.feed(text)
    rel = path.relative_to(ROOT)
    if stamped(text) != text:
        errors.append(f"{rel}: old asset version, run python3 tools/stamp.py")

    for text in page.texts:
        words = [w for w in text.split() if w not in ("·", "→", "-")]
        if len(words) > MAX_WORDS:
            errors.append(f"{rel}: {len(words)} words: {text!r}")

    for ref in page.refs:
        if ref.startswith(("#", "mailto:")):
            continue
        if ref.startswith("http://"):
            errors.append(f"{rel}: not https: {ref}")
        elif ref.startswith("https://"):
            continue
        else:
            target = (path.parent / ref.split("#")[0].split("?")[0]).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{rel}: missing local file: {ref}")

    if page.footer != [FOOTER]:
        errors.append(f"{rel}: footer must be only {FOOTER!r}, got {page.footer!r}")
    return errors


def main():
    pages = sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts)
    if not pages:
        print("no pages found", file=sys.stderr)
        return 1
    errors = [e for p in pages for e in check(p)]
    for e in errors:
        print(e, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
