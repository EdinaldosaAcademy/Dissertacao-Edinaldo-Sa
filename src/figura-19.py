"""Figura 19 — Magnetorresistência do grafite em campos elevados.

Conceptual representation: a region of negative magnetoresistance and
the high-resistance state (HRS) described in the literature
(dissertation, p. 22).  Illustrative curve: resistance stays low up
to ~30 T and rises steeply from the HRS onset at B ≈ 35 T.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import save

apply_style()
B = np.linspace(0, 60, 600)
R = 2 + 780 / (1 + np.exp(-(B - 42) / 6.0))
fig, ax = plt.subplots(figsize=(9.84, 6.59))
ax.plot(B, R, color="#7b2cbf", lw=2)
ax.set_xlim(0, 60); ax.set_ylim(-30, 810)
ax.set_xlabel("Campo magnético B (T)")
ax.set_ylabel("Resistência R(B) (u.a.)")
ax.set_title("Magnetorresistência do grafite e\nEstado de Alta Resistência (HRS)")
ax.axvline(35, color="#e74c3c", ls="--", lw=1.2)
ax.text(36, 430, "início do HRS\n(B ≈ 35 T)", color="#e74c3c", fontsize=10, va="center")
ax.grid(True, alpha=0.3)
fig.tight_layout()
save(fig, 19)
