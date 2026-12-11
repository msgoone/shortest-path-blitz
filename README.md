# Shortest Path Blitz — per-source Dijkstra + Dial buckets, 25k nodes, 60k edges, 50k queries, exact 10^16 answers

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=badge&utm_medium=readme)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/msgoone/shortest-path-blitz/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=badge&utm_medium=readme)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/msgoone/shortest-path-blitz/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=badge&utm_medium=readme)

Exact directed shortest paths in Python 3.13 (standard library only).
Reads the single case file in `/input`, writes one answer per query
to `/output`.

## How it works

- Queries are grouped by source and identical pairs deduplicated, so
  each different source is searched once; `s == t` answers 0 directly.
- Each search stops as soon as every target asked from that source is
  settled — it never explores past the last needed target.
- Dispatch by weight shape: when every weight is 0, 1 or 2, Dial's
  algorithm with circular buckets (modulo 2*maxw+1) replaces the heap;
  otherwise binary-heap Dijkstra. Both handle zero-weight cycles,
  parallel edges, self-loops and weights up to 10^12 with exact
  integer arithmetic (answers past 2^53 stay exact).
- One shared distance array is reused across sources and reset via a
  touched-node list, so hundreds of sources over small graphs pay no
  O(N) setup each.
- Fast parse with `map(int, data.split())`; unreachable targets
  answer -1.

## Verification

- All 4 public examples match the reference outputs, including the
  13,003-node practice test.
- 300 random small graphs (weights 0, 0-1, 0-2, 0-5 and 0-10^12,
  self-loops and parallel edges included) match a naive
  Bellman-Ford reference exactly.
- Local CPU (this machine, two runs): practice ~101-115 ms;
  synthetic hidden-test shapes: sparse 15k ~91-96 ms, 0/1/2-weight
  ties ~75-77 ms, grid-like ~136-147 ms, 50k repeated queries
  ~145-147 ms, 150 disjoint small graphs / ~1,050 queries
  ~74-91 ms.
