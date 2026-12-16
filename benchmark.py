"""固定種子產生連通圖，分別量測解析與最小生成樹的時間。"""
from random import Random
from statistics import median
from time import perf_counter

from graph import parse_sparse_graph
from kruskal import kruskal


def make_input(n, m):
    rng = Random(7 + n + m)
    # 先連成一條路徑，確保所有頂點可達。其餘的邊不重複。
    pairs = {(i, i + 1) for i in range(1, n)}
    while len(pairs) < m:
        a, b = rng.sample(range(1, n + 1), 2)
        pairs.add((min(a, b), max(a, b)))
    rows = [[] for _ in range(n)]
    for a, b in pairs:
        rows[a - 1].append(f"{b} {rng.randint(1, 1000)} ")
    return "\n".join([f"{n} {n}"] + ["".join(r) + "0" for r in rows])


def measure(text):
    start = perf_counter()
    graph = parse_sparse_graph(text)
    split = perf_counter()
    edges, total, count = kruskal(graph)
    end = perf_counter()
    assert count == 1 and len(edges) == graph.n - 1
    return split - start, end - split, end - start


if __name__ == "__main__":
    print("vertices,edges,parse_ms,kruskal_ms,total_ms")
    for n in [100, 200, 400, 600, 800, 1000, 10000, 50000]:
        for m in ([3*n, 10*n] if n <= 1000 else [3*n]):
            text = make_input(n, m)
            times = [measure(text) for _ in range(3)]
            print(n, m, *(f"{1000*median(t):.2f}" for t in zip(*times)), sep=",")
