import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# 建立圖形（可替換成任何 nx 圖）
G = nx.karate_club_graph()

# ── 計算中心性指標 ──────────────────────────────────────────
metrics = {
    "degree":      nx.degree_centrality(G),
    "betweenness": nx.betweenness_centrality(G),
    "closeness":   nx.closeness_centrality(G),
    "pagerank":    nx.pagerank(G, alpha=0.85),
    "eigenvector": nx.eigenvector_centrality(G, max_iter=500),
}

# ── 建立特徵矩陣 X ─────────────────────────────────────────
df = pd.DataFrame(metrics)
df.index.name = "node"

scaler = MinMaxScaler()
df_scaled = pd.DataFrame(
    scaler.fit_transform(df),
    index=df.index,
    columns=df.columns,
)

df.to_csv("feature_matrix.csv")
df_scaled.to_csv("feature_matrix_scaled.csv")
print("=== Feature Matrix (top 10) ===")
print(df.head(10).to_string())

# ── 社群偵測 ───────────────────────────────────────────────
communities = nx.community.greedy_modularity_communities(G)
community_map = {}
for cid, members in enumerate(communities):
    for node in members:
        community_map[node] = cid

print(f"\n偵測到 {len(communities)} 個社群")
for cid, members in enumerate(communities):
    print(f"  Community {cid}: {sorted(members)}")

# ── 視覺化 ─────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# 左圖：社群著色網路圖
pos = nx.spring_layout(G, seed=42)
colors = [community_map[n] for n in G.nodes()]
sizes  = [df.loc[n, "pagerank"] * 5000 for n in G.nodes()]

nx.draw_networkx(
    G, pos, ax=axes[0],
    node_color=colors,
    node_size=sizes,
    cmap=plt.cm.Set2,
    with_labels=True,
    font_size=8,
    edge_color="#cccccc",
)
axes[0].set_title("Network — color=community, size=PageRank")
axes[0].axis("off")

# 右圖：特徵矩陣 Heatmap（正規化後 Top-15 節點）
top15 = df_scaled.nlargest(15, "pagerank")
im = axes[1].imshow(top15.values.T, aspect="auto", cmap="YlOrRd")
axes[1].set_xticks(range(len(top15)))
axes[1].set_xticklabels(top15.index, fontsize=8)
axes[1].set_yticks(range(len(df.columns)))
axes[1].set_yticklabels(df.columns, fontsize=9)
axes[1].set_title("Feature Matrix Heatmap (Top-15 by PageRank)")
axes[1].set_xlabel("Node")
plt.colorbar(im, ax=axes[1], label="Normalized Score")

plt.tight_layout()
plt.savefig("centrality_features.png", dpi=150)
plt.show()
print("\n已儲存 feature_matrix.csv、feature_matrix_scaled.csv、centrality_features.png")
