"""Figura 38 — Esquema da geometria em "L".

Each arm has its own pair of terminals; the simultaneous acquisition
of the two arms is the author's information, suggested by the LNCMI
notebook (dissertation, sections 3.4 and 5.4, p. 61).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save, GOLD

apply_style()
fig, ax = new_ax(38, (9.45, 9.44), (0, 10), (0, 10))
# SiO2 background
box(ax, 0.35, 0.35, 9.3, 9.3, "#eef4f8", ec="#b0bec5", zorder=1)
ax.set_title("Dispositivo em L com contatos Ti/Au", fontweight="bold", pad=12)
# graphite L: vertical arm + horizontal arm
ax.add_patch(plt.Polygon([(3.55, 1.55), (3.55, 7.45), (4.75, 7.45), (4.75, 3.55),
                          (8.35, 3.55), (8.35, 1.55)], closed=True,
                         facecolor="#2c3e50", edgecolor="#2c3e50", zorder=2))
for x, y in ((3.0, 7.0), (3.0, 4.65), (6.35, 1.15), (7.65, 1.15)):
    box(ax, x, y, 1.1, 1.1, GOLD, ec="#b8860b", zorder=3)
ax.text(1.45, 5.2, "grafite\nem L", color="#1f3864", fontsize=13, fontweight="bold",
        ha="center", va="center")
ax.text(5.0, 0.75, "duas pernas medidas\nseparadamente e em conjunto",
        color="#1f3864", fontsize=10, ha="center", va="center")
ax.text(9.3, 0.65, "SiO2", color="#7f8c8d", fontsize=11, ha="right", va="center")
fig.tight_layout()
save(fig, 38)
