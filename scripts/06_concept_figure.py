#!/usr/bin/env python3
"""Fig. 1: Concept diagram — evolution ↔ multi-task learning shared architecture."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "outputs" / "figures"

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


def draw_box(ax, xy, w, h, text, fc, ec="black", fontsize=9):
    x, y = xy
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                         facecolor=fc, edgecolor=ec, linewidth=1.2)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize,
            wrap=True)


def main():
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.5))
    for ax in axes:
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis("off")

    # --- Evolution panel ---
    ax = axes[0]
    ax.set_title("Experimental evolution\n(Kawecki et al. 2021)", fontsize=12, fontweight="bold")
    draw_box(ax, (2.5, 7.2), 5, 1.2, "Shared genome\n(polygenic regulatory network)",
             fc="#d1e5f0", fontsize=10)
    draw_box(ax, (0.8, 4.5), 3.2, 1.3, "Task A\nLarval malnutrition\ntolerance", fc="#a6dba0")
    draw_box(ax, (5.8, 4.5), 3.2, 1.3, "Task B\nAdult starvation\nresistance", fc="#f4a582")
    ax.annotate("", xy=(2.2, 5.8), xytext=(4.5, 7.2),
                arrowprops=dict(arrowstyle="->", color="#2166ac", lw=2))
    ax.annotate("", xy=(7.6, 5.8), xytext=(5.5, 7.2),
                arrowprops=dict(arrowstyle="->", color="#b2182b", lw=2))
    ax.text(1.5, 3.5, "Selected:\n↑ survival\n↓ dev time", fontsize=9, color="#2166ac", fontweight="bold")
    ax.text(6.5, 3.5, "Selected:\n↓ starvation\nhours", fontsize=9, color="#b2182b", fontweight="bold")
    ax.text(5, 1.2, "Trade-off = negative transfer", ha="center", fontsize=10, style="italic")

    # --- ML panel ---
    ax = axes[1]
    ax.set_title("Multi-task learning", fontsize=12, fontweight="bold")
    draw_box(ax, (2.5, 7.2), 5, 1.2, "Shared hidden layers\n(shared parameters θ)",
             fc="#d1e5f0", fontsize=10)
    draw_box(ax, (0.8, 4.5), 3.2, 1.3, "Task A loss\n(malnutrition\ntolerance)", fc="#a6dba0")
    draw_box(ax, (5.8, 4.5), 3.2, 1.3, "Task B loss\n(starvation\nsurvival)", fc="#f4a582")
    ax.annotate("", xy=(2.2, 5.8), xytext=(4.5, 7.2),
                arrowprops=dict(arrowstyle="->", color="#2166ac", lw=2))
    ax.annotate("", xy=((7.6, 5.8)), xytext=(5.5, 7.2),
                arrowprops=dict(arrowstyle="->", color="#b2182b", lw=2))
    ax.text(1.5, 3.5, "Training:\n↓ Task A loss", fontsize=9, color="#2166ac", fontweight="bold")
    ax.text(6.3, 3.5, "Side effect:\n↑ Task B loss", fontsize=9, color="#b2182b", fontweight="bold")
    ax.text(5, 1.2, "Negative transfer", ha="center", fontsize=10, style="italic")

    fig.suptitle("Shared architecture, competing tasks: evolution and multi-task learning",
                 fontsize=13, fontweight="bold", y=1.02)
    fig.tight_layout()
    out = FIG / "fig01_concept_shared_architecture.png"
    fig.savefig(out, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
