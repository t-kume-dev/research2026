"""2026-12-17 の進捗報告スライドを作る。

    python docs/progress/slides/src/2026-12-17.py

docs/progress/slides/2026-12-17.pptx に書き出す。次の週は、このファイルをコピーして
中身（NOTES と各スライド）を差し替える。
"""
from pptx_kit import *  # noqa: F401,F403
from pptx_kit import px

NOTES = {
    "cover": """
・今週はイレギュラー週：ほかの人の実験で、研究室の計測系（筋電の受信機）が使えなかった
・先週の「クリックの約 0.28 秒前（280 ms 前）の山」の原因を、文献と手元のデータで考えた
""",
    "tracker": """
・今週は内訳を進めていないので、状態は先週と同じ。M2 は 1 月に続く
""",
    "goal": """
・M2「毎回取れる形になる」の完了基準：研究室に 1 回来て、MVC から KovaaK's 5 回まで、筋電・マウス・スコアを同時に記録して止まらずに通る
・M2 の期限は 12/17 → 1/14 に延ばした（計測系が使えなかったため）
・山の場所：前腕の伸筋側（手首を反らす側）。クリックの瞬間をそろえて平均したもの（12-03、KovaaK's 5 回、クリック 390 回）
・原因を調べる理由：時刻のずれなら、M2 の「筋電とマウスを同じ時間でそろえて記録する」がまだできていないことになる
""",
    "done": """
・文献 5 本（タイトル・著者は各ページ）。PDF は literature/pdf/、一覧は literature/README.md、まとめは literature/notes/click_emg_timing.md
・機器の遅れについては、ADInstruments のサポート記事（論文ではない）も見た
・データの見直し：analysis/scripts/emg_offset_checks.py
・コードに足した記録（analysis/emgpipe/recording.py）：記録開始の命令にかかった時間、最初のデータが届いた時刻とその数、記録が終わった時刻
""",
    "lit_chopra": """
・電極は前腕ではなく手の甲（背側骨間筋）3 か所。グローブで付ける（Figure 2.1）
・研究の狙い：ボタンより先に筋電でクリックが分かれば、ゲームの入力の遅れを減らせる
・学習にはクリック直前 200 ms の筋電を使う（＝クリックの筋電はこの 200 ms の中にある、という前提）
・約 45 ms 前：記録したデータで、1 人ずつ学習から外して試す（leave-one-out）を 20 人ぶん、の平均。F1 は左 0.87・右 0.88
・55 ± 23 ms 前：リアルタイムで試した 20 回の平均と標準偏差（だいたい 30〜80 ms 前）
・平均だけだとリアルタイムのほうが約 10 ms 早いが、ばらつき（± 23 ms）の範囲内。回数も 20 回と少ない。リアルタイムで早く出た理由は、読んだ範囲には書いていない
　→「リアルタイムのほうが早く分かる」とは言えない。どちらも「数十 ms 前」とまとめる
・今回の 280 ms 前とは約 5 倍違う。ただし筋は違う（この研究は手の甲、今回は前腕の伸筋側）
""",
    "lit_review": """
・レビュー論文（Frontiers、CC BY）。元の 2 本は読めておらず、レビューの記述から
・用語：予測的姿勢調節（APA）＝動く前に、まわりの筋が先に働いて姿勢を整えること
・図：Figure 1 の一部（元は Caronni & Cavallari 2009）。縦線＝指を曲げる筋が働き始めた時刻、矢印＝まわりの筋が動き出した時刻。A＝手のひらが下（マウスと同じ持ち方）、B＝上
・Aoki 1991：手首をすばやく動かす約 50〜60 ms 前に上腕の筋が働く。どの筋かは動かす向きで変わる
・Caronni & Cavallari 2009：10 人。指が動く前に、手首の伸筋・上腕三頭筋・僧帽筋上部が先に働き、手首の屈筋・上腕二頭筋・三角筋前部は弱まる
・今回との関係：手首の伸筋が先に働くのは、今回の山の側（伸筋側）と同じ。ただし時間は数十 ms 前
・書誌：Aoki F. (1991) Activity patterns of upper arm muscles in relation to direction of rapid wrist movement in man. Exp Brain Res 83:679–682／Caronni A., Cavallari P. (2009) Anticipatory postural adjustments stabilise the whole upper-limb prior to a gentle index-finger tap. Exp Brain Res 194:59–66
""",
    "lit_gribble": """
・マウスは使っていない。机の上で肩と肘を使って腕を動かし、的を指す（Fig. 1 A：上から見た図、B：的 45・30・5 mm）
・的の大きさは毎回ランダム。動く速さは毎回伝えてそろえる。肩と肘の 7 筋を表面電極で測る
・用語：同時収縮＝反対向きの筋（肘なら二頭筋と三頭筋）に同時に力を入れ、関節を固めること。ぶれにくいが、疲れやすくエネルギーを余分に使う
・練習するうちに同時収縮は減っていった
・この論文で分かるのは「何のために固めるか（正確さ）」。「何秒前から固めるか」は次の Forman
・今回の山の形（プレイ中のふだんを 1）：伸筋側は 0.6〜0.4 秒前 1.00、山 2.24（−280 ms、幅 −304〜−260 ms）、0.2〜0.1 秒前 1.10、直前 0.1 秒 1.13、後 0.1 秒 1.08。屈筋側は山 1.12（−238 ms）、ほかは 0.96〜0.99
""",
    "lit_forman": """
・Sci Rep（CC BY）。12 人（男性）。WristBot（手首を動かすロボット）で ±40° の追従課題中に、手首を急に押す。上肢 8 筋
・押すタイミングを前もって知らせる条件と、知らせない条件がある
・見ていた区間の 1 つが、押される 0.2〜0.1 秒前（Pre-200）
・どの条件でも伸筋側の働きが大きい（伸筋は手首を安定させる役割、という解釈）
・6・7 ページあわせた仮説：「正確にクリックするため、手首を前もって固めている」
・データと合わない点：伸筋側の山は幅約 45 ms で、すぐふだん近く（1.1 倍）に戻る。屈筋側もほぼ上がらない（1.12 倍）。固めるなら、両方がクリックまで高いまま続くはず
""",
    "lit_dennerlein": """
・熟練した 10 人のタイピング。人差し指を動かす前腕の筋（伸筋 EDC・EIP、屈筋 FDS・FDP）に針電極。指先の動きとキーの力も測る
・Fig. 4：横軸は、指がキーの底に当たった時刻が 0 秒。灰＝伸筋、黒＝屈筋。1 行が 1 人
・持ち上げる伸筋の山は 0.08〜0.13 秒前に終わる。始まりは図の範囲（0.15 秒前）より前で、正確には分からない
・屈筋はキーに触れる約 50 ms 前から。筋電から力が出るまで約 50 ms
・25 回（31 %）は持ち上げる山のない打ち方で、時間の分析から外されている
・今回との順番：伸筋側の山（−280 ms）→ 屈筋側の小さな山（−238 ms）で、持ち上げる → 押すと同じ順
・注意：タイピングの話。マウスのクリック前に指を持ち上げているかは分からない（録画すれば見える）
・PDF は大学の Wi-Fi から取得（Springer）
""",
    "early": """
・横軸の 0：Chopra はクリック、Aoki は手首の動き出し、Dennerlein は指がキーの底に当たった時刻
・灰色：Chopra 約 55 ms 前（帯 ± 23 ms）、Aoki 50〜60 ms 前、Dennerlein の持ち上げる伸筋は 0.08〜0.13 秒前に終わり、始まりは 0.15 秒より前（薄い部分は不明）
・オレンジ：390 回の中央値 −276 ms、帯は半分が入る範囲（−288〜−257 ms）
・筋は指令で筋電が出て、そのあと力が出る。押す筋電はクリックの数十 ms 前なので、280 ms 前は押す筋電としては早すぎる
""",
    "stable": """
・山の位置：クリック 1 回ずつ、0.45〜0.1 秒前で一番大きいところ
・回ごとの中央値：−277、−275、−282、−268、−278 ms
・前半／後半：1 回目 −288 / −280、2 回目 −282 / −280、3 回目 −292 / −284、4 回目 −288 / −280、5 回目 −280 / −276 ms
・狙いが定まってからクリックまでは 0.3〜0.5 秒くらいでばらばら（先週の分析）。それでも山はクリックから同じ時間前
・−200〜−100 ms のまとまり（約 15 %）は未解明
""",
    "cause": """
・標本化周波数のずれ：決めた値（1777.78 Hz）と実際が少し違うと、時間とともにずれが広がる。前半と後半で同じなので違う
・機器の遅れ：ADInstruments のサポート記事（論文ではない）。古い Trigno のアナログ出力で EMG が 48 ms 遅れる。今の Avanti の値は書いていない。遅れは筋電を後ろにずらすので、前にずれる今回は説明できない
・A：筋電の 0 秒は「記録開始の命令が返った瞬間」。実際の測り始めが約 0.23 秒遅いと、筋電の時刻が全部 0.23 秒早くつく。直すと山はクリックの約 50 ms 前で、Chopra と合う
・B：Dennerlein のタイピングの持ち上げる伸筋。手首を固める動き（6・7 ページ）は、山がすぐ戻るので外した
・C（考えておく）：筋が動いてからパソコンがクリックと判定するまでの遅れ。筋電 → 力 → ボタンが沈んでスイッチが入る → マウス → USB → Windows → 記録プログラム
　・体とボタンの部分は Chopra の約 45〜55 ms に入っている（筋電からボタンの信号まで）。パソコンの部分はふつう数 ms〜十数 ms
　・記録プログラムは「メッセージを読んだ時刻」をクリックの時刻にしている（events.py）。ゲーム中に読むのが遅れると、クリックが遅くつく
　・A（筋電が早くつく）と C（クリックが遅くつく）は向きが同じで、筋電とクリックだけでは見分けられない。見分けるには、スマホのスロー撮影（240 fps）でボタンを押す指と画面を一緒に撮るなど
・11 月の「マウスの記録を筋電より先に始める」は原因ではない：ずらした分は時刻から引いていて、12-03 では ±0.5 ms 以内
""",
    "next": """
・1 の記録は今週コードに追加済み（start_call_s、first_data_s、done_s）。センサーの中の遅れまでは分からないので、これだけでは決めない
・2：センサーを指でたたく動きは、筋電とクリックが本当に同時に起きる。記録でそろえば A ではない、筋電が約 0.2 秒早ければ A
・M2 の残り：センサーを直に貼る、マウスの設定、録画、回ごとの一覧
""",
    "summary": """
・M2 は今週進まず、期限を 1/14 に延ばした
・クリック前の山の原因は「記録開始の遅れ」と「指を持ち上げる動き」の 2 つ。次の研究室で、ずれを直接測って決める
""",
}


