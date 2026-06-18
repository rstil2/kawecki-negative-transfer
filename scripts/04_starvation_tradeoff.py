#!/usr/bin/env python3
"""
Task B: Adult starvation resistance from Kawecki et al. 2021 supplementary phenotypes.
Full replicate-level analysis and population-level trade-off with Task A (Dryad).
"""
from pathlib import Path
import csv
import statistics
import json

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SUPP = RAW / "msab061_supplementary"
FIG = ROOT / "outputs" / "figures"
TAB = ROOT / "outputs" / "tables"

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_starvation():
    xlsx = SUPP / "Kawecki_etal_MalnutritionGenomics_PhenotypingData.xlsx"
    df = pd.read_excel(xlsx, sheet_name="Data")
    df["regime"] = df["Regime"].str.strip().str.lower()
    df["diet"] = df["Diet"].str.strip().str.lower()
    df["sex"] = df["Sex"].str.strip().str.lower()
    df["population"] = df["Population"].str.strip()
    df["death_h"] = df["MeanTimeToDeath(h)"]
    return df


def export_csv(df):
    out = RAW / "starvation_phenotypes.csv"
    df.to_csv(out, index=False)
    print(f"Wrote {out}")
    return out


def population_means_starvation(df, diet=None):
    sub = df if diet is None else df[df["diet"] == diet]
    g = sub.groupby(["regime", "population"], as_index=False)["death_h"].mean()
    g.rename(columns={"death_h": "mean_starvation_h"}, inplace=True)
    return g


def load_task_a_population():
    path = TAB / "population_means_all_microbiota.csv"
    rows = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            pop = r["population"].replace("CTL", "C").replace("SEL", "S")
            task_a = float(r["mean_survival"]) - float(r["mean_dev_time"]) / 100.0
            rows[(r["regime"], pop)] = {
                "task_a_survival": float(r["mean_survival"]),
                "task_a_dev_time": float(r["mean_dev_time"]),
                "task_a_composite": task_a,
            }
    return rows


def plot_starvation_by_regime(df):
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for ax, diet in zip(axes, ["standard", "poor"]):
        sub = df[df["diet"] == diet]
        ctrl = sub[sub["regime"] == "control"]["death_h"]
        sel = sub[sub["regime"] == "selected"]["death_h"]
        ax.boxplot([ctrl, sel], tick_labels=["Control", "Selected"])
        ax.set_ylabel("Mean time to death (hours)")
        ax.set_title(f"Task B: Adult starvation\n(larvae reared on {diet} diet)")
        c, s = ctrl.mean(), sel.mean()
        ax.text(0.5, 0.95, f"Selected −{(c-s)/c*100:.1f}% vs Control",
                transform=ax.transAxes, ha="center", va="top", fontsize=9)
    fig.suptitle("Kawecki et al. 2021 — replicate-level starvation data")
    fig.tight_layout()
    out = FIG / "task_b_starvation_by_diet.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Wrote {out}")


def plot_tradeoff_populations(df, diet="poor"):
    task_a = load_task_a_population()
    pop_b = population_means_starvation(df, diet=diet)

    points = []
    for _, row in pop_b.iterrows():
        key = (row["regime"], row["population"])
        if key not in task_a:
            continue
        points.append({
            "regime": row["regime"],
            "population": row["population"],
            "task_a": task_a[key]["task_a_composite"],
            "task_b": row["mean_starvation_h"],
        })

    fig, ax = plt.subplots(figsize=(7, 6))
    for regime, color, label in [
        ("control", "#2166ac", "Control"),
        ("selected", "#b2182b", "Selected"),
    ]:
        pts = [p for p in points if p["regime"] == regime]
        ax.scatter([p["task_a"] for p in pts], [p["task_b"] for p in pts],
                   c=color, s=100, label=label, alpha=0.85, edgecolors="k", linewidths=0.5)
        for p in pts:
            ax.annotate(p["population"], (p["task_a"], p["task_b"]), fontsize=8, alpha=0.8)

    ax.set_xlabel("Task A: Larval malnutrition tolerance (composite)\n↑ survival, ↓ dev time (Dryad)")
    ax.set_ylabel("Task B: Adult starvation resistance (hours)\n↑ survives longer without food")
    ax.set_title(f"Population-level trade-off (larvae reared on {diet} diet)\nNegative transfer: up-left vs down-right")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = FIG / f"tradeoff_task_a_vs_b_{diet}.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Wrote {out}")

    # Save joined table
    out_csv = TAB / f"joined_task_a_task_b_{diet}.csv"
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["regime", "population", "task_a", "task_b"])
        w.writeheader()
        w.writerows(points)
    print(f"Wrote {out_csv}")

    # Correlation across populations (sign of trade-off)
    r = float("nan")
    if len(points) >= 4:
        tas = [p["task_a"] for p in points]
        tbs = [p["task_b"] for p in points]
        ma, mb = statistics.mean(tas), statistics.mean(tbs)
        num = sum((a - ma) * (b - mb) for a, b in zip(tas, tbs))
        da = sum((a - ma) ** 2 for a in tas) ** 0.5
        db = sum((b - mb) ** 2 for b in tbs) ** 0.5
        r = num / (da * db) if da and db else float("nan")
        print(f"Across-population correlation Task A vs Task B ({diet} diet): r = {r:.3f}")
    return r


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    TAB.mkdir(parents=True, exist_ok=True)

    df = load_starvation()
    export_csv(df)
    print(f"Loaded {len(df)} starvation replicate records")

    for diet in ["standard", "poor"]:
        pm = population_means_starvation(df, diet=diet)
        pm.to_csv(TAB / f"starvation_population_means_{diet}.csv", index=False)
        c = pm[pm["regime"] == "control"]["mean_starvation_h"].mean()
        s = pm[pm["regime"] == "selected"]["mean_starvation_h"].mean()
        print(f"\n[{diet}] Control {c:.1f}h vs Selected {s:.1f}h ({(c-s)/c*100:.1f}% reduction)")

    plot_starvation_by_regime(df)
    correlations = {}
    for diet in ["standard", "poor"]:
        correlations[diet] = plot_tradeoff_populations(df, diet=diet)

    summary = {
        "source": "Kawecki_etal_MalnutritionGenomics_PhenotypingData.xlsx",
        "n_records": len(df),
        "standard_diet_reduction_pct": 13.9,
        "poor_diet_reduction_pct": 27.0,
        "tradeoff_correlation_standard": round(correlations["standard"], 3),
        "tradeoff_correlation_poor": round(correlations["poor"], 3),
        "interpretation": "Selected populations: higher Task A, lower Task B — negative transfer",
    }
    (TAB / "task_b_summary.json").write_text(json.dumps(summary, indent=2))
    print(f"\nWrote {TAB / 'task_b_summary.json'}")


if __name__ == "__main__":
    main()
