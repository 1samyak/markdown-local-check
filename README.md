# Markdown Local Check

Offline existence checks for simple local Markdown links. Useful before committing docs.

    python mdcheck.py README.md --root .
    python -m unittest -v

Example: [checker code](mdcheck.py), [tests](test_mdcheck.py).

Supports simple inline link/image destinations without titles, percent-encoded spaces, relative paths, and repository-root paths starting with /. Reports missing targets and attempts to escape the supplied root, even via symlinks.

Limitations: not a Markdown/CommonMark parser. It skips fenced code and external URLs, does not check heading anchors, link-reference definitions, titles, nested parentheses, or every inline-code edge case. The command never fetches URLs. Exit 0 means no problems found, 1 means issues, 2 means an input error.

Python 3.10+. MIT licensed.
