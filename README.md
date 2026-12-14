# xunas

xunas grew out of a script I kept copying between projects to handle explain scan in SQL statements.

xunas: compact sql utility for explain scan (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: comments can hide parts of a statement from naive splitters, and keywords are case-insensitive but identifiers may not be.

## Install

```sh
pip install git+https://github.com/fehoz/xunas
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m xunas input.sql
```

Or from code:

```python
from main import run

status = run(["--strict", "data.sql"])
print(status)
```

Exit status is 0 when every statement passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--stdin` | read from standard input instead of a file |

## Edge cases it handles

- String literals may contain semicolons.
- Identifier quoting differs between dialects (double quotes, backticks, brackets).
- NULL comparisons need IS NULL, not =.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**What about very large inputs?**
It streams statements where the format allows, so memory stays roughly flat.

**Does it change my SQL statements?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

Comments can hide parts of a statement from naive splitters. Keywords are case-insensitive but identifiers may not be. String literals may contain semicolons. Identifier quoting differs between dialects (double quotes, backticks, brackets). NULL comparisons need IS NULL, not =. A trailing semicolon is optional in some clients and required in others.

## Example report

```
xunas: statement 1: ok - comments can hide parts of a statement from naive splitters
xunas: statement 2: ok - keywords are case-insensitive but identifiers may not be
xunas: statement 3: ok - string literals may contain semicolons
xunas: statement 4: warn - identifier quoting differs between dialects (double quotes, 
xunas: statement 5: warn - NULL comparisons need IS NULL, not =
xunas: statement 6: fix - a trailing semicolon is optional in some clients and require
xunas: statement 7: warn - comments can hide parts of a statement from naive splitters
xunas: statement 8: ok - keywords are case-insensitive but identifiers may not be
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- unreleased: initial version.
