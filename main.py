"""Exact single-source shortest paths on a sparse directed graph.

Input:  N M Q, then M edges u v w (non-negative w), then Q queries s t.
Output: one exact distance per query, or -1 when unreachable.

Queries sharing a source share one Dijkstra run, and each run stops as
soon as every target asked from that source has been settled.
"""

import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    q = int(next(it))

    graph = [[] for _ in range(n)]
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        w = int(next(it))
        if 0 <= u < n and 0 <= v < n:
            graph[u].append((v, w))

    queries = []
    by_source = {}
    for i in range(q):
        s = int(next(it))
        t = int(next(it))
        queries.append((s, t))
        by_source.setdefault(s, []).append(i)

    answers = [-1] * q
    for s, idxs in by_source.items():
        if not 0 <= s < n:
            continue
        wanted = {queries[i][1] for i in idxs if 0 <= queries[i][1] < n}
        if not wanted:
            continue
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        settled = {}
        while heap and len(settled) < len(wanted):
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in wanted:
                settled[u] = d
            for v, w in graph[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for i in idxs:
            t = queries[i][1]
            answers[i] = settled.get(t, -1)

    sys.stdout.write("\n".join(map(str, answers)))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