def m2_box(s, y, h, lines):
    box(s, 116, y, 760, h, fill=NAVY, radius=16, pad=(36, 40, 36, 40), paras=[
        P("大きな目標", 28, True, "BFD6EE", after=10),
        P("M2：毎回取れる形になる", 46, True, "FFFFFF", after=16)] + lines)


def paper(s, x, y, w, h, who, what, how, result, hot=False):
    """文献 1 本ぶんのカード。上に著者と年、その下に何の研究か、方法、結果。"""
    box(s, x, y, w, h, fill=PALE_BLUE if hot else PALE_GRAY, line=BLUE if hot else None, line_w=3, radius=14,
        pad=(24, 28, 24, 28), paras=[
            P(who, 24, True, BLUE if hot else GRAY, after=6),
            P(what, 34, True, spacing=1.25, after=14),
            P(how, 24, color=GRAY, spacing=1.35, after=12),
            P(result, 28, True, spacing=1.35)])


def paper_head(s, title_text, authors, where, gist, page):
    """文献のページの見出し：論文のタイトル、著者全員と年・雑誌、何の研究かを 1 行。"""
    textbox(s, 116, 60, 1540, 150, [P(title_text, 40, True, spacing=1.15)], anchor=MSO_ANCHOR.BOTTOM)
    textbox(s, 1670, 70, 122, 40, [P(str(page), 32, color=GRAY, align=PP_ALIGN.RIGHT)])
    textbox(s, 116, 218, 1676, 90, [P(authors, 22, True, GRAY, spacing=1.25, after=2), P(where, 20, color=GRAY)])
    textbox(s, 116, 300, 1676, 50, [P(gist, 28, True, BLUE)])


