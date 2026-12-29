"""Section 10 charts: Dimensity NPU timeline; MediaTek vs Qualcomm listed formats."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, save, tr
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

df = pd.read_csv(os.path.join(DATA, "10_mediatek.csv"))
fig, ax = plt.subplots(figsize=(12.5, 5.2))
ax.plot(df["year"], [1]*len(df), color=PALETTE["teal"], lw=2, zorder=1)
for i, r in df.iterrows():
    up = i % 2 == 0
    ax.scatter(r["year"], 1, s=150, color=PALETTE["blue"], edgecolor="white", lw=2, zorder=3)
    ax.annotate(f"{r['chip']}\n{r['apu']} · {r['date']}\n" + tr(r["note"]), (r["year"], 1), xytext=(0, 22 if up else -22),
                textcoords="offset points", ha="center", va="bottom" if up else "top", fontsize=8.8,
                arrowprops=dict(arrowstyle="-", color=PALETTE["muted"], lw=0.8))
ax.set_ylim(0.72, 1.28); ax.set_yticks([]); ax.set_xlim(2021.4, 2027.2); ax.set_xticks(range(2022, 2028))
ax.spines["left"].set_visible(False); ax.grid(False)
ax.set_xlabel("Year")
ax.set_title("MediaTek Dimensity flagships: what each generation added for quantized inference")
save(fig, "10_mediatek_roadmap")

d = pd.read_csv(os.path.join(DATA, "10_mediatek_vs_qualcomm.csv"))
fig, ax = plt.subplots(figsize=(10, 3.6))
cols = [("mediatek_9500_9600pro", "MediaTek Dimensity 9500 / 9600 Pro", PALETTE["teal"]),
        ("qualcomm_8elite_gen6", "Qualcomm 8 Elite Gen 6 family", PALETTE["blue"])]
for yi, (c, _, color) in enumerate(cols):
    for xi, v in enumerate(d[c]):
        ax.scatter(xi, yi, s=420, color=color if v == 2 else "white", edgecolor=color if v == 2 else PALETTE["slate"], lw=1.4, zorder=3)
ax.set_xticks(range(len(d))); ax.set_xticklabels(d["format"]); ax.set_yticks([0, 1]); ax.set_yticklabels([l for _, l, _ in cols])
ax.set_ylim(-0.6, 1.6); ax.invert_yaxis(); ax.grid(False)
ax.set_title("Formats each vendor lists for its 2025–26 flagship NPUs (filled = listed)")
save(fig, "10_mediatek_vs_qualcomm")
print("done")
