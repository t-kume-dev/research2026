"""クリックを 0 とした筋電の平均（12-03 の報告の図）。analysis/ で: python scripts/click_emg.py <出力フォルダ>"""
import numpy as np, pandas as pd, json, sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Meiryo'
sys.path.insert(0, '.')
from emgpipe.processing import bandpass, moving_mean
D = '../data/raw/2026-12-03/'; OUT = sys.argv[1]
CH = ['S1_EMG1', 'S2_EMG1']
lags = np.arange(-0.6, 0.601, 0.002)
st = {c: [] for c in CH}; ctrl = {c: [] for c in CH}; spd = []
rng = np.random.default_rng(1)
for k in range(1, 6):
    d = np.load(f'{D}kovaaks_{k:02d}.npz'); meta = json.loads(str(d['meta']))
    fs = meta['channels'][0]['fs']; off = meta['mouse_offset_s']
    e = pd.read_csv(f'{D}kovaaks_{k:02d}.csv'); e['t'] = e.t_s + off
    clicks = e.t[e.button == 'L_down'].values; a, b = clicks[0], clicks[-1]
    inside = [c for c in clicks if a + 0.6 < c < b - 0.6]
    rnd = rng.uniform(a + 0.6, b - 0.6, len(inside) * 5)
    n = d['S1_EMG1'].size; t = np.arange(n) / fs
    edges = np.arange(0, n / fs, 0.002)
    sp, _ = np.histogram(e.t, bins=edges, weights=np.hypot(e.dx, e.dy)); sp = np.convolve(sp / 0.002, np.ones(10) / 10, 'same')
    spd += [np.interp(c + lags, edges[:-1], sp) for c in inside]
    for c in CH:
        r = moving_mean(np.abs(bandpass(d[c], fs)), fs, 0.02)
        tr = (np.arange(r.size) + 0.5 * round(0.02 * fs)) / fs
        base = np.median(r[(tr > a) & (tr < b)])
        st[c] += [np.interp(ci + lags, tr, r) / base for ci in inside]
        ctrl[c] += [np.interp(ci + lags, tr, r) / base for ci in rnd]
fig, axs = plt.subplots(3, 1, figsize=(7, 7), sharex=True)
S = np.array(spd); axs[0].plot(lags * 1000, S.mean(0), color='#6B6B6B'); axs[0].set_ylabel('マウスの速さ')
for i, c in enumerate(CH):
    A = np.array(st[c]); M = A.mean(0); se = A.std(0) / np.sqrt(len(A))
    C = np.array(ctrl[c]).mean(0)
    ax = axs[i + 1]; ax.fill_between(lags * 1000, M - 2 * se, M + 2 * se, color='#C8C8C8'); ax.plot(lags * 1000, M, color='#1A1A1A')
    ax.plot(lags * 1000, C, color='#6B6B6B', ls='--', lw=0.8); ax.set_ylabel(c[:2])
    print(c, 'n', len(A), 'peak %.2f at %+d ms; ctrl mean %.2f; mean in [-150,0] %.2f; [0,+300] %.2f; [-600,-300] %.2f' % (
        M.max(), lags[M.argmax()] * 1000, C.mean(), M[(lags > -0.15) & (lags <= 0)].mean(), M[(lags > 0) & (lags < 0.3)].mean(),
        M[lags < -0.3].mean()))
for ax in axs: ax.axvline(0, color='#E07B00', lw=0.8)
axs[-1].set_xlabel('左クリックからの時間 [ms]'); fig.tight_layout(); fig.savefig(OUT + '/eta_raw.png', dpi=110)
