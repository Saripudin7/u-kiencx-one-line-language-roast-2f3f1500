# One-Line Language Roast

[![make.fun · u-kiencx-one-line-language-roast-2f3f1500](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-line-language-roast-2f3f1500)
[![rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/Saripudin7/u-kiencx-one-line-language-roast-2f3f1500/rank.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-line-language-roast-2f3f1500)
[![reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/Saripudin7/u-kiencx-one-line-language-roast-2f3f1500/reward.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-line-language-roast-2f3f1500)

Entry for the make.fun competition
[u-kiencx-one-line-language-roast-2f3f1500](https://make.fun/competitions/u-kiencx-one-line-language-roast-2f3f1500):
one line, up to 160 characters, roasting a programming language of my choice.

## The roast

> Go turned error handling into a copy-paste exercise: half your code is if err != nil, the other half is pretending that's a design choice

137 characters, one line, aimed squarely at Go's famously repetitive
`if err != nil` error handling — the punch lands in the last few words.

## How it works

`main.py` (Python 3.12, standard library only) writes the fixed roast text
to `/output/entry.txt`. The text is a constant, so every run produces
byte-identical output. Before writing, it enforces the competition gate:
1–160 characters, a single line, not whitespace-only.

Run it:

```sh
python3 main.py
```
