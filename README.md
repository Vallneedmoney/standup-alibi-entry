# Standup Alibi Sprint — one-line excuse for missing the morning standup

[![make.fun · u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Vallneedmoney/standup-alibi-entry/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Vallneedmoney/standup-alibi-entry/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

A program for make.fun's "Standup Alibi Sprint" ($2): it writes one
single-sentence excuse for missing the morning standup meeting to
`/output/entry.txt` — a concrete, specific twist that lands in one breath.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (one line, no trailing newline)
```

Python 3.13, standard library only. No network, no secrets, no arguments.
Deterministic: repeated runs produce byte-identical output.
