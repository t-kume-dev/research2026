# 引き継ぎメモ（2026-12-17 時点）

PC を移るときに、Git に入っていないものと、やりかけのことをまとめたもの。
状況が変わったら書き換え、不要になったら消す。

## 1. 新しい PC での準備

1. `git clone https://github.com/t-kume-dev/research2026`
2. 前の PC で作った `research2026_transfer_<日付>.zip` を、リポジトリの一番上で展開する（2 章）

   ```powershell
   tar -x -f <zip のパス>
   ```
3. `analysis/` で依存ライブラリを入れる（Windows では UTF-8 モードが必要）

   ```powershell
   $env:PYTHONUTF8 = "1"; pip install -r requirements.txt
   ```
4. Delsys の DLL を置く：[Example-Applications](https://github.com/delsys-inc/Example-Applications) の
   `Python/resources/` の中身を**全部** `analysis/resources/` に（約 13 MB。`.gitignore` 済み）
5. `.git/info/exclude` に `_local/` を 1 行足す
6. 確認：`analysis/` で `python -m unittest discover -s tests` が全部通る（12-17 時点で 17 件）。
   `python -m emgpipe --source sim --sim-channels 6 lab --session sim_test` で、疑似信号のまま窓が最後まで進む

## 2. Git に入っていないもの

zip（約 76 MB）に入れたもの：

| もの | 場所 | メモ |
| --- | --- | --- |
| 計測データ | `data/raw/2026-09-29/`・`10-06/`・`10-13/`・`10-20/` | 消えると戻せない。10-20 が最新（M1-4〜M1-6） |
| 論文 PDF | `literature/pdf/`（22 本）と `literature/pdf/lab-theses/`（先輩の修論 3 本） | 一覧は `literature/README.md`、読書メモは `literature/notes/`（Git 管理） |
| 12-03 以降の計測データ | `data/raw/` | 12-03 の KovaaK's 5 回（クリック前 0.28 秒の山の元データ）など |
| API のキーとライセンス | `analysis/DelsysAPI.key`、`analysis/DelsysAPI.lic` | 中身はチャットや Git に出さない。zip も人に渡さない |
| ローカルのメモ | `_local/` | `delsys_inquiry.md`（先生に渡し済み）、`discover_recording.md`（API 以前の手順）。どちらも不要なら消してよい |

zip に入れていないもの：

| もの | 場所 | 理由 |
| --- | --- | --- |
| Delsys の DLL | `analysis/resources/` | 1-4 のとおり取り直せる |
| 進捗スライドの PDF | `docs/progress/slides/pdf/` | スライドのスクリプトを実行すれば作り直せる |
| 修論の確認用 PDF | `docs/thesis/preview.pdf` | `python docs/thesis/preview.py` で作り直せる |
| OneNote の検証コード自動入力 | `~/Documents/develop/ms-otp/`（リポジトリの外） | 今の PC だけで使う。ほかの PC では検証コードを手で入れる。`pptx_kit.py` はフォルダがなければ何もしない |
| Claude にプッシュを許す設定 | `.claude/settings.local.json` | 必要なら新しい PC で作る（`Bash(git push)` を許可） |

- 09-29・10-06 は CSV から `.npz` を作り直せる（`import-csv` → `recalib` / `mvc-compare`）。zip には `.npz` も入っているので、そのままでも使える
- 基地局の USB は、ふだん研究室の PC に挿さっている。記録する PC に挿し替える

## 3. やりかけのこと

マイルストーンと内訳は `docs/milestones.md`。今は **M2：毎回取れる形になる（〜2027/1/14）**。
会話の流れと決めたことの理由は `docs/claude-notes/log.md` の 2026-12-17・12-16 の節。

### 次のチャットでやること：修論 1・2 章の仕上げ（12 月の ToDo）

本人の指示（12-17）：**赤字（`\kakunin{}`）を消していきつつ、論理の飛躍や足りない部分をなくしていく。**

- 下書き：`docs/thesis/`（Overleaf 用。`main.tex`・`chapters/ch1_intro.tex`・`chapters/ch2_related.tex`・`refs.tex`。コンパイラは LuaLaTeX）
- 確認用 PDF：`python docs/thesis/preview.py`（LaTeX なしで Edge で印刷。`--sort-refs` で参考文献を引用順に並べ替える）。
  直したら、PDF と Overleaf 用の zip（main.tex・refs.tex・chapters/）を本人に送る
- 仮題：「FPS のエイム練習における調子の悪い日の上肢筋活動 ―直近の自分を基準とした表面筋電 6 か所の日間比較―」
- 研究課題：同じ人の中で、調子の悪い日は良い日と比べて、6 か所の筋電のどこがどう違うのか（6 か所は場所を決め打ちしないため）
- 調子の定め方：スコアが直近の自分（例：直近 2 週間）より低い日を悪い日（上達の右肩上がりを差し引く）。主観の 1〜10 は、その日の KovaaK's を全部終えたあとに 1 回聞く
- 書き方の決まり（本人）
  - 見本は先輩の修論 3 本（`literature/pdf/lab-theses/`）。日本語、「，．」、1 章＝研究背景 → 研究目的・目標 → 本論文の構成、2 章＝分野ごとの節 → 残された課題と本研究の位置づけ、文献は引用順の番号
  - 1 章の参考文献はネットの調査や記事でもよい（背景として問題視できればよい）。2 章は論文
  - 文献はタイトル・年・著者（できるだけ全員）を必ず確かめて書く。読んだら `literature/README.md` の文献表に入れる
  - 題は短く汎用的にせず、やることに絞る
  - 2 章の図は論文の PDF から切り出して入れる。ただし今はまだやらない（予定場所は `\figplaceholder` で 6 つ取ってある）

残っている赤字（12-17 時点）：

| 場所 | 中身 | メモ |
| --- | --- | --- |
| `main.tex` | 氏名 | 本人に聞く |
| 1.2 目標 3 | 実験 1 の人数と来訪回数 | M4（2027/4）で決める。今は「仮」と書くか消すか本人と相談 |
| 1.3 本論文の構成 | 章立ては仮 | M6（2027/9）で決める |
| 2.4 | Comput Human Behav 2025（脳活動・視線のバイオフィードバック）と ACM 2023（EMS の射撃訓練）の書誌 | 確かめて入れるか、外す |

ほかに気になっているところ（論理の飛躍・足りない部分の候補）：

- 2 章に HCI 系（CHI・UIST など）の文献がない。`docs/novelty-analysis.md` では「HCI 側の調査が終わるまで新規性を確定させない」としていた
- 2.5 の「残された課題」3 つ目（上肢全体での比較）は根拠が弱い（「少ない」と言える調べ方をしていない）
- 1.1.3 から 1.2 へのつながり（筋電で成績以外の面が見える → だから日ごとの違いを筋電で見る）が十分か
- 1 章で「調子」の定義（スコアで決める）と、1.1.3 の「成績だけでは分からない調子」が矛盾して見えないか

### そのほか（研究）

| 状態 | やること | メモ |
| --- | --- | --- |
| 次に研究室で | 筋電とクリックのずれ（12-03 の 0.28 秒前の山）の原因を測る | 候補は A：記録開始の遅れ、B：指を持ち上げる動き、C：筋が動いてからパソコンがクリックと判定するまでの遅れ（記録プログラムの読み取りの遅れ）。記録に足した時刻（start_call_s・first_data_s）を見る、センサを指でたたくと同時にクリック、スマホのスロー撮影。Lopez 先生のコメントも「プログラムによる時刻のずれを確認」 |
| 次に研究室で | M2-3 の残り（画面録画、回ごとのスコアと %MVC の一覧）と M2-4「最初の本番」 | `visit` の最後の「今日の調子（1〜10）」の入力は足したが、実機では未確認 |
| 毎週木曜 | 進捗報告 | 提出は Google Classroom（クラス「Lopez lab 2nd semester 2026」の「<日付> progress report」に PDF）。Chrome の「Classroom」プロフィール（大学のアカウントだけ）を Claude in Chrome で操作して出してよい。出したら本人に伝える |

## 4. 研究室での 1 回ぶん

```powershell
cd analysis
python -m emgpipe devices                          # 6 本見つかるか（S1〜S6）
python -m emgpipe pair 3                           # 見つからない番号だけ登録し直す
python -m emgpipe lab --solo --session <日付>       # 信号の確認 → 部位の確認 → 安静 → 確認動作 6 つ → MVC 2 周 → 3 分の記録
```

- `pair` は、センサを充電台に載せたまま Enter を押し、すぐ外す
- 本番の手首の MVC は「上に全力で曲げ、人に押さえてもらう」（`--solo` を外す）
- 窓はクリックで進む。記録は `data/raw/<日付>/` に入り、最後に `mvc_compare.csv` と `calibration.json` を作る
- 何をしたかは同じフォルダの `notes.txt` に書く（`session_log.txt` は自動で残る）
