"""Figura 36 — Razão RA/RB entre os braços do "L" vs. campo magnético.

Source: PIERRE et al. (2026, p. 13), LNCMI Annual Report 2025 (CNRS),
reproduced in the dissertation (p. 52) with attribution; the
reproduction rights belong to the editor (LNCMI/CNRS).

IMPORTANT — the raw magnetotransport data were NOT available when
this script was written.  The curves plotted here come from
data/figura-36.csv, an APPROXIMATE digitisation: a smooth curve
through the anchor points of Tabela 4 (dissertation, p. 53) —
low-field ratio ≈ 1.16 for all temperatures (with a small dip at
B ≈ 0 and a bump peaking ~1.26 at ~20 T for 150 K), a smooth decline
from ~28 T to the minima near 55 T of 0.90 (4 K), 0.94 (10 K),
0.97 (15 K), 1.04 (50 K), 1.07 (80 K) and 1.11 (150 K), and then a
FLAT PLATEAU to 68 T with NO high-field recovery (4 K stays ~0.90,
150 K ~1.11) — plus a small illustrative SdH-like wiggle.  Do NOT
treat these curves as measured data.  To reproduce the real
published figure, replace data/figura-36.csv with values digitised
from the published figure (or with the raw LNCMI data);
this script will then plot them unchanged.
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
csv_path = ROOT / "data" / "figura-36.csv"
temps = [4, 10, 15, 50, 80, 150]
colors = ["black", "red", "limegreen", "blue", "cyan", "magenta"]
rows = [r for r in csv.DictReader((l for l in open(csv_path) if not l.startswith("#")))]
B = np.array([float(r["B_T"]) for r in rows])
curves = {T: np.array([float(r[f"RA_RB_{T}K"]) for r in rows]) for T in temps}
fig, ax = plt.subplots(figsize=(9.9, 8.26))
for T, c in zip(temps, colors):
    ax.plot(B, curves[T], color=c, lw=1.6, label=f"{T} K")
ax.axhline(1.16, color="black", ls="--", lw=1.2)
# solid arrow: field from which the ratio departs from the plateau (~28 T)
ax.annotate("", xy=(28, 1.13), xytext=(28, 1.01),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6))
# dashed arrow: minimum of the 4 K curve near 54 T
ax.annotate("", xy=(54, 0.90), xytext=(54, 0.80),
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.6, linestyle="--"))
ax.set_xlim(-10, 68); ax.set_ylim(0.8, 1.3)
ax.set_xlabel("B (T)", fontsize=16)
ax.set_ylabel("$R_A/R_B$", fontsize=16)
ax.legend(loc="center left", fontsize=14, frameon=True, framealpha=1.0)
ax.tick_params(labelsize=14)
fig.tight_layout()
save(fig, 36)