def two_cards(s, left, right):
    """左に「対象・方法」、右に「結果」。"""
    box(s, 116, 370, 820, 430, fill=PALE_GRAY, radius=14, pad=(28, 32, 28, 32), paras=left)
    box(s, 980, 370, 812, 430, fill=PALE_BLUE, line=BLUE, line_w=3, radius=14, pad=(28, 32, 28, 32), paras=right)


deck = Deck(SLIDES_DIR / "2026-11-26.pptx")

s = deck.slide(NOTES["cover"])
cover(s, "2026年12月17日")

# 今月のトラッカー（番号なし）
s = deck.slide(NOTES["tracker"])
tracker_page(s, "2026-12-17")

# 2 今週の目標
s = deck.slide(NOTES["goal"])
title(s, "今週の目標", 2)
m2_box(s, 230, 500, [P("完了基準", 24, True, "BFD6EE", after=6),
                     P("研究室に 1 回来て、MVC から KovaaK's 5 回まで、筋電・マウス・スコアを同時に記録して止まらずに通る",
                       30, True, "FFFFFF", spacing=1.35)])
line(s, 1012, 480, 896, 480, BLUE, 6, head="end")
textbox(s, 880, 420, 152, 40, [P("そのために", 24, True, BLUE, align=PP_ALIGN.CENTER)])
box(s, 1032, 230, 760, 500, fill=PALE_BLUE, line=BLUE, line_w=3, radius=16)
textbox(s, 1072, 262, 680, 40, [P("小さな目標（今週は計測系が使えない週）", 28, True, BLUE)])
textbox(s, 1072, 340, 680, 370, [P("クリックの約 0.28 秒前に出る筋電の山は、なぜ出るのか", 34, True, INK, spacing=1.3, after=18),
                                 P("文献と手元のデータで考える", 28, color=INK, spacing=1.4, after=14),
                                 P("筋肉の動き（クリックの準備）か、記録の問題（筋電の時刻のずれ）かを見分けたい", 26, color=GRAY,
                                   spacing=1.4)])

