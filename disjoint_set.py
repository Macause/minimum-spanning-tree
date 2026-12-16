"""用互斥集合（Union-Find）追蹤頂點之間的連通關係。"""



class DisjointSet:
    """每個集合用一棵樹表示，樹根是集合的代表。

    parent[x] 是 x 的父節點，根節點指向自己。
    size 只在根節點記錄集合大小。頂點從 1 開始編號，索引 0 不使用。"""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("number of vertices must be non-negative")
        # 起初每個頂點各自形成一個集合，因此共有 n 個連通分量。
        self.parent = list(range(n + 1))
        self.size = [1] * (n + 1)
        self.components = n

    def find(self, x: int) -> int:
        """找出 x 所屬集合的根，並壓縮沿途的路徑。"""
        # 先沿父節點往上走，直到找到指向自己的根節點。
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # 再從 x 走一次，將沿途節點直接接到根，縮短下次查找的路徑。
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x: int, y: int) -> bool:
        """合併兩個集合。成功時回傳 True，兩點已連通時回傳 False。"""
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        # 讓較小的樹接到較大的樹下方，避免樹長得過深。
        if self.size[root_x] < self.size[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]
        self.components -= 1
        return True
