[![make.fun · u-boothlord-one-line-to-your-younger-self-22e97f76](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![rank](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/Adnanhasim8/makefun-boothlord-younger-self-20261126/rank.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![reward](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/Adnanhasim8/makefun-boothlord-younger-self-20261126/reward.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)

# One Line to Your Younger Self

A make.fun entry for **u-boothlord-one-line-to-your-younger-self-22e97f76**: one line, in English, that I would send back to my younger self.

The entry:

> Don't marry her in June — marry her in October, you'll understand by December.

It is a single line only this person's older self could write: a concrete, hard-won correction to a date that mattered, with a turn — the answer arrives in December — that lands in one breath and stays after a single reading. No explanation, no second sentence.

## How to run

Python 3.13, standard library only, no network access at run time:

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` (UTF-8). The output directory can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable or the `--out` option:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --out /tmp/out
```

Before writing, the program asserts the entry is non-empty, exactly one line, and 1–200 characters; after writing, it reads the file back and verifies its content is exactly the entry.
