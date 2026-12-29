"""Section 01 charts: technique maturity quadrant + players silicon-vs-tooling."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from chartstyle import apply_style, PALETTE, MATURITY_COLORS, save, CHART_DIR
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

# ---------------------------------------------------------------------------
# Chart 1: technique maturity quadrant (accuracy retention vs production adoption)
# ---------------------------------------------------------------------------
tech = pd.read_csv(os.path.join(DATA, "01_technique_maturity.csv"))
LABEL_POS = {  # hand-placed so that neighbouring labels do not collide
    "FP16/BF16 baseline": (-9, -3, "right"), "INT8 QAT": (9, 0, "left"),
    "FP8 (E4M3/E5M2)": (-9, 1, "right"), "KV-cache INT8/FP8": (0, 9, "center"), "2-bit weights via QAT": (9, -4, "left"),
    "QLoRA (NF4 fine-tune)": (0, -18, "center"), "SmoothQuant W8A8": (-9, -4, "right"),
    "INT8 PTQ (per-channel)": (9, 4, "left"), "Weight-only INT4 (GPTQ/AWQ)": (9, 0, "left"),
    "INT4 W4A16 (LLM)": (-9, -5, "right"), "NVFP4 / MXFP4": (-9, -5, "right"),
    "Ternary LLMs (Bonsai/BitNet)": (9, 0, "left"), "Non-uniform / log quant": (-9, 3, "right"),
    "QuIP# 2-bit": (9, 1, "left"), "INT4 weight+activation (W4A4)": (9, -8, "left"),
}
fig, ax = plt.subplots(figsize=(11.5, 7.2))
cmap = {"production": MATURITY_COLORS["production"],
        "sdk": MATURITY_COLORS["sdk"],
        "research": MATURITY_COLORS["research"]}
for _, r in tech.iterrows():
    ax.scatter(r["adoption"], r["accuracy_retention"], s=180,
               color=cmap[r["maturity"]], edgecolor="white", linewidth=1.2,
               zorder=3)
    dx, dy, ha = LABEL_POS.get(r["technique"], (9, -3, "left"))
    ax.annotate(r["technique"], (r["adoption"], r["accuracy_retention"]),
                xytext=(dx, dy), textcoords="offset points", fontsize=8.8,
                color=PALETTE["ink"], ha=ha)
ax.axvline(5, color=PALETTE["muted"], lw=0.8, ls="--", zorder=1)
ax.axhline(5, color=PALETTE["muted"], lw=0.8, ls="--", zorder=1)
ax.set_xlim(0, 11.6); ax.set_ylim(2, 10.6)
ax.set_xlabel("Production adoption  (0 = research-only  →  10 = ubiquitous)")
ax.set_ylabel("Accuracy retention vs FP16  (0 = poor  →  10 = near-lossless)")
ax.set_title("Quantization techniques: accuracy retention vs. production adoption (editorial scores)")
legend = [Line2D([0],[0], marker="o", color="w", markerfacecolor=cmap[k],
                 markersize=11, label=v)
          for k, v in {"production":"Production-standard",
                       "sdk":"SDK / emerging",
                       "research":"Research-stage"}.items()]
ax.legend(handles=legend, loc="lower right", title="Maturity")
save(fig, "01_technique_maturity_quadrant")

# ---------------------------------------------------------------------------
# Chart 2: players — silicon precision support vs software tooling maturity
# ---------------------------------------------------------------------------
pl = pd.read_csv(os.path.join(DATA, "01_players_silicon_tooling.csv"))
fig, ax = plt.subplots(figsize=(9.2, 6.4))
for _, r in pl.iterrows():
    ax.scatter(r["silicon_score"], r["tooling_score"], s=210,
               color=PALETTE["blue"], edgecolor="white", linewidth=1.2, zorder=3)
    ax.annotate(r["player"], (r["silicon_score"], r["tooling_score"]),
                xytext=(0, 11) if r["player"] in ("Huawei", "Samsung", "Intel") else (9, -4),
                ha="center" if r["player"] in ("Huawei", "Samsung", "Intel") else "left",
                textcoords="offset points", fontsize=9.2,
                color=PALETTE["ink"])
ax.set_xlim(5, 10.5); ax.set_ylim(4.5, 10)
ax.set_xlabel("Silicon precision support  (breadth of INT/FP formats in shipping NPUs)")
ax.set_ylabel("Software / quantization tooling maturity")
ax.set_title("Edge-AI players: silicon precision vs. tooling (editorial scores)")
ax.text(5.1, 9.8, "Tooling-led", color=PALETTE["muted"], fontsize=9, ha="left")
ax.text(10.4, 4.65, "Silicon-led", color=PALETTE["muted"], fontsize=9, ha="right")
save(fig, "01_players_silicon_vs_tooling")
print("done")
