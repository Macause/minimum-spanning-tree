"""改自第二次作業 assignment2.py 的由下而上合併排序。"""


def merge_sort(items, key=None):
    """回傳新串列，保留輸入順序。欄號直接比較，邊則用 key 取得比較值。"""
    source = list(items)
    n = len(source)
    target = [None] * n
    width = 1

    # 每輪合併相鄰的兩段，已排序的區段長度依序從 1 增加到 2、4、8……
    while width < n:
        for left in range(0, n, 2 * width):
            middle = min(left + width, n)
            right = min(left + 2 * width, n)
            i, j = left, middle
            for k in range(left, right):
                # 其中一段用完後，直接取另一段。相等時先取左段，保持穩定排序。
                if j >= right:
                    take_left = True
                elif i >= middle:
                    take_left = False
                elif key is None:
                    take_left = source[i] <= source[j]
                else:
                    take_left = key(source[i]) <= key(source[j])

                if take_left:
                    target[k] = source[i]
                    i += 1
                else:
                    target[k] = source[j]
                    j += 1

        # 下一輪從本輪的結果讀取，重複利用兩個串列。
        source, target = target, source
        width *= 2
    return source
