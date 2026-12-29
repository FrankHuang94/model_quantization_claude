"""Section 14 charts: weight precision projection; adoption windows. Post-2026 values are judgement."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

df = pd.read_csv(os.path.join(DATA, "14_bitwidth_projection.csv"))
fig, ax = plt.subplots(figsize=(10.5, 6))
d = df[["year", "first_party"]].dropna()
ax.plot(d["year"], d["first_party"], "-o", color=PALETTE["amber"], lw=2.4, label="Shipped by the model's owner (Apple; lowest average)")
d = df[["year", "third_party"]].dropna()
ax.plot(d["year"], d["third_party"], "-o", color=PALETTE["blue"], lw=2.4, label="Third-party quantization, general practice")
p = df[["year", "proj_likely", "proj_optimistic", "proj_conservative"]].dropna()
ax.plot(p["year"], p["proj_likely"], "--", color=PALETTE["blue"], lw=2, label="Third-party, projected (speculative)")
ax.fill_between(p["year"], p["proj_optimistic"], p["proj_conservative"], color=PALETTE["blue"], alpha=0.12, lw=0, label="Optimistic to conservative range")
ax.axvline(2026, color=PALETTE["muted"], ls=":", lw=1)
ax.set_yscale("log", base=2); ax.set_yticks([2, 3, 4, 8, 16]); ax.set_yticklabels(["2", "3", "4", "8", "16"]); ax.minorticks_off()
ax.set_ylim(17.5, 1.7); ax.set_xticks(range(2020, 2031))
ax.set_xlabel("Year"); ax.set_ylabel("Bits per LLM weight (log scale)")
ax.set_title("LLM weight precision: what owners ship vs. what third parties can do")
ax.legend(loc="lower right")
save(fig, "14_bitwidth_projection")

t = pd.read_csv(os.path.join(DATA, "14_adoption_windows.csv"))
fig, ax = plt.subplots(figsize=(11, 5.8))
for i, r in t.iterrows():
    ax.barh(i, r["end"] - r["start"], left=r["start"], height=0.5, color=PALETTE["blue"], alpha=0.85)
    ax.text((r["start"] + r["end"]) / 2, i, f"{r['start']}–{r['end']}", va="center", ha="center", fontsize=8.5, color="white")
ax.set_yticks(range(len(t))); ax.set_yticklabels(t["technology"], fontsize=9); ax.invert_yaxis()
ax.set_xlim(2025.8, 2030.2); ax.set_xticks(range(2026, 2031)); ax.grid(axis="y", visible=False)
ax.set_xlabel("Expected window for broad production use (speculative)")
ax.set_title("When emerging quantization technologies might reach broad use")
save(fig, "14_adoption_timeline")
print("done")
