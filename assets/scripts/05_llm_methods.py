"""Section 05 charts, both from published tables in the QuIP# paper (arXiv 2402.04396)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

# ---------------------------------------------------------------------------
# Chart 1: WikiText-2 perplexity increase over FP16, Llama-2-13B (Table 2)
# ---------------------------------------------------------------------------
df = pd.read_csv(os.path.join(DATA, "05_perplexity_llama2.csv"))
base = df.loc[df["method"] == "FP16", "ppl_13b"].iloc[0]
methods = [("AWQ", PALETTE["blue"]), ("OmniQuant", PALETTE["amber"]), ("QuIP#", PALETTE["teal"])]
fig, axes = plt.subplots(1, 3, figsize=(12, 5.4), sharey=False)
for ax, bits, cap in zip(axes, [4, 3, 2], [20, 145, 320]):
    for i, (m, c) in enumerate(methods):
        v = df[(df["method"] == m) & (df["bits"] == bits)]["ppl_13b"]
        if v.empty:
            ax.text(i, cap*0.02, "not reported", ha="center", fontsize=8.5, color=PALETTE["muted"])
            continue
        inc = (v.iloc[0] / base - 1) * 100
        ax.bar(i, inc, width=0.6, color=c)
        ax.annotate(f"+{inc:.1f}%", (i, inc), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=10)
        ax.annotate(f"{v.iloc[0]:g}", (i, inc), xytext=(0, 17), textcoords="offset points", ha="center",
                    fontsize=8, color=PALETTE["muted"])
    ax.set_xticks(range(3)); ax.set_xticklabels([m for m, _ in methods]); ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(0, cap); ax.set_title(f"{bits} bits", fontsize=12); ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Perplexity increase over FP16 (%)")
fig.suptitle("Post-training quantization of Llama-2-13B: perplexity cost at 4, 3 and 2 bits\n(WikiText-2; FP16 = 4.88; grey = perplexity; note the different scales)", fontsize=12.5, fontweight="bold")
fig.tight_layout()
save(fig, "05_accuracy_vs_compression")

# ---------------------------------------------------------------------------
# Chart 2: ARC-Challenge score kept by QuIP#, by model size (Table 3)
# ---------------------------------------------------------------------------
d = pd.read_csv(os.path.join(DATA, "05_arc_llama2_quip.csv"))
fig, ax = plt.subplots(figsize=(9, 5.2))
x = np.arange(3); w = 0.26
for k, (bits, c) in enumerate([(4, PALETTE["teal"]), (3, PALETTE["blue"]), (2, PALETTE["amber"])]):
    kept = d[f"b{bits}"] / d["fp16"] * 100
    ax.bar(x + (k-1)*w, kept, w*0.92, color=c, label=f"{bits} bits")
    for xi, v in zip(x, kept):
        ax.annotate(f"{v:.0f}", (xi + (k-1)*w, v), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=9,
                    bbox=dict(facecolor="white", edgecolor="none", pad=0.8))
ax.axhline(100, color=PALETTE["muted"], lw=0.9, ls="--")
ax.set_xticks(x); ax.set_xticklabels(d["model"]); ax.set_ylim(0, 116)
ax.set_ylabel("ARC-Challenge accuracy, % of FP16 score")
ax.set_title("QuIP# keeps more task accuracy at 2 bits on the largest model")
ax.legend(loc="upper center", ncol=3); ax.grid(axis="x", visible=False)
save(fig, "05_arc_retention_by_size")
print("done")