# 3 やったこと
s = deck.slide(NOTES["done"])
title(s, "やったこと", 3)
for i, (k, head, sub) in enumerate([
        ("1", "文献を 5 本調べた", "クリックの前に、筋肉がいつ・どう働くか"),
        ("2", "先週のデータを見直した", "クリック 390 回で、山の位置がどれだけ一定か"),
        ("3", "ずれを測る準備", "筋電の記録に、データが届き始めた時刻などを残すようにした")]):
    x = 116 + i * 572
    box(s, x, 230, 532, 480, fill=PALE_BLUE if i == 0 else PALE_GRAY, line=BLUE if i == 0 else None, line_w=3,
        radius=12, pad=(32, 28, 28, 28), paras=[
            P(k, 26, True, BLUE if i == 0 else GRAY, after=8), P(head, 34, True, spacing=1.3, after=20),
            P(sub, 28, color=INK, spacing=1.45)])
takeaway(s, "今週は、文献で調べたことが中心")

# 文献のページ：問い → やったこと（論文の図） → わかったこと → ひとことで
from PIL import Image as _Image


def lit_slide(key, page, title_text, authors, where, question, img, source, did, found, one_line, refs=None, axis=None):
    s = deck.slide(NOTES[key])
    paper_head(s, title_text, authors, where, "問い：" + question, page)
    path = REPO / "docs/progress/img" / img
    iw, ih = _Image.open(path).size
    bw, bh = 652, 400 if axis else 418
    w = bw if iw / ih > bw / bh else bh * iw / ih
    h = w * ih / iw
    x = 116 + (bw - w) / 2
    s.shapes.add_picture(str(path), px(x), px(362), px(w), px(h))
    y = 362 + h + 4
    if axis:
        textbox(s, 116, y, bw, 26, [P(axis, 15, color=GRAY, align=PP_ALIGN.CENTER)]); y += 24
    textbox(s, 116, y, bw, 26, [P("出典：" + source, 15, color=GRAY, align=PP_ALIGN.CENTER)])
    paras = [P("やったこと", 24, True, BLUE, after=4)] + [P(t, 26, spacing=1.35, after=8) for t in did]
    paras += [P("わかったこと", 24, True, BLUE, after=4, before=14)] + [P(t, 28, True, spacing=1.35, after=8) for t in found]
    if refs:
        paras += [P(r, 13, color=GRAY, spacing=1.15, after=0, before=4) for r in refs]
    box(s, 800, 362, 992, 440, fill=PALE_BLUE, line=BLUE, line_w=3, radius=14, pad=(26, 30, 26, 30), paras=paras)
    takeaway(s, one_line)


