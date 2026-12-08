"""Figura 20 — Geometrias de medida de transporte.

Left: conventional Hall bar. Right: the "L" geometry adopted in this
work, with the segments that can be accessed individually or together
(dissertation, p. 24).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save, GOLD

apply_style()
fig, ax = new_ax(20, (9.83, 4.41), (0, 10), (0, 4.41))
# --- Hall bar (left)
ax.text(2.3, 4.15, "Barra Hall", ha="center", fontsize=12, fontweight="bold")
box(ax, 0.55, 1.55, 3.5, 1.25, "#9dc3e6", ec="#1f3864")
for x in (1.25, 2.15, 3.05):
    box(ax, x, 2.8, 0.28, 0.42, GOLD, ec="#b8860b")
    box(ax, x, 1.13, 0.28, 0.42, GOLD, ec="#b8860b")
box(ax, 0.27, 1.55, 0.28, 1.25, GOLD, ec="#b8860b")
box(ax, 4.05, 1.55, 0.28, 1.25, GOLD, ec="#b8860b")
ax.text(2.3, 3.5, "VH", ha="center", fontsize=11, fontstyle="italic")
ax.text(0.08, 2.17, "I", ha="center", fontsize=12, fontweight="bold")
ax.annotate("", xy=(2.3, 0.55), xytext=(2.3, 0.95),
            arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.6))
ax.text(2.45, 0.72, "B", color="#c0392b", fontsize=11, fontweight="bold", va="center")
# --- L geometry (right)
ax.text(7.6, 4.15, "Geometria em L (este trabalho)", ha="center", fontsize=12, fontweight="bold")
ax.text(7.6, 3.85, "mede cada perna e o conjunto", ha="center", fontsize=8.5)
# L polygon: vertical arm + horizontal arm
ax.add_patch(plt.Polygon([(6.85, 0.60), (6.85, 3.30), (7.65, 3.30), (7.65, 1.40),
                          (9.35, 1.40), (9.35, 0.60)], closed=True,
                         facecolor="#2c3e50", edgecolor="#2c3e50"))
for x, y in ((6.7, 3.05), (6.7, 1.70), (8.35, 0.30), (9.0, 0.30)):
    box(ax, x, y, 0.55, 0.55, GOLD, ec="#b8860b")
fig.tight_layout()
save(fig, 20)
