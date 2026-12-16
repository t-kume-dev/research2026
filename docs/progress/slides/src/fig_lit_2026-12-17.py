"""12-17 のスライドの文献ページ用のイメージ図（論文の図ではない）。

    python docs/progress/slides/src/fig_lit_2026-12-17.py

docs/progress/img/2026-12-17_lit_*.png に書き出す。波形は説明のための形で、論文のデータではない。
"""
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Ellipse
plt.rcParams['font.family'] = 'Meiryo'
INK, GRAY, RULE, BLUE, ORANGE, PALE = '#1A1A1A', '#6B6B6B', '#C8C8C8', '#1F6FB4', '#E07B1A', '#F4F4F4'
IMG = Path(__file__).resolve().parents[2] / 'img'
FS = 17


def burst(t, t0, t1, amp=1.0, seed=0):
    """t0〜t1 に山がある、筋電っぽい包絡線（説明用）。"""
    rng = np.random.default_rng(seed)
    env = 0.08 + amp * np.clip(np.sin(np.pi * (t - t0) / (t1 - t0)), 0, None) * ((t > t0) & (t < t1))
    return env + 0.03 * rng.standard_normal(t.size)


def note(ax, x=None, y=None):
    """図の右下に「イメージ図」と入れる（ax の位置によらず、図全体の右下）。"""
    ax.figure.text(0.99, 0.01, 'イメージ図（論文の図ではない）', ha='right', va='bottom', fontsize=12, color=GRAY)


def save(fig, name):
    fig.savefig(IMG / f'2026-12-17_lit_{name}.png', dpi=200); plt.close(fig); print('saved', name)


# 1. Chopra 2021：筋電で、ボタンより先にクリックを見分ける
fig = plt.figure(figsize=(8, 5.4))
ax = fig.add_axes([0, 0.52, 1, 0.48]); ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.axis('off')
ax.add_patch(FancyBboxPatch((0.6, 1.3), 4.6, 1.1, boxstyle='round,pad=0,rounding_size=0.5', fc=PALE, ec=GRAY, lw=1.5))
ax.text(1.0, 0.95, '前腕', fontsize=FS, color=GRAY)
ax.add_patch(Rectangle((2.3, 2.4), 0.9, 0.35, fc=BLUE, ec=BLUE))
ax.text(2.75, 2.95, '筋電センサー', ha='center', fontsize=FS, color=BLUE)
ax.add_patch(Ellipse((6.6, 1.85), 2.6, 1.6, fc='white', ec=INK, lw=2))
ax.plot([5.9, 7.3], [1.95, 1.95], color=INK, lw=1.2); ax.plot([6.6, 6.6], [1.95, 2.65], color=INK, lw=1.2)
ax.text(6.6, 0.55, 'マウス', ha='center', fontsize=FS, color=INK)
ax.add_patch(FancyBboxPatch((5.0, 1.55), 1.0, 0.65, boxstyle='round,pad=0,rounding_size=0.3', fc=PALE, ec=GRAY, lw=1.5))
ax.text(9.6, 2.0, '20 人', ha='right', fontsize=FS, color=INK)
ax2 = fig.add_axes([0.08, 0.16, 0.88, 0.34])
t = np.linspace(-200, 60, 600)
ax2.plot(t, burst(t, -110, 40, 1.0, 1) + 1.3, color=BLUE, lw=2)
ax2.step([-200, 0, 60], [0.2, 0.2, 0.8], where='post', color=INK, lw=2.5)
ax2.text(-195, 1.75, '前腕の筋電', fontsize=FS - 1, color=BLUE); ax2.text(-195, 0.33, 'マウスのボタン', fontsize=FS - 1, color=INK)
ax2.axvline(-45, color=ORANGE, lw=2, ls='--'); ax2.axvline(0, color=INK, lw=1.2)
ax2.text(-48, 2.95, '筋電で「クリック」と判定', ha='right', va='top', fontsize=FS - 1, color=ORANGE, fontweight='bold')
ax2.text(4, 0.95, 'カチッ', fontsize=FS - 1, color=INK)
ax2.annotate('', xy=(-45, -0.05), xytext=(0, -0.05), arrowprops=dict(arrowstyle='<->', color=ORANGE, lw=2))
ax2.text(-50, -0.05, '約 45 ms 早い', ha='right', va='center', fontsize=FS - 1, color=ORANGE, fontweight='bold')
ax2.set_xlim(-200, 60); ax2.set_ylim(-0.4, 3.0); ax2.set_yticks([])
ax2.set_xlabel('ボタンが押された時刻からの時間 [ms]', fontsize=FS - 3)
for sp in ('top', 'right', 'left'): ax2.spines[sp].set_visible(False)
note(ax2, 1.0, -0.62)
save(fig, 'chopra')

