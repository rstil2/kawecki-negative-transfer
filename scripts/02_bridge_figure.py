#!/usr/bin/env python3
"""Combined bridge figure using replicate-level Task B (supplementary) + Task A (Dryad)."""
from pathlib import Path
import csv
import statistics

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "outputs" / "tables"
FIG = ROOT / "outputs" / "figures"

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_joined(diet="poor"):
    path = TAB / f"joined_task_a_task_b_{diet}.csv"
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main():
    for diet in ["standard", "poor"]:
        points = load_joined(diet)
        ctrl = [p for p in points if p["regime"] == "control"]
        sel = [p for p in points if p["regime"] == "selected"]

        fig, ax = plt.subplots(figsize=(7, 6))
        ax.scatter([float(p["task_a"]) for p in ctrl], [float(p["task_b"]) for p in ctrl],
                   s=120, c="#2166ac", label="Control", edgecolors="k", linewidths=0.5, zorder=3)
        ax.scatter([float(p["task_a"]) for p in sel], [float(p["task_b"]) for p in sel],
                   s=120, c="#b2182b", label="Selected (malnutrition-adapted)", edgecolors="k", linewidths=0.5, zorder=3)

        # Population centroids
        ca = statistics.mean(float(p["task_a"]) for p in ctrl)
        cb = statistics.mean(float(p["task_b"]) for p in ctrl)
        sa = statistics.mean(float(p["task_a"]) for p in sel)
        sb = statistics.mean(float(p["task_b"]) for p in sel)
        ax.scatter([ca], [cb], s=300, c="#2166ac", marker="X", zorder=4)
        ax.scatter([sa], [sb], s=300, c="#b2182b", marker="X", zorder=4)
        ax.annotate("", xy=(sa, sb), xytext=(ca, cb),
                    arrowprops=dict(arrowstyle="->", color="gray", lw=2))
        ax.text(0.02, 0.02,
                f"Mean shift: Task A {sa-ca:+.3f}, Task B {sb-cb:+.1f} h\n"
                f"Starvation: Selected survives {(cb-sb)/cb*100:.1f}% less",
                transform=ax.transAxes, fontsize=9, va="bottom",
                bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5))

        ax.set_xlabel("Task A: Larval malnutrition tolerance (Dryad)")
        ax.set_ylabel("Task B: Adult starvation resistance (hours)")
        ax.set_title(f"Evolutionary negative transfer ({diet} larval diet)\n"
                     "Kawecki et al. 2021 phenotypes + Erkosar Dryad Task A")
        ax.legend(loc="upper right")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        out = FIG / f"bridge_negative_transfer_{diet}.png"
        fig.savefig(out, dpi=150)
        plt.close(fig)
        print(f"Wrote {out}")


if __name__ == "__main__":
    main()
