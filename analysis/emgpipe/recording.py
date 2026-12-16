"""記録とファイル入出力。

1回の記録は1つの .npz に入れる。チャネルごとにサンプリング周波数が違ってもよいよう、
各チャネルを別の配列として持ち、チャネル情報は meta（JSON 文字列）に入れる。
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable

import numpy as np

from .sources import ChannelInfo, Source


@dataclass
class Recording:
    channels: list[ChannelInfo]
    data: dict[str, np.ndarray]
    task: str = ""
    meta: dict = field(default_factory=dict)

    def fs(self, name: str) -> float:
        return next(c.fs for c in self.channels if c.name == name)

    @property
    def emg_names(self) -> list[str]:
        return [c.name for c in self.channels if c.type == "EMG"]

    def save(self, path: Path) -> Path:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        meta = {**self.meta, "task": self.task, "channels": [asdict(c) for c in self.channels]}
        np.savez_compressed(path, meta=json.dumps(meta, ensure_ascii=False), **self.data)
        return path

    @classmethod
    def load(cls, path: Path) -> "Recording":
        with np.load(path) as f:
            meta = json.loads(str(f["meta"]))
            chans = [ChannelInfo(**c) for c in meta.pop("channels")]
            data = {c.name: f[c.name] for c in chans}
        return cls(chans, data, meta.pop("task", ""), meta)


def record(source: Source, duration: float, task: str = "", progress: bool = True,
           on_update: Callable[[dict[str, list[np.ndarray]], float], None] | None = None) -> Recording:
    """duration 秒ぶん記録する。

    終了判定は壁時計ではなくサンプル数で行う（全 EMG チャネルが fs*duration に達するまで）。
    on_update(これまでのデータ, 経過秒) は約 0.1 秒ごとに呼ばれる（記録中の表示用）。

    筋電の時刻のずれ（12-03 にクリックの約 0.28 秒前に山が出た）を測るため、meta に次を残す（12-16）。どれも t0 からの秒：
      start_call_s     source.start() が返るまでにかかった時間
      first_data_s     最初のデータが届いた時刻。first_data_n はそのときのサンプル数（最初に見るチャネル）
      done_s           全チャネルが duration 秒ぶんそろった時刻。done_s - duration が、データが遅れて届いた分のめやす
    記録の開始が Δ 秒遅れていれば、first_data_s - first_data_n/fs と done_s - duration がどちらも約 Δ になるはず。
    """
    names = [c.name for c in source.channels]
    buf: dict[str, list[np.ndarray]] = {n: [] for n in names}
    got = dict.fromkeys(names, 0)
    target = {c.name: int(round(c.fs * duration)) for c in source.channels}
    watch = [c.name for c in source.emg_channels] or names

    started = datetime.now().isoformat(timespec="seconds")
    t_call = time.perf_counter()
    source.start(task)
    t0 = time.perf_counter()
    t0_wall = time.time()
    last_print = -1
    last_update = 0.0
    first_data_s, first_data_n, done_s = None, 0, None
    try:
        while any(got[n] < target[n] for n in watch):
            for name, x in source.read().items():
                if name in buf and x.size:
                    if first_data_s is None and name == watch[0]:
                        first_data_s, first_data_n = time.perf_counter() - t0, int(x.size)
                    buf[name].append(x)
                    got[name] += x.size
            now = time.perf_counter() - t0
            if on_update and now - last_update >= 0.1:
                last_update = now
                on_update(buf, now)
            if progress:
                sec = int(time.perf_counter() - t0)
                if sec != last_print:
                    last_print = sec
                    print(f"\r  記録中 {sec:>3d} / {duration:.0f} s", end="", flush=True)
            if time.perf_counter() - t0 > duration + 10:
                raise TimeoutError("データが届きません。センサの電源と接続を確認してください。")
        done_s = time.perf_counter() - t0
    finally:
        source.stop()
        if progress:
            print()

    data = {n: (np.concatenate(buf[n]) if buf[n] else np.zeros(0))[:target[n]] for n in names}
    return Recording(list(source.channels), data, task,
                     {"started": started, "duration_s": duration, "source": type(source).__name__,
                      # マウス（events）と合わせるための開始時刻。最初のサンプルの時刻とみなす（実機の遅れは未確認）
                      "clock": "time.perf_counter", "t0_perf_counter": t0, "t0_unix": t0_wall,
                      "start_call_s": t0 - t_call, "first_data_s": first_data_s, "first_data_n": first_data_n,
                      "done_s": done_s})
