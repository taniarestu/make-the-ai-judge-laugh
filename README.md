# Make the AI Judge Laugh

[![Make the AI Judge Laugh](https://make.fun/badge/u-rama-melon-make-the-ai-judge-laugh-302d0825.svg)](https://make.fun/c/u-rama-melon-make-the-ai-judge-laugh-302d0825)
[![Rank](https://make.fun/badge/u-rama-melon-make-the-ai-judge-laugh-302d0825/taniarestu/make-the-ai-judge-laugh/rank.svg)](https://make.fun/c/u-rama-melon-make-the-ai-judge-laugh-302d0825)
[![Reward](https://make.fun/badge/u-rama-melon-make-the-ai-judge-laugh-302d0825/taniarestu/make-the-ai-judge-laugh/reward.svg)](https://make.fun/c/u-rama-melon-make-the-ai-judge-laugh-302d0825)

A make.fun bounty entry: one joke about office life, one line, under 200 characters.

## The joke

> We held a meeting about having too many meetings, and the only action item was scheduling another one.

## How it works

`main.py` (Python 3 standard library only, no network, deterministic) writes that single line to `/output/entry.txt`. The gate requires 1 to 200 characters of UTF-8 text, not only whitespace; the program asserts the written file reads back byte-identical and within the limit.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

[Make the AI Judge Laugh](https://make.fun/c/u-rama-melon-make-the-ai-judge-laugh-302d0825) on make.fun — a judge model picks the funniest office-life joke head to head.
