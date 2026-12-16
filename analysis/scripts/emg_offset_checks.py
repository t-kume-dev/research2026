"""12-03 のデータで、筋電の時刻のずれの手がかりを見る（12-17 の報告）。analysis/ で: python scripts/emg_offset_checks.py [図の出力フォルダ]

1. プレイの前半と後半で、クリック前の山の位置が変わるか（変われば標本化周波数のずれ、変わらなければ一定のずれか本物の筋電）。
2. クリック 1 回ずつの山の位置（クリックの 0.45〜0.1 秒前で最大の位置、10 ms の移動平均）の分布。
出力フォルダを渡すと、報告の図（山の位置の分布、文献の時間との比較）を書き出す。
部位の確認（合図に合わせて動く記録）で合図からの立ち上がりも見ようとしたが、12-03 はほとんどのセンサーが反応しておらず使えなかった。
"""
import json, sys
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Meiryo'
sys.path.insert(0, '.')
from emgpipe.processing import bandpass, moving_mean
D = '../data/raw/2026-12-03/'


def env(x, fs):
    r = moving_mean(np.abs(bandpass(x, fs)), fs, 0.02)
    return r, (np.arange(r.size) + 0.5 * round(0.02 * fs)) / fs


# 1. 前半と後半
lags = np.arange(-0.6, 0.601, 0.002)
print('1. クリック前の山（S1）の位置：前半 / 後半')
for k in range(1, 6):
    d = np.load(f'{D}kovaaks_{k:02d}.npz'); meta = json.loads(str(d['meta']))
    fs = meta['channels'][0]['fs']; off = meta['mouse_offset_s']
    e = pd.read_csv(f'{D}kovaaks_{k:02d}.csv'); t = e.t_s + off
    clicks = t[e.button == 'L_down'].values; a, b = clicks[0], clicks[-1]
    inside = np.array([c for c in clicks if a + 0.6 < c < b - 0.6])
    r, tr = env(d['S1_EMG1'], fs); base = np.median(r[(tr > a) & (tr < b)])
    out = []
    for part in (inside[: len(inside) // 2], inside[len(inside) // 2:]):
        M = np.mean([np.interp(c + lags, tr, r) / base for c in part], 0)
        win = (lags > -0.45) & (lags < -0.1)
        out.append((part.mean(), lags[win][M[win].argmax()] * 1000, M[win].max()))
    print(f'  {k} 回目  前半（平均 {out[0][0]:4.1f} s）{out[0][1]:+5.0f} ms {out[0][2]:.2f} 倍   '
          f'後半（平均 {out[1][0]:4.1f} s）{out[1][1]:+5.0f} ms {out[1][2]:.2f} 倍')

# 2. クリック 1 回ずつ
print('\n2. クリック 1 回ずつの山の位置（S1）')
lg = np.arange(-0.45, -0.0999, 0.001); per_run = []
for k in range(1, 6):
    d = np.load(f'{D}kovaaks_{k:02d}.npz'); meta = json.loads(str(d['meta'])); fs = meta['channels'][0]['fs']
    e = pd.read_csv(f'{D}kovaaks_{k:02d}.csv'); t = e.t_s + meta['mouse_offset_s']
    clicks = t[e.button == 'L_down'].values; a, b = clicks[0], clicks[-1]
    inside = np.array([c for c in clicks if a + 0.6 < c < b - 0.6])
    r = moving_mean(np.abs(bandpass(d['S1_EMG1'], fs)), fs, 0.01); tr = (np.arange(r.size) + 0.5 * round(0.01 * fs)) / fs
    pk = np.array([lg[np.interp(c + lg, tr, r).argmax()] * 1000 for c in inside]); per_run.append(pk)
    q = np.percentile(pk, [25, 50, 75])
    print(f'  {k} 回目 n={len(pk)}  中央値 {q[1]:+.0f} ms  半分が {q[0]:+.0f}〜{q[2]:+.0f}  '
          f'-300〜-250 に {np.mean((pk > -300) & (pk <= -250)) * 100:.0f} %  時間との相関 r={np.corrcoef(inside, pk)[0, 1]:+.2f}')
P = np.concatenate(per_run); q = np.percentile(P, [25, 50, 75])
print(f'  全体 n={len(P)}  中央値 {q[1]:+.0f} ms  半分が {q[0]:+.0f}〜{q[2]:+.0f}  -300〜-250 に {np.mean((P > -300) & (P <= -250)) * 100:.0f} %')

if len(sys.argv) > 1:
    OUT = sys.argv[1]
    INK, GRAY, RULE, ORANGE = '#1A1A1A', '#6B6B6B', '#C8C8C8', '#E07B1A'
    # 山の位置の分布
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.hist(P, bins=np.arange(-450, -99, 10), color=ORANGE, edgecolor='white')
    ax.axvspan(-300, -250, color=ORANGE, alpha=0.12, lw=0)
    ax.set_xlim(-460, 0); ax.set_xlabel('クリックからの時間 [ms]', fontsize=13); ax.set_ylabel('クリックの回数', fontsize=13)
    ax.text(-308, ax.get_ylim()[1] * 0.92, f'{np.mean((P > -300) & (P <= -250)) * 100:.0f} % が\nこの 50 ms に入る',
            ha='right', va='top', fontsize=12, color=INK)
    ax.axvline(0, color=GRAY, lw=1.2); ax.text(-6, ax.get_ylim()[1] * 0.5, 'クリック', rotation=90, ha='right', va='center', color=GRAY, fontsize=11)
    for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
    ax.tick_params(labelsize=11); fig.tight_layout(); fig.savefig(f'{OUT}/2026-12-17_peak_hist.png', dpi=200)
    # 文献の時間と今回の山
    rows = [('クリックの筋電\n（Chopra 2021）', -78, -32, -55, GRAY),
            ('手首を速く動かす前の\n腕の筋（Aoki 1991）', -60, -50, None, GRAY),
            ('指を持ち上げる伸筋\n（Dennerlein 1998）', -150, -80, None, GRAY),
            ('今回の山\n（12-03、390 回）', q[0], q[2], q[1], ORANGE)]
    fig, ax = plt.subplots(figsize=(8, 4.4))
    for i, (lab, lo, hi, mid, col) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.plot([lo, hi], [y, y], color=col, lw=10, solid_capstyle='butt')
        if mid is not None: ax.plot([mid], [y], 'o', color='white', ms=6, mec=col, mew=2)
        if lab.startswith('指を持ち上げる'):  # 山の始まりは図の範囲（-150 ms）より前で、分からない
            ax.plot([-215, lo], [y, y], color=col, lw=10, alpha=0.35, solid_capstyle='butt')
            ax.text(-218, y, '始まりは\nこれより前', ha='right', va='center', fontsize=10, color=GRAY)
        ax.text(-335, y, lab, ha='right', va='center', fontsize=12, color=INK)
    ax.axvline(0, color=GRAY, lw=1.2)
    ax.set_xlim(-330, 10); ax.set_ylim(-0.6, len(rows) - 0.4); ax.set_yticks([])
    ax.set_xlabel('クリック（または動き出し）からの時間 [ms]', fontsize=13)
    for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
    ax.tick_params(labelsize=11); fig.subplots_adjust(left=0.27, right=0.97, bottom=0.16, top=0.96)
    fig.savefig(f'{OUT}/2026-12-17_timeline.png', dpi=200)
    print('図を書き出した:', OUT)
