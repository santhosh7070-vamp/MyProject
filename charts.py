import numpy as np
import matplotlib.pyplot as plt

from config import COLORS
from theme import get_theme


def macro_donut(macros: dict, calories: float):
    data = {k: v for k, v in macros.items() if v > 0}
    if not data:
        return None

    t = get_theme()

    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    fig.patch.set_alpha(0)
    ax.set_facecolor("none")

    names = list(data.keys())
    values = list(data.values())
    total = sum(values)

    wedges, _ = ax.pie(
        values,
        startangle=90,
        counterclock=False,
        colors=[COLORS[n] for n in names],
        wedgeprops=dict(width=0.38, edgecolor=t["chart_edge"], linewidth=3),
    )

    for wedge, name, val in zip(wedges, names, values):
        angle = np.deg2rad((wedge.theta2 + wedge.theta1) / 2)
        x, y = np.cos(angle), np.sin(angle)
        ax.annotate(
            f"{name}\n{val:.1f} g · {val / total * 100:.0f}%",
            xy=(x * 0.97, y * 0.97),
            xytext=(x * 1.28, y * 1.22),
            ha="left" if x >= 0 else "right",
            va="center",
            color=t["chart_text"],
            fontsize=10,
            fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=t["chart_line"], lw=1),
        )

    ax.text(0, 0.08, f"{calories:.0f}", ha="center", va="center",
            fontsize=28, fontweight="bold", color=t["chart_kcal"])
    ax.text(0, -0.17, "kcal", ha="center", va="center",
            fontsize=11, color=t["chart_sub"])
    ax.set_xlim(-1.9, 1.9)
    ax.set_ylim(-1.4, 1.4)
    ax.axis("equal")
    return fig