"""Section 07 charts: energy-efficiency gains by precision; multi-axis tradeoff."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

df = pd.read_csv(os.path.join(DATA, "07_tradeoffs.csv"))

# ---------------------------------------------------------------------------
# Chart 1: relative energy per inference + accuracy overlay
# ---------------------------------------------------------------------------
fig, (ax, ax2) = plt.subplots(2, 1, figsize=(9.5, 7), sharex=True)
x = np.arange(len(df))
eff = (1 - df["rel_energy_per_inference"]) * 100  # % energy saved
ax.bar(x, df["rel_energy_per_inference"], color=PALETTE["blue"], width=0.5)
ax.set_ylabel("Relative energy (FP16 = 1)"); ax.set_ylim(0, 1.15)
for i, (e, s) in enumerate(zip(df["rel_energy_per_inference"], eff)):
    if s > 0:
        ax.annotate(f"−{s:.0f}%", (i, e), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=9)
ax2.plot(x, df["accuracy_retention"], "-o", color=PALETTE["red"], lw=2.2)
for i, v in enumerate(df["accuracy_retention"]):
    ax2.annotate(f"{v:g}%", (i, v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9)
ax2.set_ylabel("Accuracy retention (% of FP16)"); ax2.set_ylim(30, 112)
ax2.set_xticks(x); ax2.set_xticklabels(df["precision"])
fig.suptitle("Energy and accuracy by precision, post-training — ILLUSTRATIVE, not measured", fontsize=13, fontweight="bold")
fig.tight_layout()
save(fig, "07_energy_efficiency")

# ---------------------------------------------------------------------------
# Chart 2: normalized multi-axis (energy, memory, latency, accuracy-loss) bars
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))
w = 0.2
metrics = [
    ("rel_energy_per_inference", "Energy/infer", PALETTE["blue"]),
    ("rel_memory", "Memory", PALETTE["teal"]),
    ("rel_latency_membound", "Latency (mem-bound)", PALETTE["amber"]),
]
for k, (col, lbl, c) in enumerate(metrics):
    ax.bar(x + (k-1)*w, df[col], w, color=c, label=lbl)
ax.set_xticks(x); ax.set_xticklabels(df["precision"])
ax.set_ylabel("Relative to FP16 (lower = better resource use)")
ax.set_title("Resource cost by precision (FP16 = 1.0) — ILLUSTRATIVE, not measured")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=3)
# accuracy annotation
for i, a in enumerate(df["accuracy_retention"]):
    ax.annotate(f"acc {a:.0f}%", (i, 1.02), ha="center", fontsize=7.6, color=PALETTE["red"])
ax.set_ylim(0, 1.15)
save(fig, "07_resource_tradeoff")
print("done")