lit_slide("lit_chopra", 4, "Ultra-Low latency in Human-machine Interfacing using EMG Onset Detection and Pattern Recognition",
          "Tushar Chopra（2021）", "修士論文, University of Waterloo",
          "手の筋電で、マウスのボタンが押される前にクリックを見分けられるか", "2026-12-17_paper_chopra.png",
          "Chopra（2021）Figure 2.1　手の甲の 3 か所（E1〜E3）に電極",
          ["20 人。手の甲の、指を動かす小さな筋（E1〜E3）の筋電で、左右のクリックを判定", "ボタンより何 ms 早く分かるかを測る"],
          ["ボタンが押される約 45 ms 前に分かる", "リアルタイムでも 55 ± 23 ms 前"],
          "クリックを押す筋電は、クリックの数十 ms 前に出る")

lit_slide("lit_review", 5, "The Organization and Control of Intra-Limb Anticipatory Postural Adjustments and Their Role in Movement Performance",
          "P. Cavallari, F. Bolzoni, C. Bruttini, R. Esposti（2016）", "Frontiers in Human Neuroscience 10:525（レビュー）",
          "指や手首を動かす前に、まわりの筋は先に働くか（紹介されていた 2 本）", "2026-12-17_paper_cavallari.png",
          "Cavallari ほか（2016）Fig. 1 の一部（元は Caronni & Cavallari 2009）",
          ["手首をすばやく動かす（Aoki 1991）", "人差し指で軽くタップ。手首の屈筋・伸筋など（Caronni & Cavallari 2009）"],
          ["指を動かす筋より先に、まわりの筋が動き出す（矢印）", "手首をすばやく動かすときは約 50〜60 ms 先"],
          "動く数十 ms 前に、まわりの筋が準備として働く",
          refs=["Aoki F.（1991）Activity patterns of upper arm muscles in relation to direction of rapid wrist movement in man. Exp Brain Res 83:679–682",
                "Caronni A., Cavallari P.（2009）Anticipatory postural adjustments stabilise the whole upper-limb prior to a gentle index-finger tap. Exp Brain Res 194:59–66"],
          axis="縦線＝指の筋が働き始めた時刻。A は手のひらが下（マウスと同じ）")

lit_slide("lit_gribble", 6, "Role of Cocontraction in Arm Movement Accuracy",
          "Paul L. Gribble, Lucy I. Mullin, Nicholas Cothros, Andrew Mattar（2003）", "Journal of Neurophysiology 89:2396–2405",
          "的の大きさで、腕の筋の使い方は変わるか", "2026-12-17_paper_gribble.png",
          "Gribble ほか（2003）Fig. 1　A：机の上で腕を動かして的を指す　B：的の大きさ",
          ["机の上で腕を動かして的を指す", "的の大きさを毎回変え、肩と肘の 7 筋を測る"],
          ["的が小さいほど、曲げる筋と伸ばす筋の両方に力を入れて関節を固める", "そのほうが狙いが正確になる"],
          "正確に狙いたいときは、関節を固める")

