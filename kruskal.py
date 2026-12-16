"""使用 Kruskal 演算法求最小生成樹。"""

from disjoint_set import DisjointSet
from graph import Edge, SparseGraph
from merge_sort import merge_sort


def kruskal(graph: SparseGraph) -> tuple[list[Edge], float, int]:
    """依序回傳選取的邊、總權重和連通分量數。

    從最輕的邊開始檢查，只選取能連接不同分量的邊。
    若兩端已連通，再加入這條邊就會形成環。
    掃描完仍有多個分量時，所選的邊構成最小生成森林。"""
    disjoint_set = DisjointSet(graph.n)
    chosen: list[Edge] = []
    total = 0.0
    for edge in merge_sort(graph.edges, key=Edge.sort_key):
        if disjoint_set.union(edge.u, edge.v):
            chosen.append(edge)
            total += edge.weight
            # 所有頂點都已連通，此時恰好選了 n − 1 條邊。
            if disjoint_set.components == 1:
                break
    return chosen, total, disjoint_set.components
