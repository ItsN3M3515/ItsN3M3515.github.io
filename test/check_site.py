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
sys.path.insert(0, str(ROOT / "tools"))
from stamp import stamped  # noqa: E402

MAX_WORDS = 10
NOT_WORDS = {"·", "→", "-"}
FOOTER = "Pablo Tamayo"
SKIP_TEXT_IN = {"script", "style", "title"}


def main():
    pages = sorted(path for path in ROOT.rglob("*.html") if ".git" not in path.parts)
    if not pages:
        print("no pages found", file=sys.stderr)
        return 1
    errors = [error for path in pages for error in check(path)]
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


def check(path):
    text = path.read_text(encoding="utf-8")
    page = Page()
    page.feed(text)
    errors = [
        *version_errors(text),
        *length_errors(page.texts),
        *link_errors(page.links, path.parent),
        *footer_errors(page.footer),
    ]
    return [f"{path.relative_to(ROOT)}: {error}" for error in errors]


class Page(HTMLParser):
    """Collects a page's links, its footer, and the texts outside "explain"."""

    def __init__(self):
        super().__init__()
        self.open_tags = []  # (tag, whether it has the class "explain")
        self.texts = []
        self.links = []
        self.footer = []

    def handle_starttag(self, tag, attrs):
        classes = (dict(attrs).get("class") or "").split()
        self.open_tags.append((tag, "explain" in classes))
        self.links += [value for name, value in attrs if name in ("href", "src") and value is not None]

    def handle_endtag(self, tag):
        # Tags without an end, such as <meta>, are closed by the next end tag around them.
        while self.open_tags:
            if self.open_tags.pop()[0] == tag:
                break

    def handle_data(self, data):
        text = " ".join(data.split())
        tags = {tag for tag, _ in self.open_tags}
        if not text or tags & SKIP_TEXT_IN:
            return
        if not any(explain for _, explain in self.open_tags):
            self.texts.append(text)
        if "footer" in tags:
            self.footer.append(text)


def version_errors(text):
    if stamped(text) != text:
        yield "old asset version, run python3 tools/stamp.py"


def length_errors(texts):
    for text in texts:
        count = sum(word not in NOT_WORDS for word in text.split())
        if count > MAX_WORDS:
            yield f"{count} words: {text!r}"


def link_errors(links, folder):
    for link in links:
        if link.startswith(("#", "mailto:", "https://")):
            continue
        if link.startswith("http://"):
            yield f"not https: {link}"
            continue
        target = (folder / link.split("#")[0].split("?")[0]).resolve()
        if not target.is_relative_to(ROOT) or not target.exists():
            yield f"missing local file: {link}"


def footer_errors(footer):
    if footer != [FOOTER]:
        yield f"footer must be only {FOOTER!r}, got {footer!r}"


if __name__ == "__main__":
    sys.exit(main())
