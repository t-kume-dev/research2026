# literature

読んだ論文の文献表と読書メモ。

## 運用

- **PDFは `literature/pdf/` に置く。Gitの管理対象外**（[理由](pdf/README.md)）
- 読書メモは `literature/notes/<著者姓>_<年>_<キーワード>.md` に書き、コミットする
- 下の文献表に1行追加する。`読了` 列を埋めていけば進捗がわかる
- 研究室の先輩の修論（2024 年度、書き方の見本）は `literature/pdf/lab-theses/` に置いた（Git 管理外）

PDFのファイル名はメモと揃える。

```
literature/pdf/McGregor_2022_emg-similarity-feedback.pdf
literature/notes/McGregor_2022_emg-similarity-feedback.md
```

## 文献表

| 文献 | 内容 | 本研究との関係 | 読了 |
| --- | --- | --- | --- |
| [Barradas V. R., Cho W., Koike Y. EMG space similarity feedback promotes learning of expert-like muscle activation patterns in a complex motor skill (Front Hum Neurosci 16:805867, 2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9897456/) | 熟練者のEMGパターンとの類似度をフィードバックすると複雑な運動スキルの学習が促進される | **最重要**。手法の有効性の根拠であり、差別化すべき直接の先行研究 | |
| [Increasing muscle co-contraction speeds up internal model acquisition (Sci Rep, 2018)](https://www.nature.com/articles/s41598-018-34737-5) | 学習初期の同時収縮と内部モデル獲得の関係 | 脱力を「熟達の結果」と位置づける理論的根拠 | |
| [Aoyama T., Kohno Y. Temporal and quantitative variability in muscle electrical activity decreases as dexterous hand motor skills are learned (PLOS ONE 15(7):e0236254, 2020)](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0236254) | 巧緻運動の学習に伴いEMGの変動性が減少する | 差分指標に変動性を含める根拠 | |
| [Expertise-Related Differences in Wrist Muscle Co-contraction in Drummers](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8343458/) | 熟達度と手首の同時収縮の関係 | 手首中心の微細動作という点でエイムに近い | |
| [Biofeedback training can enhance esports players' shooting performance (Comput Human Behav, 2025)](https://www.sciencedirect.com/science/article/pii/S0747563225002833) | 脳活動・視線のバイオフィードバック訓練で射撃時間が30〜47ms短縮 | eスポーツへの生体信号応用の先例。シャム統制群の設計を参照 | |
| [Method of Electrical Muscle Stimulation for Training FPS Game Players in the Timing of Shots (ACM, 2023)](https://dl.acm.org/doi/10.1145/3611067) | EMSによる射撃タイミングの訓練 | 身体を介したFPS支援の系譜。本研究は刺激ではなく可視化 | |
| [KovaaK's aim trainer as a reliable metrics platform (2024)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10925653/) | 市販エイムトレーナーの指標の信頼性 | 自作タスクの妥当性を議論する際の参照点 | |
| [Evaluating EEG neurofeedback in sport psychology: a systematic review of RCT studies](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11328324/) | スポーツ領域のニューロフィードバックRCTのレビュー | 訓練実験の設計と効果量の相場観 | |
| [Chopra T. Ultra-Low latency in Human-machine Interfacing using EMG Onset Detection and Pattern Recognition (修士論文, University of Waterloo, 2021)](http://hdl.handle.net/10012/16737) | 手の甲の筋電で、マウスのクリックをボタンより約 45 ms 前（リアルタイムで 55 ± 23 ms 前）に判定 | 押す筋電がクリックの何 ms 前に出るかの目安。12-03 の 0.28 秒前の山と比べた（メモ: [click_emg_timing](notes/click_emg_timing.md)） | 2026-12-16 |
| [Cavallari P., Bolzoni F., Bruttini C., Esposti R. The Organization and Control of Intra-Limb Anticipatory Postural Adjustments and Their Role in Movement Performance (Front Hum Neurosci 10:525, 2016)](https://doi.org/10.3389/fnhum.2016.00525) | 指や手首を動かす前に、同じ腕のまわりの筋が数十 ms 先に働く（予測的姿勢調節）のレビュー。Aoki 1991（手首、50〜60 ms 先）と Caronni & Cavallari 2009（指タップ）を紹介 | 同上。クリック前の山が「準備の筋活動」かを考える材料 | 2026-12-16 |
| [Gribble P. L., Mullin L. I., Cothros N., Mattar A. Role of Cocontraction in Arm Movement Accuracy (J Neurophysiol 89:2396–2405, 2003)](https://doi.org/10.1152/jn.01020.2002) | 的が小さいほど肩・肘の屈筋と伸筋を同時に働かせて関節を固め、正確さが上がる | 「正確に狙うために手首を固める」仮説の根拠。12-03 の山は一瞬で戻るので、これではないと判断 | 2026-12-16 |
| [Forman G. N., Forman D. A., Avila-Mireles E. J., Zenzeri J., Holmes M. W. R. Investigating the Muscular and Kinematic Responses to Sudden Wrist Perturbations During a Dynamic Tracking Task (Sci Rep 10:4161, 2020)](https://doi.org/10.1038/s41598-020-61117-9) | 手首を押されると知っていると、0.2 秒前ごろから前腕の筋が強く働き、ぶれが 30 % 減る | 同上（前もって固める例）。MVC の取り方でも参照（[MVC_protocols](notes/MVC_protocols.md)） | 2026-12-16 |
| [Dennerlein J. T., Mote C. D. Jr., Rempel D. M. Control strategies for finger movement during touch-typing: the role of the extrinsic muscles during a keystroke (Exp Brain Res 121:1–6, 1998)](https://doi.org/10.1007/s002210050430) | キーを押すとき、伸筋で持ち上げる → 屈筋で押す → 伸筋で離す の 3 つの山。持ち上げる山は押す 0.15 秒以上前から | 12-03 の伸筋側の山の有力な候補（クリック前に指を持ち上げる動き） | 2026-12-16 |
| [Kari T., Karhulahti V.-M. Do E-Athletes Move?: A Study on Training and Physical Exercise in Elite E-Sports (Int J Gaming Comput-Mediat Simul 8(4):53–66, 2016)](https://doi.org/10.4018/IJGCMS.2016100104) | エリートの e スポーツ選手 115 人の調査。練習は 1 日平均約 5.28 時間（うち運動約 1.08 時間） | 修論 1.1.2：練習時間が長いことの根拠 | 2026-12-17（要旨のみ） |
| [Tønnessen E., Sylta Ø., Haugen T. A., Hem E., Svendsen I. S., Seiler S. The Road to Gold: Training and Peaking Characteristics in the Year Prior to a Gold Medal Endurance Performance (PLOS ONE 9(7):e101796, 2014)](https://doi.org/10.1371/journal.pone.0101796) | 五輪・世界選手権の金メダリスト（クロスカントリースキー・バイアスロン 11 人）の練習は年間約 800 時間 | 修論 1.1.2：ほかのスポーツの練習時間との比較 | 2026-12-17（要旨のみ） |
| [Lambrechts S. Pro gamers in South Korea train for 15 hours a day – here's what's involved (TechRadar, 2019)](https://www.techradar.com/news/pro-gamers-in-south-korea-train-for-15-hours-a-day-heres-whats-involved) | 記事。韓国の Gen.G の GM（Jihun Lee）が、シーズン中 1 日 12〜15 時間、オフでも 8 時間以上と話している | 修論 1.1.2：練習時間が長いことの報道の数字（論文ではない） | 2026-12-17 |
| [Pluss M. A., Novak A. R., Bennett K. J. M., McBride I., Panchuk D., Coutts A. J., Fransen J. Examining the game-specific practice behaviors of professional and semi-professional esports players: A 52-week longitudinal study (Comput Human Behav 137:107421, 2022)](https://doi.org/10.1016/j.chb.2022.107421) | CS:GO のプロ 18 人・セミプロ 12 人を 52 週間追跡（公開の記録から）。ゲームでの練習はプロ週 30.9 ± 8.2 時間、セミプロ週 24.7 ± 3.6 時間 | 修論 1.1.2：FPS のプロの練習時間 | 2026-12-17（要旨のみ） |
| [Koh W. Exclusive: DRX stax practices more than most people work in a day, barely has time for anything else (ONE Esports, 2023)](https://www.oneesports.gg/valorant/drx-stax-daily-practice-routine/) | 記事。Valorant のプロ（DRX の stax）が 1 日 10 時間以上練習 | 修論 1.1.2：FPS のプロの練習時間（報道） | 2026-12-17 |
| [Arizona State University Athletics Compliance. Practice hour rules (NCAA Bylaw 17)](https://sundevils.com/compliance/coaches-staff/practice-hour-rules) | 大学のページ。NCAA の規則の要約：シーズン中の練習などは 1 日 4 時間・週 20 時間まで、オフは週 8 時間まで | 修論 1.1.2：一般的なスポーツの練習時間の目安 | 2026-12-17 |

## これから網羅する範囲

新規性の主張（「身体側を可視化したエイム支援は存在しない」）を確定させるための調査。

- **国際会議**: CHI、CHI PLAY、UIST、AHs（Augmented Humans）の過去5年
  - 検索語: `skill` `training` `wearable` `EMG` `aim` `esports`
- **国内**: WISS、情報処理学会HCI研究会・EC研究会、日本バーチャルリアリティ学会
- **身体スキル伝達系**: `motion guidance` `skill transfer` `body movement visualization`
  - スポーツ・楽器・伝統芸能領域に類似手法が多数あるはずなので、差別化軸を確認する
- **Delsys Trigno の実装事例**: SDK / リアルタイムストリーミングを使った研究の実装方法
