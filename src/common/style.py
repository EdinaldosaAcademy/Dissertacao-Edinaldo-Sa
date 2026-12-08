"""Shared style for all dissertation figures.

Every figure script imports this module so all figures share the same
fonts, colors and sizes. Change the style here, and every figure changes.
"""
import matplotlib.pyplot as plt

COLORS = {
    "navy": "#1f3864",
    "blue": "#2e75b6",
    "light_blue": "#9dc3e6",
    "orange": "#ed7d31",
    "gray": "#595959",
}

def apply_style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.labelsize": 11,
        "axes.edgecolor": COLORS["navy"],
        "axes.linewidth": 1.0,
    })
