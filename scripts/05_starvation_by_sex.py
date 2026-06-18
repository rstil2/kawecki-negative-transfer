#!/usr/bin/env python3
"""Sex-stratified Task B analysis and cross-task trade-off by sex."""
from pathlib import Path
import csv
import json
import statistics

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


def load_task_a():
    rows = {}
    with open(TAB / "population_means_all_microbiota.csv", newline="") as f:
        for r in csv.DictReader(f):
            pop = r["population"].replace("CTL", "C").replace("SEL", "S")
            rows[(r["regime"], pop)] = (
                float(r["mean_survival"]) - float(r["mean_dev_time"]) / 100.0
            )
    return rows


def pearson(xs, ys):
    n = len(xs)
    if n < 3:
        return float("nan")
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = sum((x - mx) ** 2 for x in xs) ** 0.5
    dy = sum((y - my) ** 2 for y in ys) ** 0.5
    return num / (dx * dy) if dx and dy else float("nan")


def regime_means_by_sex(df):
    rows = []
    for (diet, sex), sub in df.groupby(["diet", "sex"]):
        c = sub[sub["regime"] == "control"]["death_h"].mean()
        s = sub[sub["regime"] == "selected"]["death_h"].mean()
        rows.append({
            "diet": diet,
            "sex": sex,
            "control_h": round(c, 1),
            "selected_h": round(s, 1),
            "reduction_pct": round((c - s) / c * 100, 1),
        })
    return rows


def tradeoff_by_sex(df, diet, sex, task_a):
    sub = df[(df["diet"] == diet) & (df["sex"] == sex)]
    pop = sub.groupby(["regime", "population"], as_index=False)["death_h"].mean()
    points = []
    for _, row in pop.iterrows():
        key = (row["regime"], row["population"])
        if key not in task_a:
            continue
        points.append({
            "regime": row["regime"],
            "population": row["population"],
            "task_a": task_a[key],
            "task_b": row["death_h"],
        })
    r = pearson([p["task_a"] for p in points], [p["task_b"] for p in points])
    return points, r


def plot_by_sex_boxplots(df):
    fig, axes = plt.subplots(2, 2, figsize=(10, 8), sharey="row")
    for col, diet in enumerate(["standard", "poor"]):
        for row, sex in enumerate(["male", "female"]):
            ax = axes[row, col]
            sub = df[(df["diet"] == diet) & (df["sex"] == sex)]
            ctrl = sub[sub["regime"] == "control"]["death_h"]
            sel = sub[sub["regime"] == "selected"]["death_h"]
            ax.boxplot([ctrl, sel], tick_labels=["Control", "Selected"])
            c, s = ctrl.mean(), sel.mean()
            ax.set_title(f"{sex.capitalize()}, {diet} larval diet")
            ax.set_ylabel("Time to death (h)" if col == 0 else "")
            if c > 0:
                ax.text(0.5, 0.95, f"Selected −{(c-s)/c*100:.1f}%",
                        transform=ax.transAxes, ha="center", va="top", fontsize=9)
    fig.suptitle("Task B: Adult starvation resistance by sex and larval rearing diet")
    fig.tight_layout()
    out = FIG / "task_b_starvation_by_sex.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Wrote {out}")


def plot_tradeoff_panels(df, task_a):
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    for ax, (sex, color_m, color_f) in zip(
        axes,
        [("male", "#4393c3", "#92c5de"), ("female", "#d6604d", "#f4a582")],
    ):
        for diet, marker in [("standard", "o"), ("poor", "s")]:
            points, r = tradeoff_by_sex(df, diet, sex, task_a)
            for regime, color in [("control", "#2166ac"), ("selected", "#b2182b")]:
                pts = [p for p in points if p["regime"] == regime]
                ax.scatter(
                    [p["task_a"] for p in pts],
                    [p["task_b"] for p in pts],
                    c=color, marker=marker, s=70, alpha=0.85,
                    edgecolors="k", linewidths=0.4,
                    label=f"{regime}, {diet}" if ax is axes[0] else None,
                )
            ax.text(0.02, 0.98 - (0 if diet == "standard" else 0.08),
                    f"{diet}: r={r:.2f}, n={len(points)}",
                    transform=ax.transAxes, fontsize=8, va="top")
        ax.set_xlabel("Task A (composite)")
        ax.set_ylabel("Task B (hours)")
        ax.set_title(sex.capitalize())
        ax.grid(True, alpha=0.3)
    fig.suptitle("Cross-task trade-off by sex (○ standard, □ poor larval rearing)")
    fig.tight_layout()
    out = FIG / "tradeoff_task_a_vs_b_by_sex.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Wrote {out}")


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    TAB.mkdir(parents=True, exist_ok=True)

    df = load_starvation()
    task_a = load_task_a()
    summary = {"regime_means_by_sex": regime_means_by_sex(df), "tradeoff_by_sex": {}}

    for diet in ["standard", "poor"]:
        for sex in ["male", "female"]:
            pts, r = tradeoff_by_sex(df, diet, sex, task_a)
            summary["tradeoff_by_sex"][f"{diet}_{sex}"] = {
                "n_populations": len(pts),
                "pearson_r": round(r, 3),
            }
            print(f"[{diet} / {sex}] n={len(pts)}, r={r:.3f}")

    (TAB / "starvation_by_sex_summary.json").write_text(json.dumps(summary, indent=2))
    plot_by_sex_boxplots(df)
    plot_tradeoff_panels(df, task_a)
    print(f"Wrote {TAB / 'starvation_by_sex_summary.json'}")


if __name__ == "__main__":
    main()
