"""驗證最小生成樹的選邊結果、特殊情況與輸入格式檢查。"""
import unittest
from pathlib import Path

from graph import parse_sparse_graph
from kruskal import kruskal
from merge_sort import merge_sort
from sparse_matrix import SpaceMatrix


class TestMergeSort(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(merge_sort([3, -1, 3, 0, 2]), [-1, 0, 2, 3, 3])

    def test_stability(self):
        # 兩個比較值為 2 的元素分屬左右兩半，合併後仍應維持原順序。
        data = [(2, "a"), (1, "b"), (2, "c")]
        result = merge_sort(data, key=lambda item: item[0])
        self.assertEqual(result, [(1, "b"), (2, "a"), (2, "c")])
        self.assertEqual(data, [(2, "a"), (1, "b"), (2, "c")])


class TestSparseMatrix(unittest.TestCase):
    def test_nonzero_entries(self):
        # 第二列為空，第三列的編號仍為 3。第一列的欄號未排序且有重複。
        matrix = SpaceMatrix.read("3 3 3 1.5 2 -2 3 8 0 0 1 4 2 0 0")
        self.assertEqual(list(matrix.iter_nonzero()), [
            (1, 2, -2), (1, 3, 1.5), (3, 1, 4)
        ])

    def test_duplicate_weights(self):
        # 同列與反向邊都有重複資料，應保留最小的非零權重。
        graph = parse_sparse_graph("2 2 2 1.5 2 7 0 1 3 0")
        self.assertEqual(kruskal(graph)[1], 1.5)


class TestMST(unittest.TestCase):
    def test_sample(self):
        # 頂點 5 只有一條邊可以連到其他頂點，選入後總權重為 1 + 2 + 3 + 6 = 12。
        graph = parse_sparse_graph(Path(__file__).with_name("sample_input.txt").read_text())
        edges, total, count = kruskal(graph)
        self.assertEqual((total, count), (12, 1))
        self.assertEqual([(e.u, e.v) for e in edges], [(1, 3), (2, 3), (3, 4), (4, 5)])

    def test_special_cases(self):
        # 每筆測試依序為情境、輸入、預期總權重、預期連通分量數。
        cases = [
            ("single vertex", "1 1 0", 0, 1),
            ("equal weights", "3 3 2 1 3 1 0 3 1 0 0", 2, 1),
            ("loop and duplicate", "2 2 1 -9 2 5 0 1 -1.5 0", -1.5, 1),
            ("two components", "4 4 2 3 0 0 4 4 0 0", 7, 2),
            ("zero means absent", "2 2 2 0 0 0", 0, 2),
        ]
        for name, data, weight, components in cases:
            with self.subTest(name=name):
                graph = parse_sparse_graph(data)
                edges, total, count = kruskal(graph)
                self.assertEqual((total, count), (weight, components))
                # 每次選邊都會合併兩個分量，因此邊數等於頂點數減去剩餘分量數。
                self.assertEqual(len(edges), graph.n - components)

    def test_invalid_input(self):
        # 依序測試非方陣、欄號超出範圍、缺少列尾的 0、最後一列後還有資料。
        for data in ("2 3 0 0", "2 2 3 1 0 0", "1 1", "1 1 0 0"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                parse_sparse_graph(data)
