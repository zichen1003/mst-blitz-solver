# MST Blitz Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zichen1003/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zichen1003/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum spanning tree solver in Python 3.13, built for make.fun's
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty.

## Method

Kruskal's algorithm with union-find (path halving + union by size) and fast
whole-file integer parsing. Exact Python integers throughout, so weights up
to 2^62 - 1 and totals past 2^63 are exact.

## I/O

Reads the graph from `/input/<id>.in` (first line `n m`, then `m` lines
`u v w`) and writes the MST total weight — or `-1` when the graph is not
connected — to `/output/<id>.out`.

## Performance

~0.39 s on a random 50,000-vertex / 100,000-edge graph (Python 3.12, local),
verified against brute-force Prim on 300 small random graphs.
