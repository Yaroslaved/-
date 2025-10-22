import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Use a font that supports Cyrillic
plt.rcParams['font.family'] = 'DejaVu Sans'

# Constraints (as functions of x2)
# C1: x1 - 3 x2 <= 0  => x1 <= 3 x2
# C2: x1 + x2 <= 7    => x1 <= 7 - x2
# C3: x1 + 2 x2 >= 3  => x1 >= 3 - 2 x2
# C4: 2 x2 <= 9       => x2 <= 4.5

XMIN, XMAX = -10.0, 15.0
YMIN, YMAX = -1.0, 5.0

y = np.linspace(YMIN, YMAX, 400)

c1 = 3.0 * y
c2 = 7.0 - y
c3 = 3.0 - 2.0 * y

# Feasible polygon vertices (derived analytically)
# P1 = L1 ∩ L3: x2=0.6, x1=1.8
# P2 = L1 ∩ L2: x2=1.75, x1=5.25
# P3 = L2 ∩ L4: x2=4.5, x1=2.5
# P4 = L3 ∩ L4: x2=4.5, x1=-6
P1 = (1.8, 0.6)
P2 = (5.25, 1.75)
P3 = (2.5, 4.5)
P4 = (-6.0, 4.5)
feasible_vertices = [P4, P3, P2, P1]

# Objective: Z = 5 x1 + 3 x2 -> max
Z_star = 31.5  # at (5.25, 1.75)


def setup_axes(ax, title):
    ax.set_xlim(XMIN, XMAX)
    ax.set_ylim(YMIN, YMAX)
    ax.set_xlabel('x1')
    ax.set_ylabel('x2')
    ax.set_title(title)
    ax.grid(True, alpha=0.3)


def plot_boundaries(ax):
    # Plot boundary lines with labels
    ax.plot(c1, y, 'C0', lw=2, label='x1 = 3 x2')
    ax.plot(c2, y, 'C1', lw=2, label='x1 + x2 = 7')
    ax.plot(c3, y, 'C2', lw=2, label='x1 + 2 x2 = 3')
    ax.axhline(4.5, color='C3', lw=2, label='x2 = 4.5')
    ax.legend(loc='lower right', fontsize=9)


def shade_half_planes(ax):
    # C1: x1 <= 3 x2
    ax.fill_betweenx(y, XMIN, np.minimum(c1, XMAX), color='C0', alpha=0.08)
    # C2: x1 <= 7 - x2
    ax.fill_betweenx(y, XMIN, np.minimum(c2, XMAX), color='C1', alpha=0.08)
    # C3: x1 >= 3 - 2 x2
    ax.fill_betweenx(y, np.maximum(c3, XMIN), XMAX, color='C2', alpha=0.08)
    # C4: x2 <= 4.5
    ax.fill_between([YMIN, 4.5], XMIN, XMAX, color='C3', alpha=0.08)


def annotate_vertices(ax):
    for (x, yv) in feasible_vertices:
        ax.plot(x, yv, 'ko')
        ax.annotate(f'({x:.2f}, {yv:.2f})', (x, yv), textcoords='offset points', xytext=(6, 6), fontsize=9)


def draw_iso_profit(ax, Z, color='k', label='Iso-profit'):
    # 5 x1 + 3 x2 = Z => x1 = (Z - 3 x2)/5
    yy = np.linspace(YMIN, YMAX, 200)
    xx = (Z - 3.0 * yy) / 5.0
    ax.plot(xx, yy, color=color, lw=2, ls='--', label=label)


def draw_feasible_region(ax):
    poly = Polygon(feasible_vertices, closed=True, facecolor='tab:purple', alpha=0.15, edgecolor='tab:purple', lw=2)
    ax.add_patch(poly)


def figure_feasible():
    fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
    setup_axes(ax, 'Графический метод: допустимая область и оптимум')
    plot_boundaries(ax)
    shade_half_planes(ax)
    draw_feasible_region(ax)
    annotate_vertices(ax)

    # Optimal point and iso-profit
    x_opt, y_opt = P2
    ax.plot(x_opt, y_opt, 'r*', ms=14, label='Оптимум')
    draw_iso_profit(ax, Z_star, color='k', label='5x1 + 3x2 = 31.5')

    # Direction of increase: gradient (5, 3)
    ax.arrow(x_opt, y_opt, 1.0, 0.6, head_width=0.15, head_length=0.3, fc='r', ec='r', length_includes_head=True)

    ax.legend(loc='upper left', fontsize=9)
    fig.tight_layout()
    fig.savefig('/workspace/cyt/picture/lp_30_feasible.png')
    plt.close(fig)


def figure_steps():
    fig, axes = plt.subplots(2, 3, figsize=(11, 7), dpi=150)
    axes = axes.ravel()

    # C1
    setup_axes(axes[0], 'C1: x1 - 3x2 ≤ 0')
    axes[0].plot(c1, y, 'C0', lw=2)
    axes[0].fill_betweenx(y, XMIN, np.minimum(c1, XMAX), color='C0', alpha=0.12)

    # C2
    setup_axes(axes[1], 'C2: x1 + x2 ≤ 7')
    axes[1].plot(c2, y, 'C1', lw=2)
    axes[1].fill_betweenx(y, XMIN, np.minimum(c2, XMAX), color='C1', alpha=0.12)

    # C3
    setup_axes(axes[2], 'C3: x1 + 2x2 ≥ 3')
    axes[2].plot(c3, y, 'C2', lw=2)
    axes[2].fill_betweenx(y, np.maximum(c3, XMIN), XMAX, color='C2', alpha=0.12)

    # C4
    setup_axes(axes[3], 'C4: 2x2 ≤ 9 (x2 ≤ 4.5)')
    axes[3].axhline(4.5, color='C3', lw=2)
    axes[3].fill_between([YMIN, 4.5], XMIN, XMAX, color='C3', alpha=0.12)

    # Combined region
    setup_axes(axes[4], 'Пересечение всех условий')
    plot_boundaries(axes[4])
    shade_half_planes(axes[4])
    draw_feasible_region(axes[4])
    annotate_vertices(axes[4])
    axes[4].plot(P2[0], P2[1], 'r*', ms=14)
    draw_iso_profit(axes[4], Z_star)

    # Hide the last empty subplot if needed
    axes[5].axis('off')

    fig.tight_layout()
    fig.savefig('/workspace/cyt/picture/lp_30_steps.png')
    plt.close(fig)


if __name__ == '__main__':
    figure_feasible()
    figure_steps()
