"""Check simple inline Markdown links for existing local targets."""
import argparse
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?\[[^\]\n]*\]\(([^\s()<>]+)\)")


def check_file(markdown, root):
    """Return missing/unsafe link locations. Ignore URLs, fragments and titles."""
    root = Path(root).resolve()
    markdown = Path(markdown).resolve()
    if not markdown.is_relative_to(root):
        raise ValueError("markdown source is outside the root")
    issues = []
    fence = None
    for n, line in enumerate(markdown.read_text(encoding="utf-8").splitlines(), 1):
        stripped = line.lstrip()
        marker = next((f for f in ("```", "~~~") if stripped.startswith(f)), None)
        if marker:
            if fence is None:
                fence = marker
            elif marker == fence:
                fence = None
            continue
        if fence is not None:
            continue
        for match in LINK.finditer(line):
            target = match.group(1)
            try:
                parsed = urlsplit(target)
            except ValueError:
                issues.append((n, "invalid link"))
                continue
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            path = unquote(parsed.path)
            try:
                # Repository-root paths begin with /; relative ones use the source directory.
                resolved = ((root / path.lstrip("/")) if path.startswith("/")
                            else markdown.parent / path).resolve()
                if not resolved.is_relative_to(root):
                    issues.append((n, "outside root: " + target))
                elif not resolved.exists():
                    issues.append((n, "missing target: " + target))
            except (OSError, ValueError):
                issues.append((n, "invalid local target"))
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown", type=Path)
    parser.add_argument("--root", default=Path.cwd(), type=Path)
    args = parser.parse_args()
    try:
        issues = check_file(args.markdown, args.root)
    except (OSError, ValueError, UnicodeDecodeError) as exc:
        parser.exit(2, f"input error: {exc}\n")
    for number, issue in issues:
        print(f"{number}: {issue}")
    if not issues:
        print("local links valid")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
