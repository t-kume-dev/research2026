"""Gribble ほか 2003 の課題のイメージ図（論文の図ではない）。12-17 のスライド 6 枚目。

    python docs/progress/slides/src/fig_gribble_task.py
"""
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
plt.rcParams['font.family'] = 'Meiryo'
INK, GRAY, RULE, BLUE, ORANGE = '#1A1A1A', '#6B6B6B', '#C8C8C8', '#1F6FB4', '#E07B1A'
OUT = Path(__file__).resolve().parents[2] / 'img' / '2026-12-17_gribble_task.png'

fig, ax = plt.subplots(figsize=(8, 5.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 6.8); ax.set_aspect('equal'); ax.axis('off')
# 机
ax.add_patch(FancyBboxPatch((0.4, 0.3), 9.2, 6.1, boxstyle='round,pad=0,rounding_size=0.25', fc='#F4F4F4', ec=RULE, lw=1.5))
ax.text(9.4, 0.5, '机（上から見た図）', ha='right', va='bottom', fontsize=15, color=GRAY)
# 体
ax.add_patch(FancyBboxPatch((1.0, -0.6), 3.4, 1.2, boxstyle='round,pad=0,rounding_size=0.5', fc='white', ec=GRAY, lw=1.5))
ax.add_patch(Circle((2.7, 0.0), 0.55, fc='white', ec=GRAY, lw=1.5))
# 腕：肩 → 肘 → 手
sh, el, hd = (3.9, 0.5), (5.2, 2.0), (5.0, 3.5)
for a, b in [(sh, el), (el, hd)]:
    ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=9, solid_capstyle='round', zorder=3)
for p_, lab, dx, dy in [(sh, '肩', 0.3, 0.45), (el, '肘', 0.35, -0.05)]:
    ax.add_patch(Circle(p_, 0.16, fc='white', ec=INK, lw=2, zorder=4))
    ax.text(p_[0] + dx, p_[1] + dy, lab, fontsize=18, color=INK, va='center')
ax.add_patch(Circle(hd, 0.2, fc=INK, ec=INK, zorder=4))
ax.text(hd[0] - 0.35, hd[1] - 0.05, 'スタート', fontsize=17, color=INK, ha='right', va='center')
# 的（大きさがばらばら）
targets = [((3.0, 5.6), 0.55, '大きい的'), ((5.3, 5.8), 0.28, ''), ((7.4, 5.5), 0.12, '小さい的')]
for (x, y), r, lab in targets:
    ax.add_patch(Circle((x, y), r, fc='white', ec=BLUE, lw=2.5, zorder=2))
    if lab == '大きい的':
        ax.text(x, y - r - 0.12, lab, ha='center', va='top', fontsize=17, color=BLUE)
    elif lab:
        ax.text(x + r + 0.2, y + 0.05, lab, ha='left', va='center', fontsize=17, color=BLUE)
# 動き
ax.add_patch(FancyArrowPatch(hd, (7.3, 5.4), arrowstyle='-|>', mutation_scale=22, color=ORANGE, lw=3,
                             connectionstyle='arc3,rad=-0.15', zorder=5))
ax.text(7.0, 4.2, '腕を動かして\n的を指す', fontsize=18, color=ORANGE, ha='left', va='center', fontweight='bold')
ax.text(5.0, 6.6, '毎回、どれか 1 つの的がランダムに出る', ha='center', va='bottom', fontsize=17, color=INK)
ax.text(0.6, 2.4, '筋電：肩と肘の 7 筋\n（曲げる筋と伸ばす筋）', fontsize=17, color=INK, va='center')
ax.text(9.6, -0.55, 'イメージ図（論文の図ではない）', ha='right', va='bottom', fontsize=14, color=GRAY)
ax.set_ylim(-0.7, 7.0)
fig.tight_layout(); fig.savefig(OUT, dpi=200); print('saved', OUT)
