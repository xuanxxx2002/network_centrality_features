# network-centrality-features

使用 NetworkX 計算多項中心性指標，建立節點特徵矩陣（X matrix），並透過社群偵測與熱力圖進行視覺化分析。

![image](https://github.com/xuanxxx2002/network_centrality_features/blob/main/centrality_features.png)

## 分析內容

| 指標 | 說明 |
|---|---|
| Degree Centrality | 節點的直接連結數量 |
| Betweenness Centrality | 節點作為橋樑的重要程度 |
| Closeness Centrality | 節點與其他節點的平均距離 |
| PageRank | 節點的整體影響力 |
| Eigenvector Centrality | 考量鄰居影響力的節點重要性 |

## 輸出

| 檔案 | 內容 |
|---|---|
| `feature_matrix.csv` | 原始特徵矩陣（5 項指標）|
| `feature_matrix_scaled.csv` | Min-Max 正規化後的特徵矩陣 |
| `centrality_features.png` | 社群著色網路圖（左）＋ 特徵熱力圖（右）|

## 快速開始

**安裝依賴**

```bash
python -m pip install networkx matplotlib pandas scipy scikit-learn
```

**執行**

```bash
python network_centrality_features.py
```

## 資料集

預設使用 [Zachary's Karate Club](https://en.wikipedia.org/wiki/Zachary%27s_karate_club)（34 節點、78 邊），可替換 `G = nx.karate_club_graph()` 為任何 NetworkX 圖形。
