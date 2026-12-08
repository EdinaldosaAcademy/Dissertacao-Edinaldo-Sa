"""Figura 37 — Desvio máximo estimado δ = 1 − Γmin vs. temperatura.

δ is read graphically from the published figure (PIERRE et al. 2026,
p. 13); the values in data/figura-37.csv are APPROXIMATE, derived
from Tabela 4 (dissertation, p. 53): Γmin = (minimum ratio)/1.16,
so δ = 1 − Γmin.  The reading error of a few percent was not
propagated as error bars (dissertation, p. 55).  To make this figure
exact, replace data/figura-37.csv with a fresh graphical reading;
this script plots whatever is in the CSV unchanged.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import csv
import numpy as np
import matplotlib.pyplot as plt
from common.style import apply_style
from common.helpers import ROOT, save

apply_style()
csv_path = ROOT / "data" / "figura-37.csv"
rows = [r for r in csv.DictReader((l for l in open(csv_path) if not l.startswith("#")))]
T = np.array([float(r["T_K"]) for r in rows])
delta = np.array([float(r["delta_pct"]) for r in rows])
half_4K = delta[0] / 2
fig, ax = plt.subplots(figsize=(8.78, 5.59))
ax.plot(T, delta, "o-", color="#1f3864", lw=1.8, ms=7, mfc="white", mew=1.6,
        label="δ = 1 − Γmin (leitura gráfica)")
ax.axhline(half_4K, color="gray", ls=":", lw=1.4, label="metade do valor a 4 K")
ax.set_xlim(0, 160); ax.set_ylim(0, 25)
ax.set_xlabel("Temperatura (K)")
ax.set_ylabel("δ (%)")
ax.legend(loc="upper right", fontsize=10)
ax.grid(True, alpha=0.3)
fig.tight_layout()
save(fig, 37)
