"""Shared matplotlib styling for the model-quantization reference database.

Import this at the top of every chart script:

    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
    from chartstyle import apply_style, PALETTE, save

All charts use a consistent, print-legible, brand-neutral palette and are
saved at 150 DPI PNG into assets/charts/.

Set CHART_LANG=zh to write Simplified Chinese versions to zh-CN/assets/charts/.
Labels are looked up in labels_zh.json; any English label without a translation
is reported on stderr so that gaps are visible.
"""
import json
import os
import re
import sys
import matplotlib
matplotlib.use("Agg")  # headless
import matplotlib.pyplot as plt
from matplotlib import font_manager  # noqa: F401

# ---------------------------------------------------------------------------
# Palette — brand-neutral, colour-blind-aware ordering, works on white ground.
# ---------------------------------------------------------------------------
PALETTE = {
    "ink":       "#1b2733",   # near-black text / axes
    "muted":     "#5b6b7a",   # secondary text, gridlines
    "grid":      "#dfe4ea",
    "blue":      "#2f6db3",
    "teal":      "#2a9d8f",
    "amber":     "#e9a13b",
    "red":       "#d1495b",
    "purple":    "#8360a8",
    "green":     "#5c8a3a",
    "slate":     "#6c7a89",
    "cyan":      "#4ba3c3",
    "brown":     "#a07a55",
}

# ordered cycle for categorical series
SERIES = [
    PALETTE["blue"], PALETTE["amber"], PALETTE["teal"], PALETTE["red"],
    PALETTE["purple"], PALETTE["green"], PALETTE["cyan"], PALETTE["brown"],
    PALETTE["slate"],
]

# maturity colour semantics reused across the DB
MATURITY_COLORS = {
    "production": PALETTE["green"],
    "sdk":        PALETTE["amber"],
    "research":   PALETTE["red"],
}

HERE = os.path.dirname(os.path.abspath(__file__))
LANG = os.environ.get("CHART_LANG", "en")
if LANG == "zh":
    CHART_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "zh-CN", "assets", "charts"))
    with open(os.path.join(HERE, "labels_zh.json"), encoding="utf-8") as _f:
        _zh = json.load(_f)
    LABELS, PATTERNS = _zh["labels"], _zh["patterns"]
else:
    CHART_DIR = os.path.abspath(os.path.join(HERE, "..", "charts"))
    LABELS, PATTERNS = {}, []

# Labels made only of product, format and method names stay in English.
NAMES = re.compile(
    r"^(?:(?:[$≥]*[\d.,]+M?|[AM]\d+|A\d+ Pro|INT|FP|BF|NF|W\dA\d+|Year|QAT|PTQ|CPU|GPU|NPU\*?|iPhone|MacBook|Mac|Galaxy|"
    r"Jetson|Raspberry|Intel|AMD|NVIDIA|Google|Meta|Arm|Microsoft|Snapdragon|Dimensity|Dragonwing|RTX|Llama|"
    r"MLPerf|Geekbench|Procyon|lm-eval|tinyML|BinaryConnect|XNOR|DoReFa|TensorRT|TFLite|AdaRound|GPTQ|AWQ|"
    r"SmoothQuant|LLM|QLoRA|OmniQuant|QuIP|KIVI|BitNet|NVFP4|MXFP4|NPU / Neural|Apple ML|Qualcomm AI|gpt-oss|APU)(?!.*\b(?:the|of|by|for|with|and|vs|in)\b).*)$")
COMPANIES = {"Embedl", "Pruna AI", "Deeplite", "Femtosense", "PrismML", "Latent AI", "Rain AI", "Nota AI", "Neural Magic",
             "Deci AI", "Quadric", "Untether AI", "OctoAI", "EnCharge AI", "Mythic", "Kneron", "Multiverse Computing",
             "Hailo", "Modular", "Axelera AI", "d-Matrix", "SiMa.ai"}


def tr(s):
    """Translate one label. Numbers and strings already in Chinese pass through."""
    key = s.strip()
    if LANG != "zh" or not key or re.search(r"[\u4e00-\u9fff]", key):
        return s
    if key in LABELS:
        return LABELS[key]
    for pat, rep in PATTERNS:
        if re.match(pat, key):
            return re.sub(pat, rep, key)
    for sep in ("\n", " · "):          # composite labels are translated part by part
        if sep in key:
            return sep.join(tr(p) for p in key.split(sep))
    if key in COMPANIES or key.startswith("$\\mathdefault") or NAMES.match(key):
        return s
    if re.search(r"[A-Za-z]{2}", key):
        print("UNTRANSLATED\t" + json.dumps(key, ensure_ascii=False), file=sys.stderr)
    return s


def wrap(s, width):
    """Wrap a label to `width` Latin characters; one Chinese character counts as about 1.8."""
    lines, cur, used = [], "", 0.0
    for tok in re.findall(r"（?(?:[\u3000-\u9fff\uff00-\uffef]|[^\s\u3000-\u9fff\uff00-\uffef]+)）?|\s+", s):
        w = sum(1.8 if ord(c) > 0x2fff else 1.0 for c in tok)
        if cur.strip() and used + w > width and tok not in "，。；：、）":
            lines.append(cur.strip()); cur, used = "", 0.0
        if cur or tok.strip():
            cur += tok; used += w
    return "\n".join(lines + [cur.strip()])


def _localize(fig):
    from matplotlib.text import Text
    from matplotlib.ticker import FixedFormatter, FixedLocator
    fig.canvas.draw()
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            labels = [t.get_text() for t in axis.get_ticklabels()]
            if any(re.search(r"[A-Za-z]{2}", s) for s in labels):
                axis.set_major_locator(FixedLocator(axis.get_ticklocs()))
                axis.set_major_formatter(FixedFormatter([tr(s) for s in labels]))
    ticks = {id(t) for ax in fig.axes for a in (ax.xaxis, ax.yaxis) for t in a.get_ticklabels()}
    for t in fig.findobj(Text):
        if id(t) not in ticks and t.get_gid() != "localized":
            t.set_text(tr(t.get_text()))


def apply_style():
    """Apply the global rcParams. Call once per script before plotting."""
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": PALETTE["muted"],
        "axes.labelcolor": PALETTE["ink"],
        "axes.titlecolor": PALETTE["ink"],
        "axes.titleweight": "bold",
        "axes.titlesize": 13,
        "axes.labelsize": 11,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": PALETTE["grid"],
        "grid.linewidth": 0.8,
        "xtick.color": PALETTE["ink"],
        "ytick.color": PALETTE["ink"],
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "text.color": PALETTE["ink"],
        "font.size": 10.5,
        "font.family": ["Noto Sans CJK SC", "DejaVu Sans"] if LANG == "zh" else "DejaVu Sans",
        "legend.frameon": False,
        "legend.fontsize": 9.5,
        "text.parse_math": False,   # labels contain literal dollar signs
        "figure.dpi": 110,
        "savefig.dpi": 150,
        "savefig.bbox": "tight",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def save(fig, name):
    """Save a figure into assets/charts/ as <name>.png and return the path."""
    os.makedirs(CHART_DIR, exist_ok=True)
    if LANG == "zh":
        _localize(fig)
    path = os.path.join(CHART_DIR, name + ".png")
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    print("wrote", os.path.relpath(path))
    return path
