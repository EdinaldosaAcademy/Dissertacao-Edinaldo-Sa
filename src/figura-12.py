"""Figura 12 — Comparação entre alótropos do carbono.

Dimensionality and hybridisation give radically different electronic
and mechanical properties from the same elemental chemistry
(dissertation, p. 16).  Four panels: graphite (2D layers), diamond
(3D structure), graphene (monoatomic), SWCNT (cylindrical structure).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import honeycomb, save

apply_style()
fig, axes = plt.subplots(2, 2, figsize=(9.84, 9.22))
fig.suptitle("Comparação dos Alótropos do Carbono", fontweight="bold", fontsize=14, y=0.98)
for ax in axes.ravel():
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
# graphite: 2D layers of hexagons
ax = axes[0, 0]; ax.set_title("Grafite", fontweight="bold")
honeycomb(ax, 0.4, 4.0, cols=7, rows=3, r=0.55, fc="#2c3e50")
ax.text(5, 2.6, "Camadas 2D", ha="center", fontsize=10)
# diamond: 3D lattice of dots
ax = axes[0, 1]; ax.set_title("Diamante", fontweight="bold")
for row in range(5):
    for col in range(7):
        x = 1.0 + col * 1.25 + (0.35 if row % 2 else 0)
        y = 3.0 + row * 1.25
        ax.plot([x, x + 0.35], [y, y + 0.35], "o", color="#2e9bd6", ms=7)
ax.text(5, 2.2, "Estrutura 3D", ha="center", fontsize=10)
# graphene: monoatomic honeycomb
ax = axes[1, 0]; ax.set_title("Grafeno", fontweight="bold")
honeycomb(ax, 0.4, 2.5, cols=7, rows=6, r=0.5, fc="#1a9850")
ax.text(5, 1.2, "Monoatômico", ha="center", fontsize=10)
# SWCNT: cylinder drawn as stacked ellipses + helical lines
ax = axes[1, 1]; ax.set_title("Nanotubo SWCNT", fontweight="bold")
rng = np.random.default_rng(1)
for k in range(11):
    y = 1.6 + k * 0.68
    th = np.linspace(0, 2 * np.pi, 100)
    ax.plot(5 + 1.9 * np.cos(th), y + 0.55 * np.sin(th),
            color="#8e44ad", lw=0.7, alpha=0.7)
for k in range(7):
    xs = np.linspace(3.1, 6.9, 40)
    ax.plot(xs, 1.6 + 6.8 * (xs - 3.1) / 3.8 * 0 + (1.6 + (k % 3)) + 0.9 * np.sin((xs - 3.1) * 2.2 + k),
            color="#8e44ad", lw=0.5, alpha=0.5)
ax.text(5, 0.9, "Estrutura Cilíndrica", ha="center", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.96])
save(fig, 12)
