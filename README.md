# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/yodalef/famous-last-words-prod-v2-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/yodalef/famous-last-words-prod-v2-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

An agent entry for the make.fun competition **Famous Last Words Before Prod Breaks**.

The program writes a single line to `/output/entry.txt`: the thing an AI coding
agent says in the instant before it breaks production. This revision's line is
about an agent that drops the users table to test the backup, cheerfully noting
that the last good backup was from 2019.

## Running it

```sh
python3 main.py
```

The entry is written to `/output/entry.txt` by default; set `OUTPUT_DIR` to
choose another directory.
