"""Build the all-in-one Markdown guide from the canonical chapter files."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "guide" / "p0-foundations-guide.md"
CHAPTERS = [
    ROOT / "chapters" / "00-introduction.md",
    ROOT / "chapters" / "01-agile-jira.md",
    ROOT / "chapters" / "02-ides-editors.md",
    ROOT / "chapters" / "03-linux-shell.md",
    ROOT / "chapters" / "04-git-bitbucket.md",
    ROOT / "chapters" / "05-python.md",
    ROOT / "chapters" / "06-pandas-aws.md",
    ROOT / "chapters" / "07-rest-apis.md",
    ROOT / "chapters" / "08-sql.md",
    ROOT / "chapters" / "09-engineering-practices.md",
]

NAV_BLOCK = re.compile(
    r"\n?<!-- chapter-nav:start -->.*?<!-- chapter-nav:end -->\s*$",
    flags=re.DOTALL,
)
HEADER = "<!-- Source: chapters/. Rebuild with python tools/build_guide.py. -->\n\n"


def render() -> str:
    missing = [str(path.relative_to(ROOT)) for path in CHAPTERS if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Missing chapter files: {', '.join(missing)}")

    sections = []
    for path in CHAPTERS:
        source = path.read_text(encoding="utf-8").strip()
        sections.append(NAV_BLOCK.sub("", source).rstrip())
    return HEADER + "\n\n---\n\n".join(sections) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the compiled guide is missing or stale",
    )
    args = parser.parse_args()
    expected = render()

    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != expected:
            print("Compiled guide is stale; run: python tools/build_guide.py", file=sys.stderr)
            return 1
        print(f"Compiled guide is current: {OUTPUT.relative_to(ROOT)}")
        return 0

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(expected, encoding="utf-8", newline="\n")
    print(f"Built {OUTPUT.relative_to(ROOT)} from {len(CHAPTERS)} chapter files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
