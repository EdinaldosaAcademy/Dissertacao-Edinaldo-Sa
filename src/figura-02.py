"""Figura 2 — Interação do feixe de elétrons com o filme de PMMA.

The e-beam exposes a narrow region of the PMMA film; chain scission
makes it soluble, while backscattering in the substrate causes the
proximity effect (dissertation, p. 6).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save

apply_style()
fig, ax = new_ax(2, (9.84, 6.25), (0, 10), (0, 6.25))
ax.set_title("Litografia por feixe de elétrons no PMMA", fontweight="bold", pad=12)
# substrate Si/SiO2 and PMMA film
box(ax, 0.4, 0.35, 9.2, 1.05, "#8a9a9b", ec="#2c3e50")
ax.text(5.0, 0.75, "Si / SiO2", color="white", ha="center", va="center", fontsize=11)
box(ax, 0.4, 1.4, 9.2, 1.85, "#9dc3e6", ec="#2c3e50")
ax.text(2.4, 2.3, "PMMA", color="#1f3864", ha="center", va="center", fontsize=11)
# exposed region: chain scission (hatched)
box(ax, 4.55, 1.4, 0.9, 1.85, "#f2d060", ec="#b8860b", hatch="///")
ax.text(5.0, 0.95, "cisão de cadeia", color="#7a5c00", ha="center", fontsize=9)
# electron beam: three green arrows down through the exposed region
for x in (4.85, 5.0, 5.15):
    ax.annotate("", xy=(x, 1.55), xytext=(x, 4.9),
                arrowprops=dict(arrowstyle="-|>", color="#1a9850", lw=1.6))
ax.text(5.0, 5.35, "feixe de elétrons (e-beam)", color="#1a9850", ha="center",
        fontsize=11, fontweight="bold")
# proximity effect arrow
ax.annotate("", xy=(4.35, 1.6), xytext=(1.9, 3.9),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.1))
ax.text(1.9, 4.15, "efeito de proximidade\n(retroespalhamento)", fontsize=10, ha="left", va="bottom")
fig.tight_layout()
save(fig, 2)
