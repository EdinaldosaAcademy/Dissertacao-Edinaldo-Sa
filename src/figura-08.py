"""Figura 8 — Formação da bainha e aceleração iônica (RIE).

The potential drop in the space-charge (sheath) region accelerates
ions perpendicular to the sample surface, giving the etch its
directional character (dissertation, p. 11).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save

apply_style()
fig, ax = new_ax(8, (9.84, 6.24), (0, 10), (0, 6.24))
ax.set_title("Plasma, bainha e aceleração iônica (RIE)", fontweight="bold", pad=12)
box(ax, 0.3, 2.35, 9.4, 2.75, "#e6dcf0", ec="none", zorder=1)
ax.text(5.0, 4.55, "plasma (quase-neutro): e-, íons, radicais", color="#6a3d9a",
        ha="center", fontsize=11)
box(ax, 0.3, 1.15, 9.4, 1.2, "#f5c6c6", ec="none", zorder=1)
ax.text(5.0, 1.75, "bainha (sheath): queda de potencial", color="#c0392b",
        ha="center", fontsize=11)
ax.text(9.7, 1.75, "íons\nacelerados", color="#c0392b", fontsize=10, ha="left", va="center")
for x in [1.0, 1.9, 2.8, 3.7, 4.6, 5.5, 6.4, 7.3, 8.2, 9.1]:
    ax.annotate("", xy=(x, 1.25), xytext=(x, 2.25),
                arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.2))
box(ax, 0.3, 0.1, 9.4, 1.05, "#2c3e50", ec="#2c3e50")
ax.text(5.0, 0.62, "eletrodo / amostra", color="white", ha="center", va="center", fontsize=11)
fig.tight_layout()
save(fig, 8)
