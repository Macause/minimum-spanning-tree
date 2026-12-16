"""並排繪製原圖與 Kruskal 演算法選出的邊。"""

import math
from pathlib import Path

from graph import Edge, SparseGraph, format_number


def plot_graph(graph: SparseGraph, chosen: list[Edge], path: Path) -> None:
    """將頂點等距排在圓周上，兩張圖使用相同位置，方便對照。

    只有繪圖時才載入 Matplotlib，單純計算最小生成樹時不需要安裝此套件。"""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    positions = {
        v: (
            math.cos(2 * math.pi * (v - 1) / graph.n),
            math.sin(2 * math.pi * (v - 1) / graph.n),
        )
        for v in range(1, graph.n + 1)
    }
    chosen_keys = {(e.u, e.v) for e in chosen}

    title = "Minimum spanning tree" if len(chosen) == graph.n - 1 else "Minimum spanning forest"
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    # 左圖畫出所有邊，右圖只畫選中的邊，兩圖都保留孤立頂點。
    for ax, highlight in zip(axes, (False, True)):
        for edge in graph.edges:
            x1, y1 = positions[edge.u]
            x2, y2 = positions[edge.v]
            in_tree = (edge.u, edge.v) in chosen_keys
            if highlight and not in_tree:
                continue
            ax.plot(
                [x1, x2],
                [y1, y2],
                color="#c0392b" if highlight else "#b0b0b0",
                linewidth=2.4 if highlight else 1.0,
                zorder=1,
            )
            ax.text(
                0.6 * x1 + 0.4 * x2,
                0.6 * y1 + 0.4 * y2,
                format_number(edge.weight),
                fontsize=9,
                ha="center",
                va="center",
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.5},
                zorder=2,
            )
        for v, (x, y) in positions.items():
            ax.scatter([x], [y], s=260, color="#2e5f8a", zorder=3)
            ax.text(
                x, y, str(v), color="white", fontsize=10,
                ha="center", va="center", zorder=4,
            )
        ax.set_title("Input graph" if not highlight else title)
        ax.set_aspect("equal")
        ax.margins(0.12)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)
