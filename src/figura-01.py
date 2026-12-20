"""Figura 1 — Litografia de varredura por sonda (AFM).

Reconstruction of the schematic: an AFM tip (cathode) over a
HOPG/graphene surface (anode); the applied voltage drives local
anodic oxidation, writing oxide lines under the water meniscus.
Caption (dissertation, p. 5): the AFM tip as a local writing tool,
one of the alternative nanofabrication routes that delimit the
application niche of electron-beam lithography.

Positions measured from the original figure (984x624 px, y measured
from the bottom in data units): substrate spans y 0.59-1.89 with a
white margin below it; oxide bars 0.15 wide x 0.30 high sit on the
substrate top, evenly spaced, centres at data x 2.63, 4.11, 5.59,
7.05 (mapped from the original via the substrate edges); the
meniscus (0.65 x 0.32) sits just right of the middle bar, its left
edge touching the bar's right edge, centred on the tip axis, and the
tip arrow ends inside it. The "menisco de H2O" label starts just
right of the 4th bar, at meniscus height.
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
# oxide lines already written: narrow bars (0.15 x 0.30) on the
# substrate top (y = 1.89), evenly spaced; the middle one ends just
# left of the tip axis, so the meniscus does not cover it
for cx in (2.63, 4.11, 5.59, 7.05):
    box(ax, cx - 0.075, 1.89, 0.15, 0.30, "#ed7d31", ec="#b45309")
# water meniscus under the tip: (0.65 x 0.32), centred on the tip
# axis x = 6.0, its left edge just touching the middle bar's right
# edge, so the bar stays fully visible
ax.add_patch(Ellipse((6.0, 2.27), 0.65, 0.32, facecolor="#bcd9f0", edgecolor="#7fb3d5", zorder=3))
# AFM tip: vertical line + arrow down into the meniscus
ax.annotate("", xy=(6.0, 2.27), xytext=(6.0, 4.09),
            arrowprops=dict(arrowstyle="-|>", color="#2c3e50", lw=1.8))
ax.annotate("", xy=(6.0, 4.39), xytext=(6.0, 4.09),
            arrowprops=dict(arrowstyle="-|>", color="#e74c3c", lw=1.8))
ax.text(6.25, 4.34, "V aplicada", color="#e74c3c", fontsize=11, va="center")
ax.text(6.25, 3.69, "ponta AFM (cátodo)", fontsize=11, va="center")
# label to the LEFT of the tip axis, so the arrow never crosses it
ax.text(5.75, 2.62, "linhas de óxido (padrão)", color="#8a5a00", fontsize=10, ha="right", va="center")
# label just RIGHT of the 4th bar (right edge 7.13), at meniscus
# height, so it never sits on the bar
ax.text(7.30, 2.25, "menisco de H2O", color="#2e75b6", fontsize=10, va="center")
fig.tight_layout()
save(fig, 1)
