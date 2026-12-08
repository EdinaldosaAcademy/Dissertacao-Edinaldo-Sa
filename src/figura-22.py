"""Figura 22 — Fluxo de fabricação adotado.

Exfoliation, PMMA coating, e-beam writing, MIBK/IPA development,
oxygen-plasma etching, Ti/Au metallisation, lift-off and mounting for
measurement (dissertation, p. 32).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, rbox, save

apply_style()
steps = [
    ("1. Esfoliação\n(fita)", "#8e44ad"),
    ("2. PMMA\n(spin)", "#2e75b6"),
    ("3. Litografia\ne-beam", "#1a9850"),
    ("4. Revelação\nMIBK/IPA", "#27ae60"),
    ("5. Plasma O2\n(etching)", "#ed7d31"),
    ("6. Ti/Au\n(evaporação)", "#c0392b"),
    ("7. Lift-off\n+ medição", "#2c3e50"),
]
fig, ax = new_ax(22, (8.48, 5.19), (0, 10), (0, 6.1))
ax.set_title("Fluxo de fabricação do dispositivo de grafite em L", fontweight="bold", pad=14)
w, h, gap = 1.18, 1.9, 0.22
for i, (label, color) in enumerate(steps):
    x = 0.15 + i * (w + gap)
    rbox(ax, x, 2.1, w, h, fc=color, ec="#2c3e50", lw=1.0)
    ax.text(x + w / 2, 3.05, label, color="white", ha="center", va="center",
            fontsize=9, fontweight="bold")
    if i < len(steps) - 1:
        ax.annotate("", xy=(x + w + gap - 0.03, 3.05), xytext=(x + w + 0.03, 3.05),
                    arrowprops=dict(arrowstyle="-|>", color="#2c3e50", lw=1.4))
fig.tight_layout()
save(fig, 22)
