"""Validate the chapter contract, Markdown structure, and documentation links."""

from __future__ import annotations

import argparse
import concurrent.futures
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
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
DOCS = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", *CHAPTERS]
REQUIRED_SECTIONS = [
    "## What It Is and Why It Matters",
    "## Core Concepts",
    "## Hands-On Essentials",
    "## Role-Specific Applications",
    "## Common Pitfalls and Best Practices",
    "## Go Deeper",
    "## Practice Checklist",
]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FORBIDDEN_TEXT = ("\ufffd",)


def markdown_errors(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"missing file: {path.relative_to(ROOT)}"]

    text = path.read_text(encoding="utf-8")
    relative = path.relative_to(ROOT)
    if not text.startswith("# "):
        errors.append(f"{relative}: must start with one H1 heading")
    if text.count("```") % 2:
        errors.append(f"{relative}: unbalanced fenced code blocks")
    in_fence = False
    for line_number, line in enumerate(text.splitlines(), 1):
        if not line.startswith("```"):
            continue
        if not in_fence and line.strip() == "```":
            errors.append(f"{relative}:{line_number}: fenced code block needs a language")
        in_fence = not in_fence
    for token in FORBIDDEN_TEXT:
        if token in text:
            errors.append(f"{relative}: contains forbidden or damaged text {token!r}")

    for target in LINK_RE.findall(text):
        target = target.strip().split(maxsplit=1)[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        local_part = urllib.parse.unquote(target.split("#", 1)[0])
        resolved = (path.parent / local_part).resolve()
        if not resolved.exists():
            errors.append(f"{relative}: broken local link -> {target}")
    return errors


def chapter_contract_errors() -> list[str]:
    errors: list[str] = []
    expected_names = {path.name for path in CHAPTERS}
    actual_names = {path.name for path in (ROOT / "chapters").glob("*.md")}
    if actual_names != expected_names:
        missing = sorted(expected_names - actual_names)
        extra = sorted(actual_names - expected_names)
        if missing:
            errors.append(f"chapters/: missing expected files: {', '.join(missing)}")
        if extra:
            errors.append(f"chapters/: unexpected Markdown files: {', '.join(extra)}")

    for path in CHAPTERS[1:]:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        positions = [text.find(heading) for heading in REQUIRED_SECTIONS]
        missing = [heading for heading, position in zip(REQUIRED_SECTIONS, positions) if position < 0]
        if missing:
            errors.append(f"{path.relative_to(ROOT)}: missing sections: {', '.join(missing)}")
        elif positions != sorted(positions):
            errors.append(f"{path.relative_to(ROOT)}: required sections are out of order")
        if "<!-- chapter-nav:start -->" not in text or "<!-- chapter-nav:end -->" not in text:
            errors.append(f"{path.relative_to(ROOT)}: missing chapter navigation block")
    return errors


def external_urls() -> list[str]:
    urls: set[str] = set()
    for path in DOCS:
        if path.is_file():
            for target in LINK_RE.findall(path.read_text(encoding="utf-8")):
                target = target.strip().split(maxsplit=1)[0].strip("<>")
                if target.startswith(("http://", "https://")):
                    urls.add(target)
    return sorted(urls)


def check_external(url: str) -> tuple[str, str, bool]:
    request = urllib.request.Request(url, headers={"User-Agent": "P0-foundations-link-check/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return url, str(response.status), True
    except urllib.error.HTTPError as exc:
        if exc.code in {401, 403, 405, 429}:
            return url, str(exc.code), True
        return url, str(exc.code), False
    except (urllib.error.URLError, TimeoutError) as exc:
        return url, f"warning: {exc}", True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--external", action="store_true", help="also check external URLs")
    args = parser.parse_args()

    errors = chapter_contract_errors()
    for path in DOCS:
        errors.extend(markdown_errors(path))

    if args.external:
        urls = external_urls()
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as executor:
            results = list(executor.map(check_external, urls))
        for url, status, valid in results:
            if not valid:
                errors.append(f"external link failed ({status}): {url}")
        print(f"Checked {len(urls)} external URLs")

    if errors:
        print("Documentation validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(CHAPTERS)} chapter files and repository documentation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
