#!/usr/bin/env python3
"""Put each asset's content hash in the pages' links (scene.css?v=1a2b3c4d).

A browser then never pairs a new page with an old stylesheet or script.
Run after changing anything in assets/; test/check_site.py fails if forgotten.
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'((?:href|src)=")(assets/[\w.-]+\.(?:css|js))(?:\?v=\w+)?(")')


def stamped(text):
    def version(m):
        digest = hashlib.sha256((ROOT / m[2]).read_bytes()).hexdigest()[:8]
        return f"{m[1]}{m[2]}?v={digest}{m[3]}"
    return LINK.sub(version, text)


if __name__ == "__main__":
    for page in ROOT.glob("*.html"):
        old = page.read_text(encoding="utf-8")
        new = stamped(old)
        if new != old:
            page.write_text(new, encoding="utf-8")
            print("stamped", page.name)
