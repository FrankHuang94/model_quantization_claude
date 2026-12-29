"""Render master_database.csv into the entity tables of Section 16.

Usage: python 16_render_table.py [path/to/16-master-database.md]
Replaces everything between the BEGIN and END markers, so never edit that part by hand.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["chipmaker", "ip-vendor", "framework", "method", "format", "standard",
         "benchmark", "research-lab", "startup", "model-system"]
EMOJI = {"production-shipped": "🟢", "sdk-limited": "🟡", "research-only": "🔴"}
BEGIN, END = "<!-- BEGIN GENERATED TABLE -->", "<!-- END GENERATED TABLE -->"


def render(rows):
    out = []
    for cat in ORDER:
        sel = sorted((r for r in rows if r["category"] == cat), key=lambda r: r["entity"].lower())
        if not sel:
            continue
        out += [f"### {cat} ({len(sel)})", "",
                "| Entity | Focus | Precision | Maturity | Differentiator | Notable output | Conf. | § |",
                "|---|---|---|---|---|---|---|---|"]
        for r in sel:
            refs = " ".join(s for s in r["section_ref"].split(";") if s != "16")
            out.append(f"| **{r['entity']}** | {r['technique_focus']} | {r['precision_support'].replace(';', ', ')} | "
                       f"{EMOJI[r['maturity']]} | {r['key_differentiator']} | {r['notable_output']} | "
                       f"{r['source_confidence'].replace(';', ', ')} | {refs} |")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "sections", "16-master-database.md")
    with open(os.path.join(HERE, "..", "data", "master_database.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert {r["category"] for r in rows} <= set(ORDER), "unknown category in CSV"
    with open(target, encoding="utf-8") as f:
        text = f.read()
    head, tail = text.split(BEGIN)[0], text.split(END)[1]
    with open(target, "w", encoding="utf-8") as f:
        f.write(f"{head}{BEGIN}\n\n{render(rows)}\n{END}{tail}")
    print(f"rendered {len(rows)} entities")
