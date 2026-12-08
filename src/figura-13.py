"""Figura 13 — Estrutura eletrônica de baixa energia do grafite de Bernal,
modelo SWMcC simplificado (γ3 = γ4 = 0) (dissertation, p. 17).

(a) Low-energy band edge along the H–K–H edge, with electron pockets
near K and hole pockets near H. (b) In-plane dispersion at K, with
bilayer-like massive bands. (c) In-plane dispersion at H, almost
linear.  Curves are illustrative analytic forms with the published
energy scales (E_F ≈ -24 meV in (a); gap ~0.8 eV scale in (b)/(c) is
the schematic scale of the original figure).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import save

apply_style()
fig, axes = plt.subplots(1, 3, figsize=(12.2, 4.24))
# (a) band edge H-K-H: E3 = gamma2 * lambda^2 / 2  -> parabola, min -40 meV at K
ax = axes[0]
kz = np.linspace(-1, 1, 400)
E = -40 + 40 * kz ** 2
EF = -24.0
ax.plot(kz, E, color="black", lw=1.8, label="E3 = γ2λ²/2")
ax.fill_between(kz, E, EF, where=(np.abs(kz) > 0.62), color="#f5b041", alpha=0.6, label="buracos perto de H")
ax.fill_between(kz, E, EF, where=(np.abs(kz) <= 0.62), color="#85c1e9", alpha=0.6, label="elétrons (perto de K)")
ax.axhline(EF, color="#e74c3c", ls="--", lw=1.2)
ax.text(0.98, EF + 2, "E_F", color="#e74c3c", ha="right", fontsize=10)
ax.set_xlim(-1, 1); ax.set_ylim(-45, 32)
ax.set_xticks([-1, 0, 1]); ax.set_xticklabels(["H", "K", "H"])
ax.set_xlabel("kz ao longo da aresta H–K–H")
ax.set_ylabel("E (meV)")
ax.set_title("(a) borda de banda em kz ∥ = 0", fontsize=11)
ax.legend(fontsize=8, loc="upper left")
# (b) dispersion at K: massive bilayer-like bands
ax = axes[1]
k = np.linspace(-0.05, 0.05, 400)
ax.plot(k, 0.85 + 20 * k ** 2, color="black", lw=1.5)
ax.plot(k, 0.10 - 90 * k ** 2, color="black", lw=1.5)
ax.plot(k, -0.03 + 40 * k ** 2, color="black", lw=1.5)
ax.plot(k, -0.16 - 60 * k ** 2, color="black", lw=1.5)
ax.plot(k, -0.72 - 40 * k ** 2, color="black", lw=1.5)
ax.axhline(0, color="#e74c3c", ls="--", lw=1.0)
ax.annotate("E1,2 ≈ Δ ± 2γ1", xy=(0.01, 0.55), xytext=(0.005, 0.62),
            fontsize=10, arrowprops=dict(arrowstyle="->", lw=0.9))
ax.set_xlim(-0.05, 0.05); ax.set_ylim(-0.85, 0.95)
ax.set_xlabel("k∥ (Å⁻¹) a partir do eixo K–H")
ax.set_ylabel("E (eV)")
ax.set_title("(b) em K (kz = 0): bandas massivas", fontsize=11)
# (c) dispersion at H: almost linear (Dirac-like crossing)
ax = axes[2]
ax.plot(k, 6.5 * k, color="black", lw=1.5)
ax.plot(k, -6.5 * k, color="black", lw=1.5)
ax.axhline(0, color="#e74c3c", ls="--", lw=1.0)
ax.annotate("γ1λ → 0", xy=(0.005, -0.05), xytext=(0.012, -0.35),
            fontsize=10, arrowprops=dict(arrowstyle="->", lw=0.9))
ax.set_xlim(-0.05, 0.05); ax.set_ylim(-0.85, 0.95)
ax.set_xlabel("k∥ (Å⁻¹) a partir do eixo K–H")
ax.set_title("(c) em H (kz = π/c0): quase lineares", fontsize=11)
for ax in axes:
    ax.grid(True, alpha=0.25)
fig.tight_layout()
save(fig, 13)
