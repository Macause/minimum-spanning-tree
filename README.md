# Assignment VII — Minimum Spanning Tree

在本目錄使用 Python 3.10 以上版本執行。只有繪圖需要 Matplotlib。

```powershell
python main.py sample_input.txt
python main.py sample_input.txt --plot mst.png
python -m unittest -v test_mst
python benchmark.py
```

## 程式架構

- `main.py` 處理命令列參數、讀檔和文字輸出。
- `sparse_matrix.py` 沿用[第四次作業](https://github.com/Macause/Sparse-Matrix/blob/main/sparse_matrix.py)的 SpaceMatrix、RowNode 和 ElementNode。read(text) 逐列建立鏈結串列，iter_nonzero() 依序產生非零元素。
- `graph.py` 走訪矩陣，略過自環並合併反向邊，將結果存成 SparseGraph 供 Kruskal 使用。
- `disjoint_set.py` 實作路徑壓縮與按大小合併。
- `merge_sort.py` 改自第二次作業 assignment2.py 的由下而上合併排序，供矩陣欄號與邊排序共用。排序 n 筆資料需要 O(n log n) 時間及 O(n) 額外空間。
- `kruskal.py` 使用互斥集合選邊，計算總權重與連通分量數。
- `visualization.py` 繪製輸入圖與最小生成樹或森林。
- `test_mst.py` 驗證輸入解析與選邊結果。

## 輸入與實作

第一行填 n n，接著依頂點編號 1 到 n 各寫一列。每列重複填「鄰點 權重」，最後用單獨的 0 結束。沿用第四次作業的稀疏矩陣慣例，權重 0 表示無邊。若兩端都記錄同一條邊，程式取較小權重。自環不參與選邊。

Kruskal 依權重由小到大選邊。同權重時依端點編號排序。Union-Find 透過路徑壓縮及按集合大小合併來追蹤連通分量。兩端已連通時加入該邊會形成環，因此跳過。若掃描完仍有多個分量，輸出最小生成森林。

令 V 為頂點數、E 為去重後的邊數、K 為輸入項目數。走訪矩陣只需 O(V + 非零元素數)。包含讀檔、逐列排序、雜湊表去重與 Kruskal 選邊，預期時間為 O(V + K + E log(E+1))。整份輸入一次讀入，空間為 O(V + K)。

## 範例驗算

依序選取 1–3、2–3、3–4。權重 4 和 5 的邊都會形成環，必須跳過。頂點 5 只有 4–5 可連接，因此總重為 1 + 2 + 3 + 6 = 12。mst.png 左圖為原圖，右圖為最小生成樹。

test_mst.py 另含單點、同權重、自環和重複邊、負小數、不連通、零值與四種格式錯誤測試。

## 效能實驗

執行 benchmark.py 會輸出 14 組連通圖的計時結果。每組測量三次，分別取解析、求解及合計時間的中位數，單位為毫秒。報告使用的結果保存在 data/timing.csv。
