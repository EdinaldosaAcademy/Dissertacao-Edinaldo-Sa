"""Figura 10 — Deposição da bicamada de contato (Ti/Au).

Titanium promotes adhesion to the substrate and to the graphite, and
gold ensures conduction and chemical stability of the connection
surface (dissertation, p. 14).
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
ax.text(5.0, 5.35, "evaporação de Ti/Au", color="#c0392b", ha="center",
        fontsize=12, fontweight="bold")
# arrows start just below the title text
for x in (3.6, 6.4):
    ax.annotate("", xy=(x, 2.35), xytext=(x, 5.05),
                arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.4))
# substrate, graphite strip, Ti adhesion layer, Au contacts
# (heights as in the original: graphite ~0.30, Ti ~0.15, Au ~0.35)
box(ax, 0.4, 0.35, 9.2, 1.05, "#8a9a9b", ec="#2c3e50")
ax.text(5.0, 0.75, "Si / SiO2", color="white", ha="center", va="center", fontsize=11)
box(ax, 3.1, 1.4, 3.8, 0.30, "#2c3e50", ec="#2c3e50")
ax.text(5.0, 1.55, "grafite", color="white", ha="center", va="center", fontsize=10)
for x in (3.1, 5.85):
    box(ax, x, 1.7, 1.05, 0.15, "#8a9a9b", ec="#595959")
    box(ax, x, 1.85, 1.05, 0.35, GOLD, ec="#b8860b")
ax.text(2.85, 1.77, "Ti (adesão)", color="#595959", ha="right", va="center", fontsize=10)
ax.text(7.15, 2.02, "Au (condução)", color="#8a6d00", ha="left", va="center", fontsize=10)
fig.tight_layout()
save(fig, 10)