# 2. レビュー：指や手首を動かす前に、まわりの筋が先に働く
fig, ax = plt.subplots(figsize=(8, 5.4))
t = np.linspace(-150, 100, 600)
ax.plot(t, burst(t, -60, 60, 0.9, 2) + 1.4, color=BLUE, lw=2.2)
ax.plot(t, burst(t, 0, 90, 1.1, 3), color=INK, lw=2.2)
ax.text(-148, 2.5, '手首・腕・肩の筋（準備）', fontsize=FS, color=BLUE, fontweight='bold')
ax.text(-148, 1.05, '指（手首）を動かす筋', fontsize=FS, color=INK, fontweight='bold')
ax.axvline(0, color=GRAY, lw=1.2)
ax.text(3, -0.45, '指が動き出す', fontsize=FS - 1, color=GRAY, va='top')
ax.annotate('', xy=(-60, 2.85), xytext=(0, 2.85), arrowprops=dict(arrowstyle='<->', color=ORANGE, lw=2))
ax.text(-30, 3.0, '約 50〜60 ms 先に', ha='center', va='bottom', fontsize=FS, color=ORANGE, fontweight='bold')
ax.set_xlim(-150, 100); ax.set_ylim(-0.8, 3.5); ax.set_yticks([])
ax.set_xlabel('動き出しからの時間 [ms]', fontsize=FS - 2)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
note(ax, 1.0, -0.2); fig.tight_layout()
save(fig, 'apa')

# 3. Forman 2020：押されると分かっていると、前もって筋が働く
fig = plt.figure(figsize=(8, 5.4))
ax = fig.add_axes([0, 0.62, 1, 0.38]); ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis('off')
ax.add_patch(FancyBboxPatch((0.6, 1.0), 3.8, 0.9, boxstyle='round,pad=0,rounding_size=0.4', fc=PALE, ec=GRAY, lw=1.5))
ax.add_patch(FancyBboxPatch((4.4, 0.85), 1.2, 1.2, boxstyle='round,pad=0,rounding_size=0.4', fc=PALE, ec=GRAY, lw=1.5))
ax.add_patch(Rectangle((5.6, 1.25), 1.6, 0.4, fc=GRAY, ec=GRAY))
ax.add_patch(FancyBboxPatch((7.2, 0.6), 2.0, 1.7, boxstyle='round,pad=0,rounding_size=0.2', fc='white', ec=INK, lw=2))
ax.text(8.2, 1.45, 'ロボット', ha='center', va='center', fontsize=FS, color=INK)
ax.text(2.5, 0.6, '前腕', ha='center', fontsize=FS, color=GRAY)
ax.annotate('', xy=(5.0, 2.75), xytext=(6.4, 2.75), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=3, mutation_scale=22))
ax.text(6.55, 2.75, '急に押す', va='center', fontsize=FS, color=ORANGE, fontweight='bold')
ax.text(9.6, 2.75, '12 人', ha='right', va='center', fontsize=FS, color=INK)
ax2 = fig.add_axes([0.08, 0.17, 0.88, 0.42])
t = np.linspace(-400, 150, 700)
known = 0.25 + 0.7 / (1 + np.exp(-(t + 180) / 25)) + 0.04 * np.random.default_rng(4).standard_normal(t.size)
unknown = 0.25 + 0.04 * np.random.default_rng(5).standard_normal(t.size)
unknown[t > 30] += 0.9 * np.exp(-(t[t > 30] - 30) / 80)
ax2.axvspan(-200, -100, color=ORANGE, alpha=0.12, lw=0)
ax2.plot(t, known + 1.2, color=BLUE, lw=2.2); ax2.plot(t, unknown, color=GRAY, lw=2.2)
ax2.text(-395, 1.82, '押されると知っている', fontsize=FS - 1, color=BLUE, fontweight='bold')
ax2.text(-395, 0.55, '知らない', fontsize=FS - 1, color=GRAY, fontweight='bold')
ax2.axvline(0, color=INK, lw=1.2); ax2.text(5, 2.58, '押される', fontsize=FS - 1, color=INK, va='top')
ax2.text(-150, 2.58, '0.2〜0.1 秒前', ha='center', va='top', fontsize=FS - 2, color=ORANGE)
ax2.set_xlim(-400, 150); ax2.set_ylim(-0.1, 2.6); ax2.set_yticks([])
ax2.set_xlabel('押された時刻からの時間 [ms]', fontsize=FS - 3)
for sp in ('top', 'right', 'left'): ax2.spines[sp].set_visible(False)
note(ax2, 1.0, -0.42)
save(fig, 'forman')

