"""Figura 1 — Litografia de varredura por sonda (AFM).

Reconstruction of the schematic: an AFM tip (cathode) over a
HOPG/graphene surface (anode); the applied voltage drives local
anodic oxidation, writing oxide lines under the water meniscus.
Caption (dissertation, p. 5): the AFM tip as a local writing tool,
one of the alternative nanofabrication routes that delimit the
application niche of electron-beam lithography.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from common.style import apply_style, COLORS
from common.helpers import new_ax, box, save

apply_style()
fig, ax = new_ax(1, (9.84, 6.24), (0, 10), (0, 6.24))
ax.set_title("Litografia por Oxidação Anódica Local (AFM)", fontweight="bold", pad=12)
# substrate: HOPG / graphene (anode)
box(ax, 0.2, 0.0, 9.6, 1.15, "#2c3e50", ec="#2c3e50")
ax.text(5.0, 0.55, "HOPG / grafeno (ânodo)", color="white", ha="center", va="center", fontsize=11)
# oxide lines already written
for x in (2.3, 3.9, 5.6, 7.4):
    box(ax, x, 1.15, 0.28, 0.38, "#ed7d31", ec="#b45309")
# water meniscus under the tip
ax.add_patch(Ellipse((6.05, 1.62), 0.95, 0.42, facecolor="#bcd9f0", edgecolor="#7fb3d5", zorder=3))
# AFM tip: vertical line + arrow down to the surface
ax.annotate("", xy=(6.05, 1.85), xytext=(6.05, 5.15),
            arrowprops=dict(arrowstyle="-|>", color="#2c3e50", lw=1.8))
ax.annotate("", xy=(6.05, 5.45), xytext=(6.05, 5.15),
            arrowprops=dict(arrowstyle="-|>", color="#e74c3c", lw=1.8))
ax.text(6.25, 5.25, "V aplicada", color="#e74c3c", fontsize=11, va="center")
ax.text(6.25, 4.35, "ponta AFM (cátodo)", fontsize=11, va="center")
ax.text(6.05, 2.15, "linhas de óxido (padrão)", color="#8a5a00", fontsize=10, ha="center")
ax.text(7.75, 1.45, "menisco de H2O", color="#2e75b6", fontsize=10, va="center")
fig.tight_layout()
save(fig, 1)