lit_slide("lit_forman", 7, "Investigating the Muscular and Kinematic Responses to Sudden Wrist Perturbations During a Dynamic Tracking Task",
          "Garrick N. Forman, Davis A. Forman, Edwin J. Avila-Mireles, Jacopo Zenzeri, Michael W. R. Holmes（2020）",
          "Scientific Reports 10:4161",
          "手首を押されると前もって知っていると、筋の働きは変わるか", "2026-12-17_paper_forman.png",
          "Forman ほか（2020）Figure 1　手首ロボットと前腕の電極（CC BY 4.0）",
          ["12 人。ロボットで手首を動かす課題の途中で、手首を急に押す", "押すタイミングを知らせる／知らせない"],
          ["知っていると 0.2 秒前ごろから筋が強く働き、手首のぶれが 30 % 減る"],
          "来ると分かると前もって固める。でも今回の山は一瞬で戻り、固める形ではない")

lit_slide("lit_dennerlein", 8, "Control strategies for finger movement during touch-typing: the role of the extrinsic muscles during a keystroke",
          "J. T. Dennerlein, C. D. Mote Jr., D. M. Rempel（1998）", "Experimental Brain Research 121:1–6",
          "キーを押すとき、指の筋はどの順に働くか", "2026-12-17_paper_dennerlein.png",
          "Dennerlein ほか（1998）Fig. 4　10 人それぞれの山の時刻（灰：伸筋、黒：屈筋）",
          ["熟練した 10 人のタイピング", "人差し指を動かす前腕の筋を、針の電極で測る"],
          ["① 伸筋で持ち上げる → ② 屈筋で押し下げる → ③ 伸筋で離す",
           "持ち上げる伸筋の山は、キーに当たる 0.08〜0.13 秒前に終わる。始まりは 0.15 秒より前"],
          "押す 0.15 秒以上前から、伸筋で指を持ち上げている。今回の山の有力な候補")

# 7 わかったこと：早すぎる
s = deck.slide(NOTES["early"])
title(s, "0.28 秒前は、押す筋電としては早すぎる", 9)
s.shapes.add_picture(str(REPO / "docs/progress/img/2026-12-17_timeline.png"), px(116), px(196), px(1240), px(682 * 1240 / 1240 * 0.92))
textbox(s, 1480, 260, 312, 500, [
    P("灰色：文献", 26, True, GRAY, spacing=1.35, after=10),
    P("オレンジ：今回の山", 26, True, ORANGE_TXT, spacing=1.35, after=10),
    P("（390 回の中央値と、半分が入る範囲）", 22, color=GRAY, spacing=1.35)])
takeaway(s, "押す筋電は数十 ms 前。ただ、指を持ち上げる伸筋なら届くかもしれない", ORANGE_TXT)

# 8 わかったこと：一定
s = deck.slide(NOTES["stable"])
title(s, "山は、毎回ほぼ同じ位置に出る", 10)
s.shapes.add_picture(str(REPO / "docs/progress/img/2026-12-17_peak_hist.png"), px(116), px(196), px(1160), px(600))
textbox(s, 1320, 230, 472, 560, [
    P("・クリック 1 回ずつで、70 % が同じ 50 ms の幅に入る", 28, spacing=1.35, after=14),
    P("・5 回とも、中央値は −268〜−282 ms", 28, spacing=1.35, after=14),
    P("・1 回のプレイの前半と後半でも変わらない", 28, spacing=1.35, after=14),
    P("・−200〜−100 ms の小さなまとまりは、まだ分からない", 24, color=GRAY, spacing=1.35)])
takeaway(s, "狙いが定まる時間はばらつくのに、山はクリックから毎回同じだけ前", ORANGE_TXT)

# 9 わかったこと：候補
s = deck.slide(NOTES["cause"])
title(s, "原因の候補を 2 つに絞った", 11)
textbox(s, 116, 196, 620, 40, [P("消えたもの", 26, True, GRAY)])
for i, (head, sub) in enumerate([("標本化周波数のずれ", "時間とともにずれが大きくなるはず。前半と後半で同じなので違う"),
                                 ("機器の中の遅れ", "筋電を後ろにずらす。今回は前にずれているので違う")]):
    box(s, 116, 246 + i * 270, 620, 250, fill=PALE_GRAY, radius=12, pad=(28, 28, 28, 28), paras=[
        P(head, 28, True, GRAY, after=10), P(sub, 26, color=GRAY, spacing=1.4)])
