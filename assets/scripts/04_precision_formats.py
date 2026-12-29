"""Section 04 charts: accuracy vs bit-width by model class; format range-vs-precision map."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

# ---------------------------------------------------------------------------
# Chart 1: accuracy retention vs bit-width across model classes
# ---------------------------------------------------------------------------
df = pd.read_csv(os.path.join(DATA, "04_accuracy_by_bitwidth.csv"))
fig, ax = plt.subplots(figsize=(9.5, 6))
for col, lbl, c in [
    ("cnn_vision", "CNN / vision (W+A quant)", PALETTE["blue"]),
    ("llm", "LLM (weight-only, per-group)", PALETTE["teal"]),
    ("diffusion", "Diffusion (image gen)", PALETTE["purple"]),
]:
    ax.plot(df["bits"], df[col], "-o", color=c, lw=2.3, markersize=6, label=lbl)
ax.invert_xaxis()
ax.set_xticks(df["bits"])
ax.set_xlabel("Bit-width")
ax.set_ylabel("Accuracy / quality retention (% of FP16)")
ax.set_title("Accuracy after post-training quantization by model class — ILLUSTRATIVE, not measured")
ax.axvspan(4.5, 8.5, color=PALETTE["green"], alpha=0.06)
ax.axvspan(3.5, 4.5, color=PALETTE["amber"], alpha=0.08)
ax.axvspan(0.5, 3.5, color=PALETTE["red"], alpha=0.06)
ax.text(6.5, 40, "INT8/6\nsafe zone", fontsize=8, color=PALETTE["green"], ha="center")
ax.text(4.0, 40, "4-bit\nfrontier", fontsize=8, color=PALETTE["amber"], ha="center")
ax.text(2.2, 40, "sub-4-bit\ncliff", fontsize=8, color=PALETTE["red"], ha="center")
ax.legend(loc="lower right")
ax.set_ylim(15, 103)
save(fig, "04_accuracy_by_bitwidth")

# ---------------------------------------------------------------------------
# Chart 2: numeric format map — dynamic range vs relative precision
# Range is computed as log10(max / smallest positive), subnormals included.
# ---------------------------------------------------------------------------
fm = pd.read_csv(os.path.join(DATA, "04_format_range.csv"))
fm["decades"] = np.log10(fm["max_value"] / fm["min_positive"])
fam_c = {"int": PALETTE["blue"], "float": PALETTE["red"], "nonuniform": PALETTE["green"]}
fig, ax = plt.subplots(figsize=(9.8, 6.2))
for _, r in fm.iterrows():
    ax.scatter(r["decades"], r["precision_bits"], s=90 + r["total_bits"]*18, color=fam_c[r["family"]],
               edgecolor="white", linewidth=1.2, alpha=0.9, zorder=3)
    ax.annotate(f"{r['format']}  ({r['decades']:.1f})", (r["decades"], r["precision_bits"]),
                xytext=(0, 14) if r["format"] == "INT4" else (9, -14) if r["format"] == "NF4" else (9, 5),
                textcoords="offset points", fontsize=8.4, color=PALETTE["ink"])
ax.set_xscale("log"); ax.set_xlim(0.22, 180)
ax.set_xticks([0.3, 1, 3, 10, 30, 80]); ax.set_xticklabels(["0.3", "1", "3", "10", "30", "80"])
ax.minorticks_off()
ax.set_xlabel("Dynamic range in decades: log10(max / smallest positive), log scale")
ax.set_ylabel("Precision  (mantissa / uniform-equivalent bits)")
ax.set_title("Numeric format map: dynamic range vs. precision (bubble size ∝ total bits)")
from matplotlib.lines import Line2D
leg = [Line2D([0],[0], marker="o", color="w", markerfacecolor=fam_c[k], markersize=11, label=v)
       for k, v in {"int":"Integer (uniform)", "float":"Floating-point", "nonuniform":"Non-uniform (NF4)"}.items()]
ax.legend(handles=leg, loc="upper left")
save(fig, "04_format_range_precision")
print("done")
