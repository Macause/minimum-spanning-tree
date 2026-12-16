"""將稀疏鄰接矩陣轉成無向加權圖。"""

from sparse_matrix import SpaceMatrix


class Edge:
    """無向邊的端點統一按 u < v 排列，方便辨認重複的邊。"""

    def __init__(self, u: int, v: int, weight: float) -> None:
        self.u = u
        self.v = v
        self.weight = weight

    def sort_key(self) -> tuple[float, int, int]:
        # 先比較權重，同權重時依端點編號排序，讓選邊結果固定。
        return (self.weight, self.u, self.v)


class SparseGraph:
    """n 是頂點總數，包含孤立頂點。edges 儲存去除重複後的邊。"""

    def __init__(self, n: int, edges: list[Edge]) -> None:
        self.n = n
        self.edges = edges


def parse_sparse_graph(text: str) -> SparseGraph:
    """第一行為矩陣的列數與欄數，兩者必須相等。

    第 i 列依序列出「鄰點編號、權重」，以單獨的 0 結束。
    例如第 1 列為 2 4 3 1 0，表示邊 1–2 的權重為 4，邊 1–3 的權重為 1。"""
    matrix = SpaceMatrix.read(text)
    best: dict[tuple[int, int], float] = {}
    for i, column, weight in matrix.iter_nonzero():
        if column == i:
            continue  # 自環只連回自己，無法連接不同頂點。
        # 將兩個方向視為同一條邊。若重複出現，只保留最小權重。
        key = (i, column) if i < column else (column, i)
        if key not in best or weight < best[key]:
            best[key] = weight

    edges = [Edge(u, v, w) for (u, v), w in best.items()]
    return SparseGraph(n=matrix.rows, edges=edges)


def format_number(value: float) -> str:
    """整數省略小數點，其他權重最多顯示 10 位有效數字。"""
    if value == int(value):
        return str(int(value))
    return f"{value:.10g}"
