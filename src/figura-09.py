"""Figura 9 — Corrosão por plasma de oxigênio.

Exposed graphite is removed as volatile CO and CO2, while the PMMA
mask protects the region that will become the device (dissertation,
p. 13).  Ion/radical arrows are illustrative (seeded random).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save

rng = np.random.default_rng(3)
apply_style()
fig, ax = new_ax(9, (9.84, 6.25), (0, 10), (0, 6.25))
ax.set_title("Corrosão por plasma de oxigênio (etching)", fontweight="bold", pad=12)
ax.text(5.0, 5.55, "plasma de O2 (íons + radicais)", color="#ed7d31", ha="center",
        fontsize=12, fontweight="bold")
for _ in range(38):
    x = rng.uniform(0.5, 9.5)
    y1 = rng.uniform(4.3, 5.3); y2 = y1 - rng.uniform(0.9, 2.0)
    ax.annotate("", xy=(x, y2), xytext=(x, y1),
                arrowprops=dict(arrowstyle="-|>", color="#ed7d31", lw=0.9))
# PMMA mask on a graphite strip over the substrate
box(ax, 4.55, 1.65, 0.9, 0.85, "#9dc3e6", ec="#2c3e50")
ax.text(5.0, 2.07, "PMMA", color="#1f3864", ha="center", va="center", fontsize=10)
box(ax, 4.55, 1.4, 0.9, 0.25, "#2c3e50", ec="#2c3e50")
ax.text(8.6, 1.85, "grafite (protegido)", fontsize=10, ha="left", va="center")
box(ax, 0.4, 0.35, 9.2, 1.05, "#8a9a9b", ec="#2c3e50")
ax.text(5.0, 0.75, "Si / SiO2", color="white", ha="center", va="center", fontsize=11)
ax.text(1.5, 0.95, "C + O -> CO, CO2 (voláteis)", color="#8a4a00", fontsize=10, va="center")
fig.tight_layout()
save(fig, 9)
