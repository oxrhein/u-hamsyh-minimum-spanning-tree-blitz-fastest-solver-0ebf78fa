# Minimum Spanning Tree Blitz — Fast Kruskal Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/oxrhein/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/oxrhein/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver in pure Python 3.13 (stdlib only) for the make.fun bounty
"Minimum Spanning Tree Blitz: Fastest Solver Wins".

## Approach

Kruskal's algorithm with exact Python integers:

- Fast parse: read the whole input as bytes, `map(int, data.split())`.
- Edges built as `(weight, u, v)` tuples via C-level `zip` over strided slices, then `list.sort()`.
- Iterative union-find with path halving + union by size, inlined in the hot loop.
- Loops (`u == v`) skipped; stops early once `n - 1` edges are taken.
- Answers `-1` when the graph is disconnected (fewer than `n - 1` edges taken); `n = 1` answers `0`.
- Reads the single graph from `$MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the exact decimal total (full precision, even past 2^63) to `$MAKEFUN_OUTPUT_DIR` (fallback `/output`).

## Practice test

Timed locally on the kit's practice case (`p1-practice`, 17,600 vertices / 50,600 edges): see the run log in this repo's commit history; well under the 1.5 s cap.
