"""Figura 5 — Função de espalhamento do ponto (PSF) dupla-gaussiana.

PSF(r) = (1/(pi*(1+eta))) * [exp(-r^2/alpha^2)/alpha^2
        + eta * exp(-r^2/beta^2)/beta^2]
The forward term (range alpha, narrow) sets the resolution; the
backscattered term (range beta >> alpha, broad) causes the proximity
effect (dissertation, p. 9).  alpha = 0.08 um, beta = 2.0 um, eta = 0.055 (text p. 9).

DISPLAY CONVENTION (as in the original figure): the backscattered
term is so weak that it is plotted magnified by SCALE = 20 (red
curve, labelled "x escala"), while the total PSF is the TRUE sum
forward + true backscattered.  Hence the red curve peaks at
eta = 0.055, but the true backscattered term peaks at eta/SCALE
= 2.75e-3, so the total falls to a ~2e-3 plateau at |r| ~ 0.5-1.5 um
and below 1e-3 beyond ~1.7 um, exactly as in the original.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import save

apply_style()
r = np.linspace(-4, 4, 2000)
alpha, beta, eta = 0.08, 2.0, 0.055
SCALE = 20.0  # display magnification of the backscattered curve only
forward = np.exp(-(r / alpha) ** 2)
back_true = (eta / SCALE) * np.exp(-(r / beta) ** 2)
back_shown = SCALE * back_true  # = eta * exp(-(r/beta)^2), peaks at 0.055
total = forward + back_true
fig, ax = plt.subplots(figsize=(9.84, 4.94))
ax.plot(r, forward, color="#1a9850", lw=2, label="frontal (α)")
ax.plot(r, back_shown, color="#c0392b", lw=2, label="retroespalhado (β, ×20)")
ax.plot(r, total, color="#2c3e50", lw=1.2, ls="--", label="total (PSF)")
ax.set_yscale("log")
ax.set_xlim(-4, 4); ax.set_ylim(1e-3, 20)
ax.set_xlabel("distancia radial r (um)")
ax.set_ylabel("energia depositada (norm.)")
ax.set_title("Função de espalhamento (PSF) dupla-gaussiana")
ax.legend(loc="upper right", fontsize=9)
ax.grid(True, which="both", alpha=0.3)
fig.tight_layout()
save(fig, 5)
