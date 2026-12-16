# クリックの前に筋電はいつ出るか（5 本のまとめ）

- 読んだ日: 2026-12-16
- 目的: 12-03 のデータで、前腕の伸筋側（S1）にクリックの約 0.28 秒前の山が出た。これが本当の筋電として早すぎるかを調べる（`docs/progress/2026-12-17.md`）
- 読んだ範囲: 要旨と、関係する節・図
- PDF: `literature/pdf/`（Git 管理外）

## Chopra 2021（クリックの筋電は何 ms 前か）

- Chopra T. Ultra-Low latency in Human-machine Interfacing using EMG Onset Detection and Pattern Recognition. 修士論文, University of Waterloo, 2021. http://hdl.handle.net/10012/16737
- 20 人。手の甲の背側骨間筋 3 か所（Figure 2.1、グローブで E1〜E3）の表面筋電で、左右のクリックを判定
- 学習にはクリック直前 200 ms を使う（「クリックの筋電は 200 ms の中にある」という前提）
- 記録データ・学習に使っていない人で、ボタンの約 45 ms 前に判定（F1 0.87／0.88）。リアルタイムでは 55 ± 23 ms 前（20 回）
- 関係: 押す筋電の目安。今回の 0.28 秒前はその約 5 倍。ただし筋が違う（手の甲 vs 前腕の伸筋側）

## Cavallari ほか 2016（動く前に、まわりの筋が先に働く）

- Cavallari P., Bolzoni F., Bruttini C., Esposti R. The Organization and Control of Intra-Limb Anticipatory Postural Adjustments and Their Role in Movement Performance. Front Hum Neurosci 10:525, 2016. https://doi.org/10.3389/fnhum.2016.00525 （CC BY）
- 同じ腕の中での予測的姿勢調節（APA）のレビュー
- レビューの中で紹介（元の論文は未読）
  - Aoki F. (1991) Activity patterns of upper arm muscles in relation to direction of rapid wrist movement in man. Exp Brain Res 83:679–682：手首をすばやく動かす約 50〜60 ms 前に上腕の筋が働く
  - Caronni A., Cavallari P. (2009) Anticipatory postural adjustments stabilise the whole upper-limb prior to a gentle index-finger tap. Exp Brain Res 194:59–66：10 人。手のひらを下にして人差し指でタップする前に、ECR・上腕三頭筋・僧帽筋上部が先に働き、FCR・二頭筋・三角筋前部は弱まる（Figure 1）
- 関係: 準備の筋活動は数十 ms 先。0.28 秒には届かない

## Gribble ほか 2003（正確に狙うときは関節を固める）

- Gribble P. L., Mullin L. I., Cothros N., Mattar A. Role of Cocontraction in Arm Movement Accuracy. J Neurophysiol 89:2396–2405, 2003. https://doi.org/10.1152/jn.01020.2002
- 机の上で腕を動かして的を指す（Fig. 1：的 45・30・5 mm）。肩と肘の 7 筋
- 的が小さいほど同時収縮が増え、ばらつきが減る。練習で同時収縮は減る
- 関係: 「正確にクリックするため手首を固める」仮説。12-03 の山は約 45 ms で戻る一瞬の山で、もう一方（S2）は 1.12 倍しか上がらないので、固める形ではないと判断

## Forman ほか 2020（来ると分かると前もって固める）

- Forman G. N., Forman D. A., Avila-Mireles E. J., Zenzeri J., Holmes M. W. R. Investigating the Muscular and Kinematic Responses to Sudden Wrist Perturbations During a Dynamic Tracking Task. Sci Rep 10:4161, 2020. https://doi.org/10.1038/s41598-020-61117-9 （CC BY）
- 12 人。手首ロボット（WristBot、Figure 1）で ±40° の追従課題中に手首を押す。8 筋
- 押されると知っていると、−200〜−100 ms ごろから筋が強く働き、ぶれが 30 % 減る
- 関係: 同上。前もって固める例だが、今回の山の形とは合わない

## Dennerlein ほか 1998（キーを押す前に、伸筋で指を持ち上げる）

- Dennerlein J. T., Mote C. D. Jr., Rempel D. M. Control strategies for finger movement during touch-typing: the role of the extrinsic muscles during a keystroke. Exp Brain Res 121:1–6, 1998. https://doi.org/10.1007/s002210050430
- 熟練した 10 人。人差し指を動かす前腕の筋（EDC・EIP・FDS・FDP）に針電極
- 3 つの山：①伸筋で持ち上げる → ②屈筋で押し下げる → ③伸筋で離す
- Fig. 4（キーの底に当たった時刻が 0 秒）：①は 0.08〜0.13 秒前に終わる。始まりは図の範囲（0.15 秒前）より前で、分からない。屈筋はキーに触れる約 50 ms 前から（力が出るまで約 50 ms）
- 25 回（31 %）は持ち上げる山のない打ち方で、時間の分析から外されている
- 関係: 12-03 の伸筋側の山の有力な候補。ただしタイピングの話で、マウスのクリックで指を持ち上げているかは分からない

## 疑問・未確認

- Dennerlein の①の始まりの時刻（本文・図の範囲外）
- マウスのクリック前に指を持ち上げるか（録画すれば見える）
