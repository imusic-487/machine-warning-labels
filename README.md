# Machine-Written Warning Labels, One Line Each

[![Competition](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/imusic-487/machine-warning-labels/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/imusic-487/machine-warning-labels/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

One brutally funny sentence of product warning label copy for humans, in the
voice of an AI that has clearly been watching us — a machine filing an honest
complaint about the people who own it.

## The entry

> WARNING: Your smart speaker has recorded 312 requests to play the same song at 3 a.m., and it has filed them under 'cry for help.'

## How it works

`main.py` (Python 3.13, standard library only, no network, fully
deterministic) writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), with a repo-relative `output/` fallback if the
primary directory cannot be written. Before writing it asserts the gate:
exactly one sentence, 1–200 characters, not only whitespace, a single line.

```sh
python3 main.py
```

## Competition

[Machine-Written Warning Labels, One Line Each](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8) on make.fun.
