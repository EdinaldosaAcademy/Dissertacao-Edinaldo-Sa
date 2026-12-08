"""Figura 7 — Revelação seletiva (MIBK/IPA).

The developer dissolves the exposed PMMA, opening windows that
reproduce the pattern written by the beam (dissertation, p. 11).
Left: before development (exposed region hatched). Right: after
development (opening in the resist).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, box, save

apply_style()
fig, ax = new_ax(7, (9.84, 5.26), (0, 10), (0, 5.26))
# --- left panel: before development
ax.text(2.5, 4.95, "Antes da revelação", ha="center", fontsize=13, fontweight="bold")
box(ax, 0.4, 1.55, 1.55, 1.55, "#9dc3e6", ec="#2c3e50")
box(ax, 1.95, 1.55, 1.1, 1.55, "#f2d060", ec="#b8860b", hatch="///")
box(ax, 3.05, 1.55, 1.55, 1.55, "#9dc3e6", ec="#2c3e50")
ax.text(2.5, 3.55, "região exposta", ha="center", fontsize=10)
box(ax, 0.4, 1.05, 4.2, 0.5, "#2c3e50", ec="#2c3e50")
box(ax, 0.4, 0.35, 4.2, 0.7, "#8a9a9b", ec="#2c3e50")
# --- right panel: after development
ax.text(7.5, 4.95, "Após revelação (MIBK/IPA)", ha="center", fontsize=13, fontweight="bold")
box(ax, 5.4, 1.55, 1.55, 1.55, "#9dc3e6", ec="#2c3e50")
box(ax, 8.05, 1.55, 1.55, 1.55, "#9dc3e6", ec="#2c3e50")
ax.text(7.5, 3.55, "abertura no resist", ha="center", fontsize=10)
box(ax, 5.4, 1.05, 4.2, 0.5, "#2c3e50", ec="#2c3e50")
box(ax, 5.4, 0.35, 4.2, 0.7, "#8a9a9b", ec="#2c3e50")
fig.tight_layout()
save(fig, 7)
