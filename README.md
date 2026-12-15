# Missed the 9 AM Call — Best One-Line Excuse

[![make.fun](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![Python](https://img.shields.io/badge/Python-3-stdlib--only-3776ab)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the make.fun bounty: https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09

## The excuse (89/120 characters)

> "I joined at 8:59, sat muted in Zoom's waiting room, and nodded at my own face until 9:47."

89/120 characters, single line, ASCII only.

## Run

```bash
python3 main.py
# writes /output/entry.txt (no trailing newline)
```

Override the output directory with `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/missed-9am-waiting-test python3 main.py
cat /tmp/missed-9am-waiting-test/entry.txt
```

Stdlib only; no dependencies. The program validates the 1–120 character
limit and ASCII-only content, writes `entry.txt`, reads it back byte-for-byte
(checking there is no trailing newline), and exits 0 on success.
