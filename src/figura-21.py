"""Figura 21 — Método da linha de transmissão (TLM).

Total resistance vs. contact distance gives the contact resistance
from the intercept (2Rc) and the sheet resistance from the slope of
the fitted line (dissertation, p. 27).  Points are the illustrative
values plotted in the original figure (L in um, RT in ohm).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import save

apply_style()
L = np.array([2, 5, 10, 15, 20, 30], dtype=float)
RT = np.array([15, 19, 26, 33, 40, 54], dtype=float)
slope, intercept = np.polyfit(L, RT, 1)  # slope = Rsheet/W, intercept = 2Rc
x = np.linspace(-13, 32, 200)
fig, ax = plt.subplots(figsize=(9.22, 5.14))
ax.plot(x, slope * x + intercept, color="#c0392b", ls="--", lw=1.5)
ax.plot(L, RT, "o", color="#1f77b4", ms=7)
ax.axvline(0, color="black", lw=0.8)
ax.axhline(0, color="black", lw=0.8)
ax.set_xlim(-13, 32); ax.set_ylim(-5, 60)
ax.set_xlabel("Distancia entre contatos L (um)")
ax.set_ylabel("Resistência total RT (ohm)")
ax.set_title(f"Método TLM: RT = 2Rc + Rsheet·L/W")
ax.text(0.8, 47, "intercepto = 2Rc\n(resistência de contato)", color="#c0392b", fontsize=10)
ax.grid(True, alpha=0.3)
fig.tight_layout()
save(fig, 21)
