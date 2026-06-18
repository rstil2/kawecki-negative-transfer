#!/usr/bin/env python3
"""Analyze Weight&GrowthRate.csv from Dryad."""
from pathlib import Path
import csv
import statistics
import json

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
TAB = ROOT / "outputs" / "tables"
FIG = ROOT / "outputs" / "figures"

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _f(x):
    x = x.strip()
    if x in ("", "NA", "NaN", "nan"):
        return None
    return float(x)


def load_weight():
    path = RAW / "Weight&GrowthRate.csv"
    first = path.read_text().splitlines()[0]
    delim = ";" if ";" in first else ","
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f, delimiter=delim):
            w, d, g = _f(r["MeanDryWeight_mg"]), _f(r["MeanTimeToPupation"]), _f(r["GrowthRate"])
            if w is None or g is None:
                continue
            rows.append({
                "regime": r["Regime"].strip().lower(),
                "population": r["Population"].strip(),
                "microbiota": r["Microbiota"].strip(),
                "sex": r["Sex"].strip(),
                "weight": w,
                "dev_time": d,
                "growth_rate": g,
            })
    return rows


def main():
    rows = load_weight()
    pops = {}
    for r in rows:
        key = (r["regime"], r["population"])
        pops.setdefault(key, []).append(r)

    summary = []
    for (regime, pop), reps in sorted(pops.items()):
        summary.append({
            "regime": regime,
            "population": pop,
            "mean_weight_mg": statistics.mean(x["weight"] for x in reps),
            "mean_growth_rate": statistics.mean(x["growth_rate"] for x in reps),
            "n": len(reps),
        })

    TAB.mkdir(parents=True, exist_ok=True)
    with open(TAB / "weight_growth_population_means.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=summary[0].keys())
        w.writeheader()
        w.writerows(summary)

    ctrl_w = [s["mean_weight_mg"] for s in summary if s["regime"] == "control"]
    sel_w = [s["mean_weight_mg"] for s in summary if s["regime"] == "selected"]
    ctrl_g = [s["mean_growth_rate"] for s in summary if s["regime"] == "control"]
    sel_g = [s["mean_growth_rate"] for s in summary if s["regime"] == "selected"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].boxplot([ctrl_w, sel_w], tick_labels=["Control", "Selected"])
    axes[0].set_ylabel("Adult dry weight (mg)")
    axes[0].set_title("Body size on poor diet")
    axes[1].boxplot([ctrl_g, sel_g], tick_labels=["Control", "Selected"])
    axes[1].set_ylabel("Growth rate")
    axes[1].set_title("Larval growth rate")
    fig.suptitle("Weight & growth (Dryad) — Selected lines grow faster on poor diet")
    fig.tight_layout()
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / "task_a_weight_growth.png", dpi=150)
    plt.close(fig)

    print(f"Loaded {len(rows)} weight records")
    print(f"Weight mg: control {statistics.mean(ctrl_w):.3f} vs selected {statistics.mean(sel_w):.3f}")
    print(f"Growth rate: control {statistics.mean(ctrl_g):.4f} vs selected {statistics.mean(sel_g):.4f}")
    print(f"Wrote {FIG / 'task_a_weight_growth.png'}")


if __name__ == "__main__":
    main()
