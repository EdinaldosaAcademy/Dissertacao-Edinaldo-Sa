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
honeycomb(ax, 0.7, 0.5, cols=6, rows=5, r=0.44, fc="#2c3e50",
          dx=1.73, dy=0.8)
# C–C distance 1.42 Å (in-plane): white double arrow + white bold label
# ON the bottom-row hexagon (2nd from the left, centre ~ (2.43, 0.5)),
# so it stays legible against the dark hexagon instead of blue-on-dark
ax.annotate("", xy=(2.76, 0.65), xytext=(2.10, 0.65),
            arrowprops=dict(arrowstyle="<->", color="white", lw=1.6))
ax.text(2.43, 0.36, "1.42 Å", color="white", ha="center", fontsize=10,
        fontweight="bold")
# interlayer spacing 3.35 Å: vertical red double arrow OVER the
# bottom-row hexagon at the right (centre ~ (7.62, 0.5)), label to
# its right, both inside the figure
ax.annotate("", xy=(7.62, 0.72), xytext=(7.62, 0.28),
            arrowprops=dict(arrowstyle="<->", color="red", lw=1.6))
ax.text(7.85, 0.5, "3.35 Å", color="red", fontsize=10, va="center")
fig.tight_layout()
save(fig, 11)
