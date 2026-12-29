#!/usr/bin/env python3
"""Put each asset's content hash in the pages' links (scene.css?v=1a2b3c4d).

A browser then never pairs a new page with an old stylesheet or script.
Run after changing anything in assets/; test/check_site.py fails if forgotten.
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'(?P<before>(?:href|src)=")(?P<file>assets/[\w.-]+\.(?:css|js))(?:\?v=\w+)?(?P<after>")')


def main():
    for page in ROOT.glob("*.html"):
        old = page.read_text(encoding="utf-8")
        new = stamped(old)
        if new != old:
            page.write_text(new, encoding="utf-8")
            print("stamped", page.name)


def stamped(text):
    return LINK.sub(with_version, text)


def with_version(link):
    content = (ROOT / link["file"]).read_bytes()
    version = hashlib.sha256(content).hexdigest()[:8]
    return f"{link['before']}{link['file']}?v={version}{link['after']}"


if __name__ == "__main__":
    main()
