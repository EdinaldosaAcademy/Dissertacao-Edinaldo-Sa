"""Figura 58 — Ciclo de vida da amostra no Enneal LIMS.

Six states on the normal path, from Rascunho (Draft) to Arquivada
(Archived), and three exception states: Contaminada, Descartada and
Perdida (dissertation, p. 89).  Transitions are defined by the
laboratory's configurable workflow.  (Screenshot-style diagram
rebuilt as vector boxes; the original is a LIMS UI screenshot.)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import new_ax, rbox, save

apply_style()
fig, ax = new_ax(58, (12.83, 6.53), (0, 13), (0, 6.6))
ax.text(0.25, 6.25, "Ciclo de vida da amostra", fontsize=17, fontweight="bold", va="center")
ax.text(0.25, 5.8, "9 estados · transições definidas pelo workflow configurável do laboratório",
        fontsize=10, color="#595959", va="center")
# --- normal path
ax.text(0.25, 5.15, "PERCURSO NORMAL", fontsize=11, fontweight="bold", va="center")
normal = ["Rascunho", "Ativa", "Em preparação", "Em medição", "Medida", "Arquivada"]
w, h = 1.78, 1.15
for i, label in enumerate(normal):
    x = 0.25 + i * (w + 0.32)
    ec = "#2e75b6" if i == 0 else ("#1a9850" if i == len(normal) - 1 else "#595959")
    rbox(ax, x, 3.55, w, h, fc="white", ec=ec, lw=1.6)
    ax.text(x + w / 2, 4.12, label, ha="center", va="center", fontsize=11, fontweight="bold")
    if i < len(normal) - 1:
        ax.annotate("", xy=(x + w + 0.30, 4.12), xytext=(x + w + 0.02, 4.12),
                    arrowprops=dict(arrowstyle="-|>", color="#595959", lw=1.4))
ax.text(1.14, 4.82, "INICIAL", color="#2e75b6", fontsize=8, fontweight="bold", ha="center")
ax.text(11.65, 4.82, "TERMINAL", color="#1a9850", fontsize=8, fontweight="bold", ha="center")
# red separator + dashed arrow to the exception states
ax.plot([0.25, 12.75], [3.15, 3.15], color="#c0392b", lw=1.6)
ax.annotate("", xy=(7.6, 2.35), xytext=(7.6, 3.15),
            arrowprops=dict(arrowstyle="-|>", color="#c0392b", lw=1.8, linestyle="--"))
ax.text(7.85, 2.85, "alcançável a partir de qualquer\nestado do percurso normal",
        color="#c0392b", fontsize=10, va="center")
# --- exception states
ax.text(0.25, 1.55, "ESTADOS DE EXCEÇÃO", fontsize=11, fontweight="bold", va="center")
for i, label in enumerate(["Contaminada", "Descartada", "Perdida"]):
    x = 3.35 + i * (w + 0.55)
    rbox(ax, x, 0.35, w, h, fc="white", ec="#c0392b", lw=1.6)
    ax.text(x + w / 2, 0.92, label, ha="center", va="center", fontsize=11, fontweight="bold")
fig.tight_layout()
save(fig, 58)
