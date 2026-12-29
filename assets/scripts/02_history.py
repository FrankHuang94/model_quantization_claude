"""Section 02 charts: milestone timeline + era-progression of achievable bit-width."""
import os, sys, textwrap
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from chartstyle import apply_style, PALETTE, save, tr, LANG
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

ERA_COLORS = {
    "binary/ternary": PALETTE["red"],
    "int8-standardization": PALETTE["blue"],
    "llm-era": PALETTE["teal"],
    "sub-4bit": PALETTE["purple"],
}
ERA_LABELS = {
    "binary/ternary": "Binary/ternary and early compression (2015–16)",
    "int8-standardization": "INT8 standardization (2017–21)",
    "llm-era": "LLM-quantization era (2022–23)",
    "sub-4bit": "Sub-4-bit / FP-low era (2024–26)",
}

# ---------------------------------------------------------------------------
# Chart 1: milestone timeline, one column per year
# ---------------------------------------------------------------------------
df = pd.read_csv(os.path.join(DATA, "02_milestones.csv")).sort_values(["year", "lane"])
fig, ax = plt.subplots(figsize=(16, 6.6))
years = list(range(2015, 2027))
wrap = 9 if LANG == "zh" else 13
for y in years:
    ax.axvline(y - 0.5, color=PALETTE["grid"], lw=0.8, zorder=0)
    ax.text(y, 0.15, str(y), ha="center", va="bottom", fontsize=12, fontweight="bold")
    for k, (_, r) in enumerate(df[df["year"] == y].iterrows()):
        c = ERA_COLORS[r["era"]]
        ax.add_patch(plt.Rectangle((y - 0.46, 0.62 + k), 0.92, 0.88, facecolor=c, alpha=0.13, lw=0))
        ax.add_patch(plt.Rectangle((y - 0.46, 0.62 + k), 0.05, 0.88, facecolor=c, lw=0))
        txt = tr(r["milestone"])
        lines = [txt[i:i+wrap] for i in range(0, len(txt), wrap)] if LANG == "zh" and len(txt) > wrap and " " not in txt \
            else textwrap.wrap(txt, wrap, break_long_words=False)
        ax.text(y - 0.36, 1.06 + k, "\n".join(lines), ha="left", va="center", fontsize=8.2)
ax.set_xlim(2014.5, 2026.5); ax.set_ylim(0, 5.3); ax.axis("off")
ax.set_title("Landmark quantization milestones, 2015–2026")
ax.legend(handles=[Patch(color=ERA_COLORS[k], alpha=0.75, label=ERA_LABELS[k]) for k in ERA_LABELS],
          loc="upper left", ncol=2)
save(fig, "02_milestone_timeline")

# ---------------------------------------------------------------------------
# Chart 2: weight precision over time (stepped), from 02_bitwidth_over_time.csv
# ---------------------------------------------------------------------------
bw = pd.read_csv(os.path.join(DATA, "02_bitwidth_over_time.csv"))
fig, ax = plt.subplots(figsize=(11, 5.8))
for col, lbl, c, ls in [
    ("vision_cnn_floor", "Vision CNN, general practice", PALETTE["blue"], "-"),
    ("llm_third_party_floor", "LLM quantized by third parties, general practice", PALETTE["teal"], "-"),
    ("llm_first_party_lowest", "Lowest average weight precision shipped by a model owner (Apple)", PALETTE["amber"], "-"),
    ("research_demonstrated", "Lowest demonstrated in research (binary weights)", PALETTE["red"], "--"),
]:
    d = bw[["year", col]].dropna()
    ax.step(d["year"], d[col], where="post", color=c, lw=2.4, ls=ls, label=lbl)
ax.set_yscale("log", base=2)
ax.set_yticks([1, 2, 3.7, 8, 16]); ax.set_yticklabels(["1", "2", "3.7", "8", "16"])
ax.minorticks_off()
ax.invert_yaxis()
ax.set_xlim(2015, 2026.4); ax.set_xticks(range(2015, 2027))
ax.set_xlabel("Year"); ax.set_ylabel("Bits per weight (log scale, lower = more aggressive)")
ax.set_title("Weight precision in practice and in research, 2015–2026")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=1)
save(fig, "02_bitwidth_over_time")
print("done")
