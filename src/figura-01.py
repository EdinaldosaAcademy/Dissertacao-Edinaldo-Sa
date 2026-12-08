"""Figura 1 — Litografia de varredura por sonda (AFM).

Reconstruction of the schematic: an AFM tip (cathode) over a
HOPG/graphene surface (anode); the applied voltage drives local
anodic oxidation, writing oxide lines under the water meniscus.
Caption (dissertation, p. 5): the AFM tip as a local writing tool,
one of the alternative nanofabrication routes that delimit the
application niche of electron-beam lithography.

Positions measured from the original figure (984x624 px, y measured
from the bottom in data units): substrate spans y 0.59-1.89 with a
white margin below it; oxide bars 0.20 wide x 0.30 high sit on the
substrate top; the meniscus (0.97 x 0.30) sits ON the middle bar,
centred on the tip axis, and the tip arrow ends inside it.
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
# substrate: HOPG / graphene (anode), with white margin below it
box(ax, 0.6, 0.59, 8.8, 1.30, "#2c3e50", ec="#2c3e50")
ax.text(5.0, 1.24, "HOPG / grafeno (ânodo)", color="white", ha="center", va="center", fontsize=11)
# oxide lines already written: tall narrow bars (0.20 x 0.30) on the
# substrate top (y = 1.89); the middle one is centred under the tip
for x in (2.34, 4.17, 5.90, 7.32):
    box(ax, x, 1.89, 0.20, 0.30, "#ed7d31", ec="#b45309")
# water meniscus under the tip: wide and flat (0.97 x 0.30), centred
# on the tip axis x = 6.0, sitting ON the oxide line below the tip
ax.add_patch(Ellipse((6.0, 2.09), 0.97, 0.30, facecolor="#bcd9f0", edgecolor="#7fb3d5", zorder=3))
# AFM tip: vertical line + arrow down into the meniscus
ax.annotate("", xy=(6.0, 2.09), xytext=(6.0, 4.09),
            arrowprops=dict(arrowstyle="-|>", color="#2c3e50", lw=1.8))
ax.annotate("", xy=(6.0, 4.39), xytext=(6.0, 4.09),
            arrowprops=dict(arrowstyle="-|>", color="#e74c3c", lw=1.8))
ax.text(6.25, 4.34, "V aplicada", color="#e74c3c", fontsize=11, va="center")
ax.text(6.25, 3.69, "ponta AFM (cátodo)", fontsize=11, va="center")
# label to the LEFT of the tip axis, so the arrow never crosses it
ax.text(5.75, 2.34, "linhas de óxido (padrão)", color="#8a5a00", fontsize=10, ha="right", va="center")
ax.text(6.60, 2.09, "menisco de H2O", color="#2e75b6", fontsize=10, va="center")
fig.tight_layout()
save(fig, 1)
