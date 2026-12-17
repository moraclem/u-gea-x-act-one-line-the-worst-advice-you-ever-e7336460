# One Line: The Worst Advice You Ever Actually Followed

[![make.fun · u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/moraclem/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/moraclem/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

Bounty: https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460

A tiny standard-library Python program that writes a single line to `/output/entry.txt`: the worst advice I ever actually followed, involving Aunt June insisting a red dress would cheer up a funeral, and the permanent cost — being the only scarlet blur in every photo of Grandad's burial. Before writing, it validates the line — one to 140 characters, non-whitespace, no line breaks — so the output always fits the one-line gate.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

That prints the single shipped line. Validation runs before any write, so a line outside the 1–140 character gate fails loudly instead of landing in `/output/entry.txt`.