textbox(s, 780, 196, 1012, 40, [P("残ったもの（今週は決められない）", 26, True, ORANGE_TXT)])
box(s, 780, 246, 1012, 250, fill=PALE_ORANGE, line=ORANGE, line_w=3, radius=12, pad=(26, 30, 26, 30), paras=[
    P("A. 記録開始の遅れ（記録の問題）", 28, True, after=8),
    P("センサーが測り始めるのが、記録開始の命令より約 0.23 秒遅いと、筋電だけ早く見える", 26, spacing=1.4, after=6),
    P("毎回同じ位置に出ることとよく合う", 26, True, BLUE, spacing=1.4)])
box(s, 780, 516, 1012, 250, fill=PALE_ORANGE, line=ORANGE, line_w=3, radius=12, pad=(26, 30, 26, 30), paras=[
    P("B. 指を持ち上げる動き（本当の筋電）", 28, True, after=8),
    P("タイピングでは、押す 0.15 秒以上前から伸筋で指を持ち上げる", 26, spacing=1.4, after=6),
    P("ただ、マウスで指を持ち上げているかは分からない", 26, True, ORANGE_TXT, spacing=1.4)])
textbox(s, 116, 772, 1676, 40, [P("機器の遅れ：ADInstruments のサポート記事（Delsys Trigno のアナログ出力で EMG は 48 ms 遅れる。古いセンサーの場合）", 18, color=GRAY)])
takeaway(s, "A か B かは、研究室でずれを直接測って決める", ORANGE_TXT)

# 10 次やること
s = deck.slide(NOTES["next"])
title(s, "次やること", 12)
for i, (k, head, sub) in enumerate([
        ("1", "記録に残した時刻を見る", "データが届き始めるまで何秒か。約 0.2 秒なら A の手がかり"),
        ("2", "たたいてクリック", "センサーを指でたたくと同時にクリック。筋電が 0.2 秒早く出れば A"),
        ("3", "A なら直す／B なら調べる", "ずれを直して先週のデータを見直す。B なら 0.28 秒前の動きを調べる")]):
    x = 116 + i * 572
    box(s, x, 210, 532, 440, fill=PALE_BLUE if i < 2 else PALE_GRAY, line=BLUE if i < 2 else None, line_w=2,
        radius=12, pad=(28, 28, 28, 28), paras=[
            P(k, 24, True, BLUE if i < 2 else GRAY, after=6), P(head, 32, True, spacing=1.3, after=18),
            P(sub, 26, color=INK, spacing=1.4)])
    if i < 2:
        line(s, x + 536, 430, x + 568, 430, GRAY, 4, head="end")
box(s, 116, 680, 1676, 110, fill="FFFFFF", line=RULE, radius=12, anchor=MSO_ANCHOR.MIDDLE, pad=(0, 32, 0, 32), paras=[
    P("そのうえで、M2 の残り（センサーを直に貼る・マウスの設定・録画・回ごとの一覧）を進める", 26, True)])

# 11 まとめ
s = deck.slide(NOTES["summary"])
title(s, "まとめ", 13)
m2_box(s, 230, 560, [P("今週は計測系が使えず、内訳は進んでいない", 30, True, "FFFFFF", spacing=1.35, after=14),
                     P("期限を延ばして続ける", 30, True, "BFD6EE", spacing=1.35)])
box(s, 1032, 230, 760, 560, fill=PALE_GRAY, radius=12)
textbox(s, 1062, 254, 700, 60, [P("クリック前の山の原因", 32, True, INK)], anchor=MSO_ANCHOR.MIDDLE)
textbox(s, 1062, 350, 700, 420, [P("・押す筋電は数十 ms 前。0.28 秒前は早すぎ、しかも毎回同じ位置", 28, spacing=1.35, after=14),
                                 P("・指を持ち上げる伸筋なら、0.15 秒以上前から出る", 28, spacing=1.35, after=14),
                                 P("・原因は「記録開始の遅れ」と「指を持ち上げる動き」の 2 つに絞った", 28, spacing=1.35, after=14),
                                 P("・どちらかは、次の研究室で測って決める", 28, color=GRAY, spacing=1.35)])
takeaway(s, "次は研究室で、筋電とクリックのずれを直接測る")

deck.save(SLIDES_DIR / "2026-12-17.pptx")
