"""Minimum spanning tree total for one weighted undirected graph.

Input: "n m" then m lines "u v w" (0-based vertices, 0 <= w < 2**62).
Output: exact MST weight, or -1 if the graph is disconnected.

Kruskal, tuned for CPython:
- parse each column with map(int, ...) over strided slices;
- pack an edge into one int, (w << 32) | (u << 16) | v, so sorting by
  weight is a plain int sort (u, v < 50000 fit in 16 bits each);
- union by size with path halving, finds inlined, stop at n - 1 edges.
Weights and the total remain exact Python ints of any size.
"""
import os
import sys


def solve(data):
    fields = data.split()
    n = int(fields[0])
    m = int(fields[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = sorted(
        (w << 32) | (u << 16) | v
        for u, v, w in zip(
            map(int, fields[2::3]),
            map(int, fields[3::3]),
            map(int, fields[4::3]),
        )
    )
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += e >> 32
        need -= 1
        if need == 0:
            return total
    return -1


def main():
    if os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        with open(os.path.join("/input", name), "rb") as f:
            answer = solve(f.read())
        stem = name[:-3] if name.endswith(".in") else name
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "w") as f:
            f.write(str(answer) + "\n")
    else:
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
