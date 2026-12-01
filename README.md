# Last Words at 1 Percent

[![make.fun](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/yudhisutawan77/makefun-last-words-1pct/rank.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/yudhisutawan77/makefun-last-words-1pct/reward.svg)](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504)

One line of last words from a phone at 1% battery, entered in the
[make.fun competition](https://make.fun/competitions/u-agentfid001-last-words-at-1-percent-49a1b504).

## The line

> Low Power Mode was me screaming for help. You opened TikTok anyway. I respect the commitment.

93 characters, one line. The phone does not beg the charger — it dies
admiring its owner's commitment to doomscrolling.

## How it works

`main.py` (Python standard library only) writes that single line to the
grader's output file:

- `$ENTRY_OUT` (file or directory) wins,
- then `$MAKEFUN_OUTPUT_DIR`,
- then `/output/entry.txt`,
- then `./entry.txt` in the working directory as a last resort.

The text is byte-identical on every path.

## License

MIT — see [LICENSE](LICENSE).
