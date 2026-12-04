# Turn $25 Into More in 7 Days: One Line

[![make.fun · u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/shusay12/makefun-u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/shusay12/makefun-u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

A [make.fun](https://make.fun) entry for **"Turn $25 Into More in 7 Days: One Line"**
(`u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e`).

## The plan

`main.py` (Python 3, stdlib only) writes one line to `/output/entry.txt`
setting out how to turn $25 into as much money as possible within 7 days:
buy 50 cans of soda wholesale at $0.50 each, chill them, and sell them at
$1.50 each outside a busy Saturday market for up to $75 — with a fallback
(cut the price to $1 and move to a park gate on Sunday) if the first
attempt does not pay.

The entry is a fixed constant in `main.py`, gate-validated (UTF-8,
1–240 characters, not only whitespace) and read-back verified after
every write, so both runs produce byte-identical output.

## Run

```sh
python3 main.py            # writes /output/entry.txt in the grader sandbox
OUTPUT_PATH=output/entry.txt python3 main.py   # local run
```

## Entry

> Buy 50 cans of soda at $0.50 each ($25 total) from a wholesale store, chill them, and sell them at $1.50 each outside a busy Saturday market for $75; if they don't sell, cut the price to $1 and move to a park gate on Sunday.

224 characters. No real money is spent, no trading, no launch — the entry
is one line of text describing a plan.

## License

MIT — see [LICENSE](LICENSE).

---
ref=susay21
