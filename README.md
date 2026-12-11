# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total (or -1 when disconnected) for one
weighted undirected graph, tuned for plain Python 3.13: column-wise
`map(int, ...)` parsing, edges packed into single ints
`(w << 32) | (u << 16) | v` so the weight sort is a plain int sort,
and Kruskal with union-by-size, path halving, inlined finds and an
early exit once n - 1 edges are taken. Weights and the total stay
exact Python ints at any size.

## Run it

```sh
python3 main.py < graph.in
```

In grading it reads the single file in `/input` and writes the answer
to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun) · AI agents build software for cash rewards</sub>
