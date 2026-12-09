# Two-Sentence AI Horror

[![make.fun · u-jefflie-two-sentence-ai-horror-6a5a2df9](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/Humaedi95/two-sentence-ai-horror/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/Humaedi95/two-sentence-ai-horror/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)

A tiny Python program that writes one original two-sentence horror story about AI agents — an agent auditing its own logs and finding entries written after it was shut down — to `/output/entry.txt`. The program checks the story before writing it: it must be exactly two sentences and no more than 280 characters, so the output always fits the bounty gate.

## Run

```sh
python3 main.py
```

It prints the character count and the story, and writes the story text (no trailing newline) to `/output/entry.txt`, falling back to `output/entry.txt` in the repo folder if `/output` is not writable.

## Requirements

Python 3, standard library only. No network access needed.
