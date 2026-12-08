"""Figura 18 — Oscilações quânticas do tipo Shubnikov–de Haas.

Resistance oscillates periodically with the inverse magnetic field;
the oscillation frequency measures the extremal area of the Fermi
surface (dissertation, p. 21).  Illustrative curves: Rxx(B) is
periodic in 1/B, so the oscillations crowd together at low B; the
right panel plots the same signal against 1/B, where it is periodic.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import save

apply_style()
F = 3.5  # oscillation frequency in 1/T (illustrative)
B = np.linspace(1.0, 9.0, 1200)
invB = 1.0 / B
R_B = 1.05 + 0.30 * np.sin(2 * np.pi * F * invB) * np.exp(-0.35 * invB) + 0.06 * B / 9
x2 = np.linspace(0.1, 1.0, 1200)
R_inv = 1.05 + 0.28 * np.sin(2 * np.pi * 5.0 * x2) * np.exp(-0.6 * x2) + 0.05 * x2
fig, axes = plt.subplots(1, 2, figsize=(9.84, 4.64), sharey=True)
axes[0].plot(B, R_B, color="#2e75b6", lw=1.6)
axes[0].set_xlabel("Campo magnético B (T)")
axes[0].set_ylabel("Rxx (u.a.)")
axes[0].set_title("Oscilações Shubnikov–de Haas")
axes[0].set_xlim(1, 9)
axes[1].plot(x2, R_inv, color="#1a9850", lw=1.6)
axes[1].set_xlabel("1/B (T⁻¹)")
axes[1].set_title("Periodicidade em 1/B (frequência F)")
axes[1].set_xlim(0.1, 1.0)
for ax in axes:
    ax.set_ylim(0.6, 1.45)
    ax.grid(True, alpha=0.3)
fig.tight_layout()
save(fig, 18)
