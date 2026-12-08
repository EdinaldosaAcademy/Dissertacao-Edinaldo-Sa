"""Figura 17 — Princípio da microscopia de força atômica (AFM).

Deflection of a cantilever with a nanometric tip, read by laser and
photodetector, maps the sample topography with sub-nanometric vertical
resolution (dissertation, p. 20).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save, GOLD

apply_style()
fig, ax = new_ax(17, (9.84, 8.28), (0, 10), (0, 8.28))
ax.set_title("Microscópio de Força Atômica (AFM)", fontweight="bold", pad=12)
# photodetector (top left)
box(ax, 1.3, 6.45, 1.7, 1.25, GOLD, ec="#b8860b")
ax.text(2.15, 7.95, "fotodetector", ha="center", fontsize=11)
# laser: dashed red V from the right, reflecting off the cantilever
ax.plot([7.7, 5.55], [6.9, 4.35], color="#e74c3c", ls="--", lw=1.4)
ax.plot([5.55, 2.35], [4.35, 6.6], color="#e74c3c", ls="--", lw=1.4)
ax.text(7.75, 7.0, "laser", color="#e74c3c", fontsize=11)
# cantilever + tip: tilted bar, vertical support, tip touching the sample
ax.plot([3.1, 6.4], [4.45, 4.25], color="#2c3e50", lw=3, solid_capstyle="round")
ax.plot([3.1, 3.1], [4.45, 1.95], color="#2c3e50", lw=1.6)
ax.text(5.55, 4.65, "cantilever + ponta", ha="center", fontsize=11)
# sample and piezo scanner
box(ax, 0.9, 1.05, 8.2, 0.9, "#b8c4c4", ec="#2c3e50")
box(ax, 0.9, 0.15, 8.2, 0.75, "#c9a0dc", ec="#8e44ad")
ax.text(5.0, 0.52, "Amostra (HOPG)", ha="center", fontsize=11)
ax.text(5.0, -0.18, "scanner piezoelétrico (x,y,z)", ha="center", fontsize=10)
fig.tight_layout()
save(fig, 17)
