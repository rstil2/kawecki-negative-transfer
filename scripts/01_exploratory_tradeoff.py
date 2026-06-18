#!/usr/bin/env python3
"""
Exploratory analysis: larval malnutrition tolerance (Task A) from Dryad Erkosar et al. 2018.
Compares Selected vs Control populations — evolutionary analogue of multi-task training.

Outputs figures and summary tables to outputs/.
"""
from pathlib import Path
import csv
import statistics
import json

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FIG = ROOT / "outputs" / "figures"
TAB = ROOT / "outputs" / "tables"
FIG.mkdir(parents=True, exist_ok=True)
TAB.mkdir(parents=True, exist_ok=True)

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


def load_survival():
    for name in ("Survival&DevelopmentTime.csv", "Survival_DevelopmentTime.csv"):
        path = RAW / name
        if path.exists():
            break
    else:
        raise FileNotFoundError("No survival CSV in data/raw/")
    first_line = path.read_text().splitlines()[0]
    delim = ";" if ";" in first_line else ","
    rows = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f, delimiter=delim)
        for r in reader:
            rows.append({
                "regime": r["Regime"].strip().lower(),
                "population": r["Population"].strip(),
                "microbiota": r["Microbiota"].strip(),
                "replicate": r["Replicate"].strip(),
                "dev_time": float(r["MeanTimeToPupatoin"]),
                "survival": float(r["ProportionSurviving"]),
            })
    return rows


def aggregate_by_population(rows, microbiota=None):
    """Population means across replicates A/B/C."""
    pops = {}
    for r in rows:
        if microbiota and r["microbiota"] != microbiota:
            continue
        key = (r["regime"], r["population"])
        pops.setdefault(key, {"dev": [], "surv": []})
        pops[key]["dev"].append(r["dev_time"])
        pops[key]["surv"].append(r["survival"])
    out = []
    for (regime, pop), v in sorted(pops.items()):
        out.append({
            "regime": regime,
            "population": pop,
            "mean_dev_time": statistics.mean(v["dev"]),
            "mean_survival": statistics.mean(v["surv"]),
            "n_reps": len(v["dev"]),
        })
    return out


def regime_summary(agg):
    by_regime = {}
    for r in agg:
        by_regime.setdefault(r["regime"], {"dev": [], "surv": []})
        by_regime[r["regime"]]["dev"].append(r["mean_dev_time"])
        by_regime[r["regime"]]["surv"].append(r["mean_survival"])
    summary = {}
    for regime, v in by_regime.items():
        summary[regime] = {
            "n_populations": len(v["dev"]),
            "mean_dev_time": statistics.mean(v["dev"]),
            "sd_dev_time": statistics.pstdev(v["dev"]) if len(v["dev"]) > 1 else 0,
            "mean_survival": statistics.mean(v["surv"]),
            "sd_survival": statistics.pstdev(v["surv"]) if len(v["surv"]) > 1 else 0,
        }
    return summary


def task_a_score(mean_survival, mean_dev_time):
    """Higher survival + faster development = better malnutrition tolerance."""
    # Normalize dev time inversely (faster is better); scale for composite
    return mean_survival - (mean_dev_time / 100.0)


def write_csv(path, rows, fieldnames):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def plot_population_comparison(agg, suffix=""):
    if not HAS_MPL:
        return
    controls = [r for r in agg if r["regime"] == "control"]
    selected = [r for r in agg if r["regime"] == "selected"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    for ax, metric, ylab in [
        (axes[0], "mean_survival", "Larval survival (proportion)"),
        (axes[1], "mean_dev_time", "Development time to pupation (days)"),
    ]:
        cvals = [r[metric] for r in controls]
        svals = [r[metric] for r in selected]
        ax.boxplot([cvals, svals], tick_labels=["Control", "Selected"])
        ax.set_ylabel(ylab)
        ax.set_title(f"Task A: {ylab.split('(')[0].strip()}")

    fig.suptitle("Larval malnutrition tolerance (Erkosar Dryad 2018)\nSame Selected/Control lines as Kawecki et al. 2021")
    fig.tight_layout()
    out = FIG / f"task_a_population_comparison{suffix}.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Wrote {out}")


def plot_pareto(agg):
    if not HAS_MPL:
        return
    fig, ax = plt.subplots(figsize=(6, 5))
    for regime, color, label in [
        ("control", "#2166ac", "Control"),
        ("selected", "#b2182b", "Selected (malnutrition-adapted)"),
    ]:
        pts = [r for r in agg if r["regime"] == regime]
        xs = [r["mean_survival"] for r in pts]
        ys = [r["mean_dev_time"] for r in pts]
        ax.scatter(xs, ys, c=color, s=80, label=label, alpha=0.85)
        for r in pts:
            ax.annotate(r["population"].replace("CTL", "C").replace("SEL", "S"),
                        (r["mean_survival"], r["mean_dev_time"]), fontsize=7, alpha=0.7)
    ax.set_xlabel("Larval survival (Task A component 1)")
    ax.set_ylabel("Development time — lower is better (Task A component 2)")
    ax.set_title("Population-level performance on poor-diet larval task")
    ax.legend()
    fig.tight_layout()
    out = FIG / "task_a_pareto_populations.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Wrote {out}")


def main():
    rows = load_survival()
    print(f"Loaded {len(rows)} replicate records from Survival_DevelopmentTime.csv")

    for micro, label in [(None, "all_microbiota"), ("GF", "germ_free"), ("FC", "with_microbiota")]:
        agg = aggregate_by_population(rows, microbiota=micro)
        summary = regime_summary(agg)

        write_csv(TAB / f"population_means_{label}.csv", agg,
                  ["regime", "population", "mean_dev_time", "mean_survival", "n_reps"])
        (TAB / f"regime_summary_{label}.json").write_text(json.dumps(summary, indent=2))

        if micro is None:
            plot_population_comparison(agg)
            plot_pareto(agg)

        ctrl = summary.get("control", {})
        sel = summary.get("selected", {})
        if ctrl and sel:
            surv_gain = (sel["mean_survival"] - ctrl["mean_survival"]) / ctrl["mean_survival"] * 100
            dev_red = (ctrl["mean_dev_time"] - sel["mean_dev_time"]) / ctrl["mean_dev_time"] * 100
            print(f"\n[{label}] Selected vs Control:")
            print(f"  Survival: {ctrl['mean_survival']:.3f} -> {sel['mean_survival']:.3f} ({surv_gain:+.1f}%)")
            print(f"  Dev time: {ctrl['mean_dev_time']:.1f} -> {sel['mean_dev_time']:.1f} ({dev_red:+.1f}% faster)")

    # Bridge note: Task B (starvation) from Kawecki et al. 2021 published effects
    bridge = {
        "source_task_b": "Kawecki et al. 2021 MBE Fig 5B (published means, not replicate-level)",
        "starvation_reduction_standard_diet_pct": 14,
        "starvation_reduction_poor_diet_pct": 27,
        "interpretation": "Selected lines improve Task A (larval malnutrition) but worsen Task B (adult starvation) — negative transfer",
        "pitch": (
            "Experimental evolution in Drosophila already demonstrates negative transfer: "
            "adaptation to larval malnutrition improves one fitness task while degrading another "
            "through shared genomic architecture — the same constraint that limits multi-task machine learning."
        ),
    }
    (TAB / "bridge_summary_literature_task_b.json").write_text(json.dumps(bridge, indent=2))
    print(f"\nWrote {TAB / 'bridge_summary_literature_task_b.json'}")
    print(f"\nPitch: {bridge['pitch']}")


if __name__ == "__main__":
    main()
