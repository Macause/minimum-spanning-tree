#!/usr/bin/env python3
"""第七次程式作業：最小生成樹。

讀取無向加權圖，先印出總權重，再列出選取的邊。
省略檔名時從標準輸入讀取資料。加上 --plot 可另存比較圖。

執行範例：
    python main.py sample_input.txt
    python main.py sample_input.txt --plot mst.png"""

import argparse
import sys
from pathlib import Path

from graph import Edge, format_number, parse_sparse_graph
from kruskal import kruskal
from visualization import plot_graph


def format_result(
    chosen: list[Edge], total: float, components: int
) -> str:
    # 依連通分量數決定顯示生成樹或生成森林，再列出各邊的端點與權重。
    lines: list[str] = []
    if components == 1:
        lines.append(
            f"Minimum spanning tree weight: {format_number(total)}"
        )
    else:
        lines.append(
            "The graph is disconnected, so no spanning tree exists."
        )
        lines.append(
            "Minimum spanning forest weight: "
            f"{format_number(total)} ({components} components)"
        )
    lines.append(f"Edges ({len(chosen)}):")
    for edge in chosen:
        lines.append(
            f"{edge.u} - {edge.v} : {format_number(edge.weight)}"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Minimum spanning tree by Kruskal's algorithm."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default="-",
        help="sparse-matrix input file (default: read from stdin)",
    )
    parser.add_argument(
        "--plot",
        metavar="PNG",
        help="also draw the graph and its MST to this image file",
    )
    args = parser.parse_args(argv)

    try:
        if args.input == "-":
            text = sys.stdin.read()
        else:
            text = Path(args.input).read_text(encoding="utf-8-sig")
        graph = parse_sparse_graph(text)
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    chosen, total, components = kruskal(graph)
    print(format_result(chosen, total, components))

    if args.plot:
        try:
            plot_graph(graph, chosen, Path(args.plot))
        except ImportError:
            print(
                "error: --plot needs matplotlib, which is not installed",
                file=sys.stderr,
            )
            return 1
        print(f"Plot written to {args.plot}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
