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
# One SdH signal, periodic in 1/B with frequency F ~ 6 T: peaks at
# 1/B = 1/6 + k/6 (B = 6, 3, 2, 1.5, 1.2, 1.0 T), minimum ~0.66-0.70
# at B ~ 4 T (1/B = 0.25), peak ~1.39 at B ~ 6 T falling to ~0.79
# at 9 T.  Amplitude decays with 1/B (0.38 -> ~0.13), i.e. it GROWS
# with B in the left panel and DECAYS across the right panel; there
# is no rising background term.  Values are illustrative — the text
# gives no numeric F.
F = 6.0
BASE = 1.02
def Rxx(u):
    """SdH resistance vs u = 1/B (T^-1)."""
    amp = 0.38 * np.exp(-1.15 * (u - 0.1))
    return BASE + amp * np.cos(2 * np.pi * F * (u - 1.0 / F))
B = np.linspace(1.0, 9.0, 1200)
R_B = Rxx(1.0 / B)
x2 = np.linspace(0.1, 1.0, 1200)
R_inv = Rxx(x2)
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
