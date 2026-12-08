"""Shared drawing helpers for the dissertation figure scripts.

Every figura-NN.py imports apply_style/COLORS from common.style and
uses the helpers here.  ROOT is the repository root (parent of src/).
"""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Ellipse, Polygon, Circle
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
GOLD = "#eab308"
GOLD_DARK = "#b8860b"
LIGHT_BLUE = "#a8d0f0"
RESIST = "#9dc3e6"
SUBSTRATE = "#8a9a9b"
NAVY = "#2c3e50"
DARK = "#1f3864"

def out_path(n):
    return ROOT / "img" / f"figura-{n:02d}.png"

def save(fig, n):
    """Save figure n at dpi=200 to img/figura-NN.png."""
    p = out_path(n)
    p.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(p, dpi=200)
    plt.close(fig)
    print(f"img/figura-{n:02d}.png  {p.stat().st_size} bytes")

def new_ax(n, figsize, xlim, ylim):
    """Figure with no axes, title handled by caller, aspect from figsize."""
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_aspect("auto")
    ax.axis("off")
    return fig, ax

def box(ax, x, y, w, h, fc, ec="#2c3e50", lw=1.0, hatch=None, zorder=2):
    r = Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=lw,
                  hatch=hatch, zorder=zorder)
    ax.add_patch(r); return r

def rbox(ax, x, y, w, h, fc="white", ec="#595959", lw=1.2, zorder=2):
    r = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)
    ax.add_patch(r); return r

def arrow(ax, x1, y1, x2, y2, color="#c0392b", lw=1.2, style="-|>", ms=12, ls="-"):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms,
                        color=color, linewidth=lw, linestyle=ls, zorder=5)
    ax.add_patch(a); return a

def hexagon(ax, cx, cy, r, fc, ec=None, zorder=2):
    pts = [(cx + r*np.cos(np.pi/6 + k*np.pi/3), cy + r*np.sin(np.pi/6 + k*np.pi/3))
           for k in range(6)]
    p = Polygon(pts, closed=True, facecolor=fc, edgecolor=ec or fc, zorder=zorder)
    ax.add_patch(p); return p

def honeycomb(ax, x0, y0, cols, rows, r, fc, dx=None, dy=None, ec="white", lw=1.5):
    """Rows of pointy-top hexagons, offset every other row (as in Fig. 11/12).

    Spacing leaves a real gap between neighbours (dx ~ 1.9r, dy ~ 1.6r)
    and every hexagon is drawn with a white edge, so adjacent hexagons
    never merge into a solid block (the old defaults dx=1.75r, dy=1.5r
    with ec=fc tiled edge-to-edge with no visible seam).
    """
    dx = dx if dx is not None else 1.9*r
    dy = dy if dy is not None else 1.6*r
    for row in range(rows):
        for col in range(cols):
            cx = x0 + col*dx + (dx/2 if row % 2 else 0)
            cy = y0 + row*dy
            hexagon(ax, cx, cy, r, fc, ec=ec, zorder=2)
            # white seam drawn on top so neighbouring hexagons stay distinct
            pts = [(cx + r*np.cos(np.pi/6 + k*np.pi/3), cy + r*np.sin(np.pi/6 + k*np.pi/3))
                   for k in range(6)]
            ax.add_patch(Polygon(pts, closed=True, facecolor="none",
                                 edgecolor=ec, linewidth=lw, zorder=3))
