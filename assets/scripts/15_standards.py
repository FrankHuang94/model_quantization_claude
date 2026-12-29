"""Section 15 charts: benchmark coverage matrix; Gemma 4 E2B speed across devices."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from chartstyle import apply_style, PALETTE, save
DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
apply_style()

# ---------------------------------------------------------------------------
# Chart 1: benchmark suite x coverage-dimension matrix
# ---------------------------------------------------------------------------
cov = pd.read_csv(os.path.join(DATA, "15_benchmark_coverage.csv"), index_col="suite")
suites, dims, M = list(cov.index), list(cov.columns), cov.values
cmap = ListedColormap([PALETTE["grid"], PALETTE["amber"], PALETTE["teal"]])
norm = BoundaryNorm([-0.5,0.5,1.5,2.5], cmap.N)
fig, ax = plt.subplots(figsize=(9.8, 6.2))
ax.imshow(M, cmap=cmap, norm=norm, aspect="auto")
ax.grid(False)
ax.set_xticks(np.arange(M.shape[1]+1)-0.5, minor=True); ax.set_yticks(np.arange(M.shape[0]+1)-0.5, minor=True)
ax.grid(which="minor", color="white", lw=2); ax.tick_params(which="minor", length=0)
ax.set_xticks(range(len(dims))); ax.set_xticklabels(dims, fontsize=9)
ax.set_yticks(range(len(suites))); ax.set_yticklabels(suites, fontsize=8.5)
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        t = {0:"—",1:"◐",2:"●"}[M[i,j]]
        ax.text(j, i, t, ha="center", va="center", fontsize=11,
                color="white" if M[i,j]==2 else PALETTE["ink"])
ax.set_title("Benchmark suite coverage across dimensions (● strong · ◐ partial · — none)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=PALETTE["teal"],label="strong"),
                   Patch(color=PALETTE["amber"],label="partial"),
                   Patch(color=PALETTE["grid"],label="none")],
          loc="upper left", bbox_to_anchor=(1.01,1.0))
save(fig, "15_benchmark_coverage")

# ---------------------------------------------------------------------------
# Chart 2: Gemma 4 E2B on LiteRT-LM, published by Google (1024 prefill / 256 decode)
# ---------------------------------------------------------------------------
d = pd.read_csv(os.path.join(DATA, "15_gemma4_e2b_litertlm.csv")).sort_values("decode_tok_s")
be_c = {"CPU": PALETTE["blue"], "GPU": PALETTE["teal"], "NPU": PALETTE["amber"]}
fig, axes = plt.subplots(1, 2, figsize=(13, 6.4), sharey=True)
names = [f"{a} · {b}" + ("*" if isinstance(n, str) else "") for a, b, n in zip(d["device"], d["backend"], d["note"])]
for ax, col, title in [(axes[0], "decode_tok_s", "Decode (tokens/s)"), (axes[1], "prefill_tok_s", "Prefill (tokens/s)")]:
    ax.barh(range(len(d)), d[col], height=0.62, color=[be_c[b] for b in d["backend"]])
    for i, v in enumerate(d[col]):
        ax.annotate(f"{v:,g}", (v, i), xytext=(4, 0), textcoords="offset points", va="center", fontsize=8.5)
    ax.set_title(title, fontsize=11.5); ax.set_xlim(0, d[col].max()*1.14); ax.grid(axis="y", visible=False)
axes[0].set_yticks(range(len(d))); axes[0].set_yticklabels(names, fontsize=9)
axes[1].legend(handles=[Patch(color=be_c[k], label=k if k != "NPU" else "NPU / Neural Engine") for k in be_c], loc="lower right")
fig.suptitle("Gemma 4 E2B (2/4/8-bit weights) in LiteRT-LM: speeds published by Google", fontsize=13, fontweight="bold")
fig.text(0.5, 0.005, "* 4,096-token context; other rows 1,024 prompt + 256 generated tokens", ha="center", fontsize=8.5, color=PALETTE["muted"])
fig.tight_layout(rect=(0, 0.03, 1, 1))
save(fig, "15_representative_results")
print("done")
