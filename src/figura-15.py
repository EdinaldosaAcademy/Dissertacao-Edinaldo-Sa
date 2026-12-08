"""Figura 15 — Rotas de esfoliação do grafite.

Left: micromechanical (adhesive-tape) exfoliation — a thick graphite
stack on the tape leaves a few layers / graphene behind. Right:
liquid-phase exfoliation — flakes dispersed in solvent + ultrasound
(dissertation, p. 19).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save

rng = np.random.default_rng(11)
apply_style()
fig, ax = new_ax(15, (9.84, 4.41), (0, 10), (0, 4.41))
# left: tape exfoliation
ax.text(2.5, 4.15, "Esfoliação micromecânica (fita)", ha="center", fontsize=12, fontweight="bold")
for i, y in enumerate((3.05, 2.9, 2.75)):
    box(ax, 0.9, y, 2.0, 0.09, "#1a9850", ec="#1a9850")
ax.text(2.5, 3.35, "poucas camadas / grafeno", ha="center", fontsize=10)
for i, y in enumerate((0.75, 0.95, 1.15, 1.35, 1.55)):
    box(ax, 0.4, y, 3.0, 0.12, "#2c3e50", ec="#2c3e50")
ax.text(1.9, 0.45, "grafite (multicamadas)", ha="center", fontsize=10)
ax.annotate("", xy=(3.35, 1.45), xytext=(2.6, 2.15),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.0))
ax.text(2.75, 2.3, "fita adesiva", fontsize=10, ha="left", va="center")
# right: liquid-phase exfoliation (beaker)
ax.text(7.5, 4.15, "Esfoliação em fase líquida", ha="center", fontsize=12, fontweight="bold")
ax.add_patch(plt.Polygon([(6.0, 3.3), (9.0, 3.3), (8.7, 0.75), (6.3, 0.75)],
                         closed=True, facecolor="#cfe6f7", edgecolor="#5dade2", lw=1.2))
for _ in range(22):
    x = rng.uniform(6.35, 8.65); y = rng.uniform(1.0, 3.1)
    ang = rng.uniform(0, 180)
    dx, dy = 0.22 * np.cos(np.radians(ang)), 0.22 * np.sin(np.radians(ang))
    ax.plot([x - dx, x + dx], [y - dy, y + dy], color="#2c3e50", lw=2.2, solid_capstyle="round")
ax.text(7.5, 0.4, "solvente + ultrassom", ha="center", fontsize=10)
fig.tight_layout()
save(fig, 15)
