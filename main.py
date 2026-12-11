import glob
from heapq import heappop, heappush

# Queries grouped by source; each Dijkstra run stops once every
# target for that source has been settled.


def main():
    path = glob.glob("/input/*")[0]
    nums = list(map(int, open(path, "rb").read().split()))
    n_nodes, n_edges, n_queries = nums[0], nums[1], nums[2]
    graph = [[] for _ in range(n_nodes)]
    pos = 3
    for _ in range(n_edges):
        u, v, w = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        if 0 <= u < n_nodes and 0 <= v < n_nodes and u != v:
            graph[u].append((v, w))
    by_source = {}
    for qi in range(n_queries):
        s, t = nums[pos], nums[pos + 1]
        pos += 2
        by_source.setdefault(s, []).append((t, qi))

    answers = [-1] * n_queries
    inf = float("inf")
    for source, targets in by_source.items():
        pending = {}
        for t, qi in targets:
            if t == source:
                answers[qi] = 0
            else:
                pending.setdefault(t, []).append(qi)
        if not pending or not (0 <= source < n_nodes):
            continue
        dist = [inf] * n_nodes
        dist[source] = 0
        heap = [(0, source)]
        remaining = len(pending)
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            hit = pending.pop(u, None)
            if hit is not None:
                for qi in hit:
                    answers[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in graph[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

    stem = path.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as fh:
        fh.write("\n".join(map(str, answers)) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()
