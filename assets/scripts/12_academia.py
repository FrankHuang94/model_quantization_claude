"""Section 12 charts: landmark-method output over time; landmark methods by lab."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

# ---------------------------------------------------------------------------
# Chart 1: landmark methods per year + cumulative
# ---------------------------------------------------------------------------
df = pd.read_csv(os.path.join(DATA, "12_paper_output.csv"))
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.bar(df["year"], df["landmark_methods"], color=PALETTE["blue"], width=0.6)
for y, v in zip(df["year"], df["landmark_methods"]):
    ax.annotate(f"{v}", (y, v), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=9)
ax.set_xticks(df["year"]); ax.set_ylim(0, 8); ax.grid(axis="x", visible=False)
ax.set_xlabel("Year"); ax.set_ylabel("Methods this reference treats as landmarks")
ax.set_title(f"Landmark quantization methods by year (editorial selection, n = {df['landmark_methods'].sum()})")
save(fig, "12_paper_output")

# ---------------------------------------------------------------------------
# Chart 2: landmark methods by lab
# ---------------------------------------------------------------------------
d2 = pd.read_csv(os.path.join(DATA, "12_lab_contributions.csv")).sort_values("landmark_methods")
fig, ax = plt.subplots(figsize=(10, 6.6))
ax.barh(d2["lab"], d2["landmark_methods"], color=PALETTE["teal"], edgecolor="white")
for i, (v, f) in enumerate(zip(d2["landmark_methods"], d2["focus"])):
    ax.annotate(f"{v}  · {f}", (v, i), xytext=(4, 0), textcoords="offset points",
                va="center", fontsize=8, color=PALETTE["ink"])
ax.set_xlabel("Landmark methods (editorial count)")
ax.set_title("Leading labs by landmark quantization-method contributions")
ax.set_xlim(0, 8)
save(fig, "12_lab_contributions")
print("done")
