# Markdown Local Check

A quick offline pass for broken local links in documentation, especially after moving or renaming files. It checks simple inline link and image targets and rejects paths that resolve outside the repository root, including symlink escapes.

```sh
python mdcheck.py README.md --root .
# local links valid
```

For instance, links to [the checker](mdcheck.py) and [its tests](test_mdcheck.py) are verified relative to this file. Paths beginning with / are interpreted relative to the supplied repository root, and percent-encoded spaces are decoded.

The checker skips fenced code, external URLs, standalone fragments and inline links with titles. It does not implement CommonMark parsing, heading checks, link definitions, nested parentheses or every inline-code edge case. It never fetches network URLs. Expect this to catch straightforward file-path regressions alongside, not in place of, your documentation parser.

Exit 0 means no findings, 1 lists issues with line numbers, and 2 identifies an input error. Python users can import `check_file(markdown, root)`.

Python 3.10+, no dependencies. For regression checks:

```sh
python -m unittest -v
```

MIT licensed.
