# Missed the 9 AM Call — Best One-Line Excuse

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09) [![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/kiko719/missed-9am-waiting-kiko/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard) [![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/kiko719/missed-9am-waiting-kiko/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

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
