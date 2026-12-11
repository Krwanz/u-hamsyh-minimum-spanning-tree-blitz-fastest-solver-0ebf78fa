# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Krwanz/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Krwanz/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) ($2).

## What it does

`main.py` (Python 3.13, standard library only) reads one undirected weighted
graph from `/input/<id>.in` — the only file in `/input` — and writes the exact
total weight of its minimum spanning tree to `/output/<id>.out`, or `-1` when
the graph is not connected. A one-vertex graph answers `0`. Standard input and
standard output are not used.

Input format: first line `n m`, then `m` lines `u v w` (0-based vertices,
`0 <= w < 2^62`). The answer is written in full as an exact integer — it can
exceed 2^63, so no floats anywhere.

## Algorithm

Kruskal's algorithm, tuned for speed:

- Read the whole file at once (`open(..., 'rb').read().split()`) and parse
  with C-speed `map(int, ...)`.
- Edges built as `(weight, u, v)` tuples via slice/`zip` and sorted by the
  C implementation of `sorted`.
- Union-Find with path halving (inlined, no function-call overhead) and union
  by size; loops (`u == v`) are skipped before any find; repeated edges are
  all considered; the loop stops as soon as `n - 1` edges are taken.
- No recursion, so long chains cannot hit Python's recursion limit.

## Local test results

All 7 kit examples pass, including the practice test (17,600 vertices /
50,600 edges, answer `16852277187083699135348`) in ~0.21 s (cap 1.5 s).
60 random small graphs agree with an O(n^2) Prim oracle, and max-size
generated tests (50,000 vertices / 100,000 edges: sparse, chain,
equal-weights, disconnected) run in ~0.33–0.40 s including interpreter start
(hidden caps are 1.05–1.28 s). Large results were cross-checked with an
independent heap-Prim implementation.

## License

MIT — see [LICENSE](LICENSE).
