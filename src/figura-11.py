"""Figura 11 — Estrutura em camadas do grafite.

Strong covalent bonds in-plane (C–C distance 1.42 Å) and weak van der
Waals coupling between layers (separation 3.35 Å) (dissertation,
p. 15).  The honeycomb is drawn as rows of hexagons; the 1.42 Å arrow
marks the in-plane bond length and the 3.35 Å marker the layer spacing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, honeycomb, save

apply_style()
fig, ax = new_ax(11, (9.83, 4.18), (0, 10), (0, 4.18))
ax.set_title("Estrutura Cristalina do Grafite\n(Camadas Hexagonais)", fontweight="bold", pad=10)
honeycomb(ax, 0.35, 0.55, cols=9, rows=5, r=0.42, fc="#2c3e50")
# C–C distance 1.42 Å (in-plane)
ax.annotate("", xy=(3.15, 0.62), xytext=(1.95, 0.62),
            arrowprops=dict(arrowstyle="<->", color="blue", lw=1.4))
ax.text(2.55, 0.72, "1.42 Å", color="blue", ha="center", fontsize=10)
# interlayer spacing 3.35 Å
ax.plot([7.55, 7.55], [0.85, 1.25], color="red", lw=1.4)
ax.plot([7.45, 7.65], [1.05, 1.05], color="red", lw=1.4)
ax.text(7.75, 1.05, "3.35 Å", color="red", fontsize=10, va="center")
fig.tight_layout()
save(fig, 11)
