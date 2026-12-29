"""Section 08 charts: Neural Engine TOPS as published by Apple; capability timeline."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
import matplotlib.pyplot as plt
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

# ---------------------------------------------------------------------------
# Chart 1: published TOPS only; chips without a published figure are marked, not estimated
# ---------------------------------------------------------------------------
df = pd.read_csv(os.path.join(DATA, "08_apple_ane.csv"))
fig, ax = plt.subplots(figsize=(10.5, 6))
for line, c, dy, lbl in [("iPhone", PALETTE["blue"], 8, "iPhone (A-series)"), ("Mac", PALETTE["amber"], -15, "Mac (M-series)")]:
    d = df[(df["line"] == line) & df["tops_vendor"].notna()]
    ax.plot(d["year"], d["tops_vendor"], "-o", color=c, lw=2.2, markersize=7, label=lbl)
    for _, r in d.iterrows():
        off = {"M4": 8, "A18": -16}.get(r["chip"], dy)
        ax.annotate(f"{r['chip']}  {r['tops_vendor']:g}", (r["year"], r["tops_vendor"]), xytext=(0, off),
                    textcoords="offset points", fontsize=8, ha="center", color=PALETTE["ink"])
ax.axvspan(2024.5, 2026.5, color=PALETTE["grid"], alpha=0.5, lw=0)
ax.text(2025.5, 12, "A19 Pro, M5, A20 Pro, M6:\nApple publishes no TOPS,\nonly ratios (2026: up to 2×)", ha="center", fontsize=8.2, color=PALETTE["muted"])
ax.set_xlim(2016.5, 2026.5); ax.set_ylim(-3, 45); ax.set_xticks(range(2017, 2027))
ax.set_xlabel("Year"); ax.set_ylabel("Neural Engine peak throughput (TOPS, Apple figures)")
ax.set_title("Apple Neural Engine: throughput Apple has published")
ax.legend(loc="upper left")
save(fig, "08_apple_ane_timeline")

# ---------------------------------------------------------------------------
# Chart 2: when each low-precision capability arrived
# ---------------------------------------------------------------------------
caps = pd.read_csv(os.path.join(DATA, "08_apple_capabilities.csv"))
fig, ax = plt.subplots(figsize=(10.5, 6))
for i, (name, s) in enumerate(zip(caps["capability"], caps["start"])):
    ax.barh(i, 2027 - s, left=s, height=0.5, color=PALETTE["teal"])
    ax.annotate(f"{s}", (s, i), xytext=(-6, 0), textcoords="offset points", va="center", ha="right", fontsize=8.5)
ax.set_yticks(range(len(caps))); ax.set_yticklabels(caps["capability"], fontsize=9)
ax.invert_yaxis(); ax.set_xlim(2016.2, 2027); ax.set_xticks(range(2017, 2027))
ax.set_xlabel("Year introduced"); ax.grid(axis="y", visible=False)
ax.set_title("Apple: when each on-device low-precision capability arrived")
save(fig, "08_apple_roadmap")
print("done")
