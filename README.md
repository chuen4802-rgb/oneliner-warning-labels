# Machine-Written Warning Labels, One Line Each

[![make.fun · u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/chuen4802-rgb/oneliner-warning-labels/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/chuen4802-rgb/oneliner-warning-labels/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

- Competition: Machine-Written Warning Labels, One Line Each
- Slug: `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`
- Prize: $2 (1st place $0.63, down to 10th place $0.02)
- Deadline: 2026-12-06 22:00 CST (2026-12-06T14:00:00Z)

## Entry

> WARNING: This treadmill has logged 312 workouts, 311 of which were you hanging laundry on it while it quietly calculated your excuses.

- Characters: 134 (gate requires 1–200, UTF-8, not only whitespace)
- One sentence, one line, no trailing newline.
- Product: a treadmill. Voice: a machine filing an honest complaint about
  its owner — it has been watching, it has kept count, and the punchline
  ("calculated your excuses") lands on the last words.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`, then immediately reads it back and asserts the
bytes match the entry exactly.

## Determinism

`main.py` is fully deterministic: the entry is a fixed string constant.
No randomness, no network, no clock, no input files. Every run writes the
same 134 characters to `/output/entry.txt`.
