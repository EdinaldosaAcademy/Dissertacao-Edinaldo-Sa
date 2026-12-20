"""Figura 10 — Deposição da bicamada de contato (Ti/Au).

Titanium promotes adhesion to the substrate and to the graphite, and
gold ensures conduction and chemical stability of the connection
surface (dissertation, p. 14).

Positions measured from the original figure (984x625 px, y measured
from the bottom in data units): the whole stack sits higher than in
the first version, with a white margin below the substrate
(substrate y 0.85-1.75); graphite 1.75-2.00, Ti 2.00-2.22, Au
2.22-2.62; contacts flush with the graphite ends; evaporation
arrows end ~0.16 above the Au, tips just above it.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save, GOLD

apply_style()
fig, ax = new_ax(10, (9.84, 6.25), (0, 10), (0, 6.25))
ax.set_title("Deposição de contatos metálicos (Ti/Au)", fontweight="bold", pad=12)
ax.text(5.0, 5.30, "evaporação de Ti/Au", color="#c0392b", ha="center",
        fontsize=12, fontweight="bold")
# evaporation arrows: start just below the title, end ~0.16 above
# the Au (tips just above it, as in the original). shrinkB=0 so the
# arrow tip lands exactly at xy (matplotlib's default shrink pulls
# the visible tip ~0.1 units short of xy)
for x in (3.12, 5.51):
    ax.annotate("", xy=(x, 2.78), xytext=(x, 5.15),
                arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.4,
                                shrinkA=0, shrinkB=0))
# substrate (with white margin below), graphite strip, Ti, Au contacts
box(ax, 0.86, 0.85, 8.29, 0.90, "#8a9a9b", ec="#2c3e50")
ax.text(5.0, 1.30, "Si / SiO2", color="white", ha="center", va="center", fontsize=11)
box(ax, 2.59, 1.75, 3.45, 0.25, "#2c3e50", ec="#2c3e50")
ax.text(5.0, 1.88, "grafite", color="white", ha="center", va="center", fontsize=10)
for x in (2.59, 4.98):
    box(ax, x, 2.00, 1.06, 0.22, "#8a9a9b", ec="#595959")
    box(ax, x, 2.22, 1.06, 0.40, GOLD, ec="#b8860b")
ax.text(2.35, 2.11, "Ti (adesão)", color="#595959", ha="right", va="center", fontsize=10)
ax.text(6.28, 2.42, "Au (condução)", color="#8a6d00", ha="left", va="center", fontsize=10)
fig.tight_layout()
save(fig, 10)
