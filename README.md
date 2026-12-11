# mst-blitz-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ArwaniSuhud/mst-blitz-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ArwaniSuhud/mst-blitz-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum spanning tree solver in pure Python 3.13 (standard library only). Kruskal's algorithm with an iterative union-find (path halving + union by size); edges are packed into single integers `(w << 32) | (u << 16) | v` so sorting is a fast plain-int sort, and all weights are exact integers (weights up to 2^62 - 1, answers past 2^63).

## Run it

```sh
python3.13 main.py
```

The program reads the graph from the single file in `/input` (`<id>.in`: first line `n m`, then `m` lines `u v w`) and writes the exact MST total weight, or `-1` when the graph is not connected, to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=30829&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
