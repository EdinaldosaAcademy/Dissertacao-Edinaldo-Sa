"""Figura 14 — Superfície de Fermi do grafite (esquemática).

Small electron and hole pockets along the H–K–H edge, responsible
for the low carrier density characteristic of the semimetal
(dissertation, p. 18).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.patches import Ellipse, Circle
from common.style import apply_style
from common.helpers import new_ax, save

apply_style()
fig, ax = new_ax(14, (4.9, 6.88), (0, 10), (0, 14))
ax.set_title("Superfície de Fermi do grafite\n(bolsões alongados ao longo de H–K–H)",
             fontweight="bold", pad=10, fontsize=12)
ax.plot([5, 5], [1.2, 12.8], color="#2c3e50", lw=1.2)
# electron pockets (blue, near H ends) and hole pocket (red, centred on K)
# narrow ellipses as in the original (width/height ~0.3); blue pockets
# shifted towards the centre so the H dots stay outside them
ax.add_patch(Ellipse((5, 9.9), 1.6, 5.2, facecolor="#85c1e9", edgecolor="#2e75b6", alpha=0.85, zorder=2))
ax.add_patch(Ellipse((5, 4.1), 1.6, 5.2, facecolor="#85c1e9", edgecolor="#2e75b6", alpha=0.85, zorder=2))
ax.add_patch(Ellipse((5, 7.0), 2.2, 6.4, facecolor="#f5b7b1", edgecolor="#c0392b", alpha=0.8, zorder=3))
# H points sit OUTSIDE the blue ellipses, at the axis ends; K at centre.
# Labels in near-black bold with a thin white halo so they stay legible
# over the coloured pockets; drawn AFTER the ellipses so the K label
# is not washed out by the translucent red pocket.
halo = [pe.withStroke(linewidth=2.5, foreground="white")]
for y, lab in ((12.8, "H"), (7.0, "K"), (1.2, "H")):
    ax.add_patch(Circle((5, y), 0.22, facecolor="#2c3e50", zorder=5))
    ax.text(5.6, y, lab, fontsize=13, fontweight="bold", va="center",
            color="#111111", path_effects=halo)
ax.text(6.6, 9.9, "elétrons", color="#1f618d", fontsize=11, va="center")
ax.text(6.6, 7.0, "buracos", color="#922b21", fontsize=11, va="center")
fig.tight_layout()
save(fig, 14)
