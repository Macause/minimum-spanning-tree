"""以列鏈結串列與元素鏈結串列儲存稀疏矩陣。

改自第四次作業 https://github.com/Macause/Sparse-Matrix/blob/main/sparse_matrix.py
輸入第一行為列數與欄數，接著每列輸入「欄號 值」配對，以 0 結尾。
列號與欄號都從 1 開始；不建立完整的二維陣列。
"""


import math

from merge_sort import merge_sort


def _parse_number(token: str, what: str) -> float:
    try:
        # 將輸入轉成數值，並排除無限大與 NaN。
        value = float(token)
    except ValueError:
        raise ValueError(f"expected a number for {what}, got {token!r}") from None
    if not math.isfinite(value):
        raise ValueError(f"{what} must be finite, got {token!r}")
    return value


class ElementNode:
    """同一列中的非零元素，依欄號遞增串接。"""

    def __init__(self, col, value, next_node=None):
        self.col = col           # 這個元素的欄號，從 1 開始
        self.value = value       # 這個位置的非零數值
        self.next = next_node    # 指向同一列的下一個元素


class RowNode:
    """每一列都有入口節點，全零列的 first 為 None。"""

    def __init__(self):
        self.first = None        # 指向本列第一個元素；None 表示全零列
        self.next = None         # 指向下一列的入口節點


class SpaceMatrix:
    """使用 O(rows + 非零元素數) 空間的稀疏矩陣。"""

    def __init__(self, rows, cols):
        # 只建立列入口，不為每個矩陣位置建立元素節點。
        self.rows = rows
        self.cols = cols
        self.first_row = None
        tail = None              # 記錄目前最後一個列節點
        for _ in range(rows):
            node = RowNode()
            if tail is None:
                # 第一個列節點成為整個矩陣的入口。
                self.first_row = node
            else:
                # 將新列接到原本最後一列的後面。
                tail.next = node
            tail = node

    @classmethod
    def read(cls, text: str):
        """讀取方形鄰接矩陣，同列重複的欄號只保留最小非零權重。"""
        tokens = text.split()
        if len(tokens) < 2:
            raise ValueError("input must start with the matrix dimensions m n")
        m_value = _parse_number(tokens[0], "row count")
        n_value = _parse_number(tokens[1], "column count")
        if m_value != int(m_value) or n_value != int(n_value):
            raise ValueError("matrix dimensions must be integers")
        m, n = int(m_value), int(n_value)
        if m != n:
            raise ValueError(
                f"adjacency matrix must be square, but got {m} x {n}"
            )
        if n < 1:
            raise ValueError("the graph must contain at least one vertex")

        pos = 2
        # 每列至少需要一個結尾的 0，先檢查長度再配置列節點。
        if n > len(tokens) - 2:
            raise ValueError("missing matrix rows or terminating 0")
        matrix = cls(m, n)
        row = matrix.first_row

        for i in range(1, n + 1):
            values = {}
            while True:
                if pos >= len(tokens):
                    raise ValueError(f"row {i} is missing its terminating 0")
                column_value = _parse_number(tokens[pos], f"column in row {i}")
                pos += 1
                if column_value == 0:
                    break
                if column_value != int(column_value):
                    raise ValueError(f"column in row {i} must be an integer")
                column = int(column_value)
                if not 1 <= column <= n:
                    raise ValueError(
                        f"column {column} in row {i} is outside 1..{n}"
                    )
                if pos >= len(tokens):
                    raise ValueError(f"row {i} ends after a column with no weight")
                weight = _parse_number(tokens[pos], f"weight in row {i}")
                pos += 1
                # 沿用第四次作業的規則，權重為 0 表示沒有邊，仍須繼續讀取這一列。
                if weight == 0:
                    continue
                if column not in values or weight < values[column]:
                    values[column] = weight

            # 按欄號依序接到列尾，避免每次插入都從列首重新搜尋。
            tail = None
            for column in merge_sort(values):
                node = ElementNode(column, values[column])
                if tail is None:
                    row.first = node
                else:
                    tail.next = node
                tail = node
            row = row.next

        if pos != len(tokens):
            raise ValueError("unexpected extra data after the last matrix row")
        return matrix

    def iter_nonzero(self):
        """逐列產生（列號、欄號、權重）。空列也計入列號，才能保留頂點編號。"""
        row = self.first_row
        for i in range(1, self.rows + 1):
            node = row.first
            while node is not None:
                yield i, node.col, node.value
                node = node.next
            row = row.next
