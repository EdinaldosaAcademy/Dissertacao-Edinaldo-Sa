"""Figura 3 — Trajetórias de elétrons no sistema resiste-substrato.

Forward scattering widens the beam inside the resist; backscattering
from the substrate deposits energy micrometres away from the incidence
point (dissertation, p. 7).  Trajectories are illustrative Monte-Carlo
random walks (seeded, so the figure is reproducible), not a simulation.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save

rng = np.random.default_rng(21)
apply_style()
fig, ax = new_ax(3, (9.84, 6.23), (0, 10), (0, 6.23))
ax.set_title("Espalhamento de elétrons no resist e no substrato", fontweight="bold", pad=12)
# resist (top) and substrate (bottom)
box(ax, 0.1, 3.35, 9.8, 1.55, "#cfe6f7", ec="none", zorder=1)
box(ax, 0.1, 0.1, 9.8, 3.25, "#dfe3e3", ec="none", zorder=1)
ax.text(0.35, 4.45, "resist (PMMA)", color="#1f3864", fontsize=11, va="center")
ax.text(0.35, 2.9, "substrato (Si/SiO2)", color="#595959", fontsize=11, va="center")
x0, y0 = 5.0, 4.9
# incident beam
ax.plot([x0, x0], [6.1, y0], color="#2c3e50", lw=1.8)
ax.text(x0 + 0.15, 4.75, "feixe incidente", fontsize=10, va="center")
# forward scattering: ~8 short green walks confined to the resist
for _ in range(8):
    x, y = x0, y0
    xs, ys = [x], [y]
    for _ in range(7):
        x = min(max(x + rng.normal(0, 0.12), 4.2), 6.0)
        y -= abs(rng.normal(0, 0.12))
        xs.append(x); ys.append(max(y, 3.45))
    ax.plot(xs, ys, color="#1a9850", lw=0.7, alpha=0.75)
ax.text(6.3, 4.25, "espalhamento\nfrontal", color="#1a9850", fontsize=10, va="center")
# backscattering: ~16 long red walks spreading through the substrate
for _ in range(16):
    x, y = x0, y0
    xs, ys = [x], [y]
    for _ in range(12):
        x = min(max(x + rng.normal(0, 0.45), 1.0), 9.0)
        y -= abs(rng.normal(0, 0.30)) + 0.05
        xs.append(x); ys.append(max(y, 0.6))
    ax.plot(xs, ys, color="#c0392b", lw=0.7, alpha=0.55)
ax.text(8.15, 0.55, "retroespalhamento\n(longo alcance)", color="#c0392b", fontsize=10, va="center")
fig.tight_layout()
save(fig, 3)
