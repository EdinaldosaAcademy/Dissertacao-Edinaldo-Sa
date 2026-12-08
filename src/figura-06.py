"""Figura 6 — Efeito de proximidade: alargamento e soma de dose.

The effective dose is the convolution of the desired pattern with the
point-spread function: fine isolated features receive less dose than
wide or densely drawn regions (dissertation, p. 10).  Desired pattern:
two wide lines (2 and 8 um) and one fine line (5 um).  Effective dose:
the same pattern convolved with a broad Gaussian, so the lines widen
and the fine line loses height.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import save

apply_style()
x = np.linspace(0, 10, 2000)
def gauss(x, mu, s, a=1.0):
    return a * np.exp(-0.5 * ((x - mu) / s) ** 2)
desired = gauss(x, 2, 0.35) + gauss(x, 5, 0.12) + gauss(x, 8, 0.35)
effective = gauss(x, 2, 0.55) + gauss(x, 5, 0.50, 0.37) + gauss(x, 8, 0.55)
fig, ax = plt.subplots(figsize=(9.84, 5.45))
ax.plot(x, desired, color="#1a9850", lw=2, label="padrão desejado")
ax.plot(x, effective, color="#c0392b", lw=2, label="dose efetiva (c/ proximidade)")
ax.set_xlim(0, 10); ax.set_ylim(-0.05, 1.08)
ax.set_xlabel("posicao (um)")
ax.set_ylabel("dose (norm.)")
ax.set_title("Efeito de proximidade: alargamento e soma de dose")
ax.legend(loc="center", fontsize=10)
ax.grid(True, alpha=0.3)
fig.tight_layout()
save(fig, 6)