# 4. Dennerlein 1998：持ち上げる → 押し下げる → 離す
fig = plt.figure(figsize=(8, 5.4))
ax = fig.add_axes([0, 0.45, 1, 0.55]); ax.set_xlim(0, 12); ax.set_ylim(0, 4.4); ax.axis('off')
steps = [('① 持ち上げる', '伸筋', 0.9, BLUE), ('② 押し下げる', '屈筋', -0.35, INK), ('③ 離す', '伸筋', 0.45, BLUE)]
for k, (lab, mus, tip, col) in enumerate(steps):
    x0 = 0.6 + k * 3.9
    ax.add_patch(Rectangle((x0 + 1.3, 0.6), 1.6, 0.45, fc=PALE, ec=GRAY, lw=1.5))   # キー
    ax.add_patch(FancyBboxPatch((x0, 2.0), 1.2, 0.8, boxstyle='round,pad=0,rounding_size=0.3', fc=PALE, ec=GRAY, lw=1.5))  # 手
    knuckle = (x0 + 1.2, 2.4); tipxy = (x0 + 2.1, 1.05 + tip + (0.0 if k != 1 else 0.0))
    mid = (x0 + 1.75, 2.1 + tip * 0.4)
    ax.plot([knuckle[0], mid[0], tipxy[0]], [knuckle[1], mid[1], tipxy[1]], color=INK, lw=8, solid_capstyle='round')
    dy = 0.55 if k != 1 else -0.55
    ax.annotate('', xy=(tipxy[0] + 0.55, tipxy[1] + dy), xytext=(tipxy[0] + 0.55, tipxy[1]),
                arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.5, mutation_scale=18))
    ax.text(x0 + 1.5, 3.75, lab, ha='center', fontsize=FS, color=INK, fontweight='bold')
    ax.text(x0 + 1.5, 0.05, mus, ha='center', fontsize=FS, color=col, fontweight='bold')
ax2 = fig.add_axes([0.08, 0.15, 0.88, 0.28])
t = np.linspace(0, 300, 600)
ax2.plot(t, burst(t, 20, 80, 0.9, 6) + burst(t, 200, 260, 0.7, 7) - 0.08 + 1.2, color=BLUE, lw=2)
ax2.plot(t, burst(t, 90, 170, 1.0, 8), color=INK, lw=2)
ax2.text(-5, 1.55, '伸筋', ha='right', va='center', fontsize=FS - 1, color=BLUE, fontweight='bold')
ax2.text(-5, 0.35, '屈筋', ha='right', va='center', fontsize=FS - 1, color=INK, fontweight='bold')
ax2.set_xlim(0, 300); ax2.set_ylim(-0.1, 2.3); ax2.set_yticks([]); ax2.set_xticks([])
ax2.set_xlabel('時間 →（1 回のキー）', fontsize=FS - 3)
for sp in ('top', 'right', 'left'): ax2.spines[sp].set_visible(False)
note(ax2, 1.0, -0.6)
save(fig, 'dennerlein')
