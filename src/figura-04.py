"""Figura 4 — Curva de contraste de um resiste positivo (PMMA).

Remaining thickness after development falls steeply around the
clearing dose D0; the slope of the transition defines the contrast
gamma (dissertation, p. 8).  Illustrative logistic curve in log-dose,
D0 = 250 uC/cm2, chosen so the curve passes through the values the
text describes (thickness ~1 at low dose, ~0.5 at D0, ~0 at 1000).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import save

apply_style()
D = np.logspace(1, 3, 400)
D0, gamma = 250.0, 2.5
thickness = 1.0 / (1.0 + (D / D0) ** gamma)
fig, ax = plt.subplots(figsize=(9.84, 5.45))
ax.plot(D, thickness, color="#7b2cbf", lw=2)
ax.set_xscale("log")
ax.set_xlim(10, 1000); ax.set_ylim(-0.05, 1.05)
ax.set_xlabel("Dose (uC/cm2)")
ax.set_ylabel("Espessura remanescente normalizada")
ax.set_title("Curva de contraste do resist (PMMA positivo)")
ax.axvline(D0, color="#e74c3c", ls="--", lw=1.2)
ax.text(D0 + 15, 0.52, "D0 (dose de\nlimpeza)", color="#e74c3c", fontsize=10, va="center")
ax.grid(True, which="both", alpha=0.3)
fig.tight_layout()
save(fig, 4)
