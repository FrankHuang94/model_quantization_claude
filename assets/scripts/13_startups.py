"""Section 13 charts: funding by company (with status); funding by category."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

df = pd.read_csv(os.path.join(DATA, "13_startups.csv"))
cat_c = {"edge-chip": PALETTE["teal"], "inference-chip": PALETTE["purple"], "compression-sw": PALETTE["blue"]}
cat_l = {"edge-chip": "Edge AI accelerator", "inference-chip": "In-memory / inference chip",
         "compression-sw": "Software (compression, compilers)"}
GONE = "#b9c1c9"
gone = df["status"].isin(["acquired", "closed"])

d = df.iloc[::-1]
fig, ax = plt.subplots(figsize=(10.5, 8.4))
ax.barh(d["startup"], d["funding_musd"], height=0.62,
        color=[GONE if s in ("acquired", "closed") else cat_c[c] for c, s in zip(d["category"], d["status"])])
for i, (v, s) in enumerate(zip(d["funding_musd"], d["label"])):
    ax.annotate(s, (v, i), xytext=(5, 0), textcoords="offset points", va="center", fontsize=8.4)
ax.set_xlabel("Disclosed funding raised (US$M, approximate)"); ax.set_xlim(0, 680)
ax.set_title("Quantization and edge-inference startups: funding and status, December 2026")
ax.legend(handles=[Patch(color=cat_c[k], label=cat_l[k]) for k in cat_c] + [Patch(color=GONE, label="Acquired or closed")], loc="lower right")
ax.grid(axis="y", visible=False)
save(fig, "13_startup_funding")

order = ["inference-chip", "edge-chip", "compression-sw"]
fig, ax = plt.subplots(figsize=(8.8, 5.4))
for i, c in enumerate(order):
    ind = df[(df["category"] == c) & ~gone]; out = df[(df["category"] == c) & gone]
    ax.bar(i, ind["funding_musd"].sum(), width=0.55, color=cat_c[c])
    ax.bar(i, out["funding_musd"].sum(), width=0.55, bottom=ind["funding_musd"].sum(), color=GONE, edgecolor="white", linewidth=2)
    tot = df[df["category"] == c]["funding_musd"].sum()
    ax.annotate(f"${tot:,.0f}M · {len(ind)} + {len(out)}", (i, tot), xytext=(0, 5), textcoords="offset points", ha="center", fontsize=9.5)
ax.set_xticks(range(3)); ax.set_xticklabels([cat_l[c] for c in order]); ax.grid(axis="x", visible=False)
ax.set_ylabel("Total disclosed funding (US$M)"); ax.set_ylim(0, 1550)
ax.set_title("Startup funding by category (label: total · independent + acquired or closed)")
ax.legend(handles=[Patch(color=GONE, label="Raised by companies since acquired or closed")], loc="upper right")
save(fig, "13_funding_by_category")
print("done")
