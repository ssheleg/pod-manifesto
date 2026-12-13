#!/usr/bin/env python3
"""No em dash in any text a reader of this document meets.

The author's voice carries no em dash (U+2014) in English or Russian: a full stop,
a colon, a comma or a parenthesis does the job, and an em dash is the mark a reader
now associates with generated prose. Until v1.2 the files below carried 113 of them,
thirteen in the canonical text and forty-two on the page, and nothing counted them. A rule written
in a style guide and checked by nobody is the kind of rule this document says gets
skipped, so it is a check.

It reads the files a person reads: the canonical text, the page, the 404 page, the
machine index, the feed, and the repository's own front door. Code comments in
`tools/` and `assets/` are not text for a reader and are not read here.

Usage:  python3 tools/check-dashes.py [--self-test]
Exit:   0 = no em dash in any reader-facing file
        1 = at least one, each printed with its file and line
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FILES = [
    "manifesto.md", "index.html", "404.html", "llms.txt", "feed.xml", "robots.txt",
    "README.md", "CHANGELOG.md", "CONTRIBUTING.md", "GOVERNANCE.md", "SUPPORT.md",
    "SECURITY.md", "CODE_OF_CONDUCT.md", "CITATION.cff",
]

# The character itself, and every way HTML or XML can spell it.
DASH = re.compile(r"—|&#8212;|&#x2014;|&mdash;", re.I)


def find(text: str):
    """(line, column) of every em dash in text."""
    out = []
    for m in DASH.finditer(text):
        line = text.count("\n", 0, m.start()) + 1
        col = m.start() - (text.rfind("\n", 0, m.start()) + 1) + 1
        out.append((line, col))
    return out


def self_test() -> int:
    cases = [
        ("a bare U+2014 is found", "one — two", 1),
        ("the decimal entity is found", "one &#8212; two", 1),
        ("the hex entity is found", "one &#x2014; two", 1),
        ("the named entity is found", "one &mdash; two", 1),
        ("an en dash is not an em dash", "pages 28–62", 0),
        ("a hyphen is not an em dash", "evidence-carrying change", 0),
        ("two on two lines are two", "a — b\nc &#8212; d", 2),
    ]
    failed = 0
    for name, text, want in cases:
        got = len(find(text))
        ok = got == want
        failed += not ok
        print(f"  self-test [{name}]: {'ok' if ok else f'MISSED (found {got}, want {want})'}")
    if failed:
        print(f"\nSELF-TEST FAIL: {failed} of {len(cases)} rules decided wrongly.")
        return 1
    print(f"\nSELF-TEST PASS: {len(cases)} rules, each fed a case it must decide.")
    return 0


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()
    total, files = 0, 0
    for rel in FILES:
        path = ROOT / rel
        if not path.exists():
            continue
        files += 1
        text = path.read_text(encoding="utf-8")
        for line, col in find(text):
            total += 1
            snippet = text.splitlines()[line - 1].strip()[:100]
            print(f"FAIL {rel}:{line}:{col}  em dash  | {snippet}")
    print(f"\n{total} em dash(es) across {files} reader-facing file(s)")
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
