"""Section 11 charts: multi-player capability radar; AI-PC NPU TOPS bar."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, SERIES, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

df = pd.read_csv(os.path.join(DATA, "11_players_radar.csv"))
dims = ["silicon_breadth", "tooling_maturity", "ondevice_llm", "quant_research",
        "market_reach", "openness"]
dim_labels = ["Silicon\nprecision breadth", "Tooling\nmaturity", "On-device\nLLM support",
              "Quantization\nresearch", "Market\nreach", "Openness /\nportability"]

# ---------------------------------------------------------------------------
# Chart 1: radar of selected players
# ---------------------------------------------------------------------------
angles = np.linspace(0, 2*np.pi, len(dims), endpoint=False).tolist()
angles += angles[:1]
fig, ax = plt.subplots(figsize=(8.6, 8.6), subplot_kw=dict(polar=True))
show = ["NVIDIA", "Intel", "Google", "AMD", "ARM"]
for i, p in enumerate(show):
    row = df[df.player == p][dims].values.flatten().tolist()
    row += row[:1]
    ax.plot(angles, row, color=SERIES[i], lw=2, label=p)
    ax.fill(angles, row, color=SERIES[i], alpha=0.06)
ax.set_xticks(angles[:-1]); ax.set_xticklabels(dim_labels, fontsize=9)
ax.set_ylim(0, 10); ax.set_yticks([2,4,6,8,10])
ax.set_yticklabels(["2","4","6","8","10"], fontsize=8, color=PALETTE["muted"])
ax.set_title("Edge-AI players by capability (editorial 0–10 scores)", pad=24)
ax.legend(loc="upper right", bbox_to_anchor=(1.22, 1.1))
save(fig, "11_players_radar")

# ---------------------------------------------------------------------------
# Chart 2: AI-PC / edge NPU peak TOPS (vendor-claimed) bar
# ---------------------------------------------------------------------------
d = pd.read_csv(os.path.join(DATA, "11_npu_tops.csv"))
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.barh(d["npu"], d["tops"], color=PALETTE["blue"], height=0.6)
for i, (v, n) in enumerate(zip(d["tops"], d["note"].fillna(""))):
    ax.annotate(f"{v}", (v, i), xytext=(5, 0), textcoords="offset points", va="center", fontsize=9,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
    if n:
        ax.annotate(n, (v, i), xytext=(24, 0), textcoords="offset points", va="center", fontsize=8, color=PALETTE["muted"])
ax.axvline(40, color=PALETTE["red"], lw=1, ls="--")
ax.text(40.6, 6.45, "Copilot+ minimum (40)", fontsize=8, color=PALETTE["red"], va="center")
ax.set_xlabel("Vendor-claimed peak TOPS (not comparable across vendors)")
ax.set_title("PC-class NPU peak throughput, vendor claims")
ax.set_xlim(0, 100); ax.invert_yaxis(); ax.grid(axis="y", visible=False)
save(fig, "11_aipc_npu_tops")
print("done")
