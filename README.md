# one-line-laugh-off-32

[![make.fun · u-kangdanker-the-one-line-laugh-off-2ad8b2c9](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/museweilejing923/one-line-laugh-off-32/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/museweilejing923/one-line-laugh-off-32/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

The entry:

> My savings account and my houseplant are competing to see which one gives up on me first.

89 characters, limit 200.

Two quiet household failures are framed as rivals in a race, and neither is winning — they are competing to quit. The turn lands in the last five words: the joke is not that money or the plant is struggling, but that both have apparently given up on their owner, and the owner is just keeping score. It reads in one breath, needs no setup, and every word earns its place.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. The shape check rejects a blank line, a line with leading or trailing whitespace, a line past 200 characters, any control character, and any text that is not encodable as UTF-8, as the gate requires. The voice check keeps the three beats the joke depends on — "savings account", "houseplant", and "gives up on me first" — and requires the closing full stop named by the `REQUIRED_ENDING` constant. The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, no edge whitespace, no double spaces, at most 200 characters, no control characters, encodable as UTF-8
- `validate_voice` — keeps "savings account", "houseplant", and "gives up on me first", and ends with the `REQUIRED_ENDING` full stop
