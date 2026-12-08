"""Figura 1 — Litografia de varredura por sonda (AFM).

Template: one script per figure. This script regenerates
img/figura-01.png. Replace the drawing code below with the
reconstructed code for this figure, keeping the shared style
from src/common/style.py.
"""
import matplotlib.pyplot as plt
from common.style import apply_style, COLORS

apply_style()
fig, ax = plt.subplots(figsize=(8, 5))
ax.set_title("Litografia por Oxidação Anódica Local (AFM)")
ax.text(0.5, 0.5, "Figura 1 — a reconstruir\n(see README.md)", ha="center", va="center")
ax.set_axis_off()
fig.tight_layout()
fig.savefig("../img/figura-01.png", dpi=200)
print("img/figura-01.png regenerated (template — replace with real drawing)")
