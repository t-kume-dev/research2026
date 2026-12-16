"""2026-12-17 の進捗報告スライドを作る。

    python docs/progress/slides/src/2026-12-17.py

docs/progress/slides/2026-12-17.pptx に書き出す。次の週は、このファイルをコピーして
中身（NOTES と各スライド）を差し替える。
"""
from pptx_kit import *  # noqa: F401,F403
from pptx_kit import px

NOTES = {
    "cover": """\n今週は、ほかの人の実験で研究室の計測系が使えなかったので、計測は進めていません。
代わりに、先週見つけた「クリックの約 0.28 秒前に出る筋電の山」がなぜ出るのかを、文献と手元のデータで考えました。今日は、読んだ文献を中心に話します。
""",
    "tracker": """\n今月のトラッカーです。今週は内訳を進めていないので、状態は先週と同じです。M2 は 1 月に続きます。
""",
    "goal": """\n大きな目標は、今のマイルストーンの M2「毎回取れる形になる」です。研究室に 1 回来て、MVC から KovaaK's を 5 回遊ぶまで、筋電・マウス・スコアを同時に記録して止まらずに通ることです。

今週は、ほかの人の実験で研究室の計測系が使えなかったので、M2 の内訳は進められませんでした。なので、内訳の外の「イレギュラー週」として、小さな目標を次のようにしました。

先週、クリックの瞬間をそろえて筋電を平均したところ、前腕の伸筋側（手首を反らす側）に、クリックの約 0.28 秒前に山が出ました。これがなぜ出るのかを、文献と手元のデータで考えます。

知りたいのは、これが筋肉の本当の動き（クリックの準備）なのか、記録の問題（筋電の時刻のずれ）なのか、です。もし時刻のずれなら、M2 の「筋電とマウスを同じ時間でそろえて記録する」が、まだできていないことになります。なので、M2 を進めるうえでも確かめておく必要があります。

【補足】M2 の期限は、12/17 から 1/14 に延ばしました。
""",
    "done": """\nやったことは 3 つです。

1 つ目は、文献調べです。クリックの前に筋肉がどう働くかについて、5 本を調べました。クリックの筋電がいつ出るか、指や手首を動かす前に腕の筋が先に働くこと、狙いを正確にするために筋を固めること、タイピングで指を持ち上げてから押すこと、です。あわせて、筋電の機器の中の遅れについて、メーカー側の解説も見ました。

2 つ目は、先週のデータの見直しです。KovaaK's 5 回、クリック 390 回ぶんで、山の位置がどれだけ一定かを見ました。

3 つ目は、次に研究室へ行ったときにずれを測れるようにする準備です。筋電の記録に、時刻を 3 つ残すようにしました。記録開始の命令にかかった時間、最初のデータが届いた時刻、記録が終わった時刻です。何のためかは、最後の「次やること」で話します。
""",
    "lit_chopra": """
1 本目は、Tushar Chopra さんの 2021 年の修士論文（Waterloo 大学）、「Ultra-Low latency in Human-machine Interfacing using EMG Onset Detection and Pattern Recognition」です。今回の問いに一番近い研究です。

【やったこと】
左の図は論文の Figure 2.1 で、電極を付けた場所です。前腕ではなく、手の甲の、指を動かす小さな筋（背側骨間筋）の 3 か所（E1〜E3）に、グローブで電極を付けています。
この筋電の波形だけを見て「今クリックしようとしている」とコンピュータに判定させ、その判定が、実際にマウスのボタンが押されるより、どれだけ早くできるかを測っています。ボタンが押される前に筋電で分かれば、ゲームの入力の遅れを減らせる、というのが狙いです。
対象は 20 人で、左クリックと右クリックを見分けています。判定の学習には、クリック直前 200 ms の筋電を使っています。つまり、この研究では「クリックの筋電は、クリックの前 200 ms の中に入っている」と考えています。

【わかったこと】
記録したデータで、学習に使っていない人で試すと（1 人ずつ外して試す、を 20 人ぶん）、筋電で「クリックだ」と見分けられたのは、ボタンが押される平均約 45 ms 前でした。
リアルタイムで試したときは、平均 55 ms 前、ばらつき（標準偏差）は ± 23 ms でした（20 回）。だいたい 30〜80 ms 前に分かった、ということです。

【今回との関係】
クリックを押すための筋電は、クリックの数十 ms 前に出る、ということです。今回の 0.28 秒前（280 ms 前）とは、5 倍ほど違います。測っている筋は違います（この研究は手の甲、今回は前腕の伸筋側）が、「押すための筋電がいつ出るか」の目安になります。
""",
    "lit_review": """
2 本目からは、「動く前に、まわりの筋が先に働く」という話です。クリックを押す筋そのものではなく、その周りの筋が、準備として先に働くことがあります。もしそうなら、0.28 秒前の山もクリックの準備かもしれない、と考えて調べました。

これは Cavallari、Bolzoni、Bruttini、Esposti の 2016 年のレビュー「The Organization and Control of Intra-Limb Anticipatory Postural Adjustments and Their Role in Movement Performance」です。腕の中で、動く前に姿勢を整える筋の働き（先回りの姿勢の調整）をまとめたものです。元の論文は読めていないので、このレビューで紹介されていた 2 本を紹介します。

左は、Aoki の 1991 年の研究です。
【やったこと】手首をいろいろな向きにすばやく動かしてもらい、腕の筋の筋電を測りました。
【わかったこと】手首が動き出す約 50〜60 ms 前に、腕の筋が先に働いていました。どの筋が働くかは、動かす向きで変わります。

左の図は、レビューの Figure 1 の一部で、元は Caronni と Cavallari の論文の図です。人差し指で軽くタップするときの、手首の屈筋（FCR）と伸筋（ECR）の筋電で、縦線が「指を曲げる筋が働き始めた時刻」、矢印が「準備の筋が動き出した時刻」です。左の列（A）は手のひらを下にした場合で、マウスを持つ形と同じです。矢印は縦線より左、つまり指の筋より先に来ています。

右は、Caronni と Cavallari の 2009 年の研究です。
【やったこと】10 人に、手のひらを下にして人差し指を軽くすばやく曲げてもらい、腕と肩の筋の筋電を測りました。
【わかったこと】指が動く前に、手首の伸筋、上腕三頭筋、僧帽筋の上部が先に働き、手首の屈筋、上腕二頭筋、三角筋の前部は逆に弱まっていました。

【今回との関係】
手首の伸筋は、今回山が出た前腕の伸筋側と同じ側で、マウスを持つ手の形とも近いので、今回の山がこれである可能性はあります。ただ、時間は数十 ms 前の話で、何 ms 前かはレビューには書いてありませんでした。

【書誌】Aoki F. (1991) Exp Brain Res 83:679–682。Caronni A, Cavallari P. (2009) Exp Brain Res 194:59–66。
""",
    "lit_gribble": """
3 本目は、Gribble、Mullin、Cothros、Mattar の 2003 年の研究「Role of Cocontraction in Arm Movement Accuracy」です。

【やったこと】
左の図は論文の Fig. 1 です。A が机を上から見た図で、肩と肘を使って腕を動かし、出てきた的を指します。B が的の大きさ（45・30・5 mm）です。マウスは使っていません。的の大きさは毎回ランダムで、動く速さは毎回伝えてそろえています。
このとき、肩と肘の 7 つの筋の筋電を、表面の電極で測りました。見ているのは、曲げる筋と伸ばす筋を同時にどれだけ使っているか（同時収縮）です。

【用語】同時収縮：関節には反対向きに引っぱる筋がペアで付いています（肘なら曲げる二頭筋と伸ばす三頭筋）。両方に同時に力を入れると、引っぱり合って関節がガチッと固まり、ぶれにくくなります。そのかわり疲れやすく、エネルギーを余分に使います。

【わかったこと】
的が小さいほど、同時収縮が強くなり、腕の通り道のばらつきが減って、狙いが正確になりました。エネルギーを余分に使ってでも、正確さのために関節を固めている、という解釈です。練習するうちに、同時収縮は減っていきました。

【ひとことで】
正確に狙いたいときは、関節を固める、ということです。何のために固めるかは分かりますが、何秒前から固めるかは、この研究では分かりません。それは次の論文で見ます。

【補足】クリック前後の筋電の平均（プレイ中のふだんを 1）：伸筋側は 0.6〜0.4 秒前 1.00、山 2.24（−280 ms、幅 −304〜−260 ms）、0.2〜0.1 秒前 1.10、直前 0.1 秒 1.13、後 0.1 秒 1.08。屈筋側は山 1.12（−238 ms）、ほかは 0.96〜0.99。
""",
    "lit_forman": """
4 本目は、Forman、Forman、Avila-Mireles、Zenzeri、Holmes の 2020 年の研究「Investigating the Muscular and Kinematic Responses to Sudden Wrist Perturbations During a Dynamic Tracking Task」です。

【やったこと】
左の図は論文の Figure 1 で、手首を動かすロボット（WristBot）に前腕を乗せ、前腕に電極を付けている様子です。
12 人に、このロボットで手首を ±40° 動かす追従課題をしてもらい、その途中でロボットが手首を急に押します。押すタイミングを前もって知らせる条件と、知らせない条件があります。上肢の 8 つの筋の筋電を測りました。

【わかったこと】
押されると分かっているとき、その直前から筋が強く働いて、手首のぶれが 30 % 減りました。見ていたのは、押される 0.2〜0.1 秒前などの区間です。また、どの条件でも伸筋側の働きが大きく、伸筋は手首を安定させる役割だと考えられています。

【ひとことで】
来ると分かっていると、その直前から固めて備える、ということです。前のページが「何のために固めるか（正確さのため）」なら、このページは「いつから固めるか（0.2 秒前ごろから）」です。

【今回との関係（6・7 ページあわせて）】
2 本をあわせると、「エイムで正確にクリックするために、手首を前もって固めているのでは？」という仮説になります。ただ、今回の山はそういう形ではありませんでした。前腕の伸筋側の山は幅が約 45 ms しかなく、そのあとすぐ、ふだんの大きさ近く（1.1 倍）まで戻っています。屈筋側もほとんど上がっていません（1.12 倍）。固めているなら、伸ばす筋と曲げる筋の両方が、クリックまで高いまま続くはずです。なので、6・7 ページは「この可能性も調べたけれど、データの形が合わなかった」という役割です。
""",
    "lit_dennerlein": """
5 本目は、Dennerlein、Mote Jr、Rempel の 1998 年の研究「Control strategies for finger movement during touch-typing: the role of the extrinsic muscles during a keystroke」です。

【やったこと】
熟練した 10 人にタイピングしてもらい、人差し指を動かす前腕の筋の筋電を、針の電極で測りました。指先の動きと、キーにかかる力も測っています。

【わかったこと】
1 回キーを押すと、筋電の山が 3 つ出ました。まず伸筋で指を持ち上げ、次に屈筋で押し下げ、最後にまた伸筋で指をキーから離します。
左の図は論文の Fig. 4 で、10 人それぞれの山の時刻です。横軸は、指がキーの底に当たった時刻を 0 秒にしています。灰色が伸筋、黒が屈筋です。1 つ目の伸筋の山（指を持ち上げる）は、0.08〜0.13 秒前に終わっていて、始まりは図の左端（0.15 秒前）より前でした。屈筋は、キーに触れる約 50 ms 前から働き始めます。

【今回との関係】
マウスのクリックでも、押す前に指を少し持ち上げているなら、伸筋側に先に山が出るはずです。今回、山が出たのは伸筋側で、屈筋側の小さな山はそれより少し後でした。順番は合っています。しかも、持ち上げる伸筋の山は、押す 0.15 秒以上前から出ています。押す筋電（数十 ms 前）だけを見ると 0.28 秒は早すぎましたが、指を持ち上げる伸筋の山なら、0.28 秒前に出ていてもおかしくないかもしれません。ただ、タイピングとマウスでは指の動きが違い、マウスでクリック前に指を持ち上げているかは分かりません。
""",
    "early": """
ここからが、わかったことです。

文献の時間と、今回の山を並べました。横軸はクリック（Aoki は手首の動き出し、Dennerlein は指がキーに当たった時刻）からの時間で、右端の縦線がクリックです。

灰色が文献です。押すための筋電は、クリックの約 55 ms 前（帯は ± 23 ms）。手首を速く動かす前の腕の筋は、50〜60 ms 前。指を持ち上げる伸筋の山は、0.08〜0.13 秒前に終わり、始まりは 0.15 秒より前（薄い部分。正確には分からない）です。

オレンジが今回の山です。点が 390 回の中央値の −276 ms、帯は半分が入る範囲（−288〜−257 ms）です。

押すための筋電としては、0.28 秒前は約 5 倍早く、早すぎます。ただ、指を持ち上げる伸筋の山だとすると、始まりが 0.15 秒より前なので、届くかもしれません。
""",
    "stable": """\n次に、この山が毎回どこに出ているかです。クリック 1 回ずつで、山の位置を数えました（クリックの 0.45〜0.1 秒前で一番大きいところ）。

390 回のうち 70 % が、−300〜−250 ms の 50 ms の幅に入っていました。回ごとの中央値は、5 回とも −268〜−282 ms で、差は 14 ms しかありません。1 回のプレイの前半と後半で比べても、位置は変わりませんでした。

人がエイムしてクリックするとき、狙いが定まってからクリックまでの時間は、先週の分析で 0.3〜0.5 秒くらいと、毎回ばらばらでした。それなのに、筋電の山は、クリックからぴったり同じ時間前に出ています。

右のほうの −200〜−100 ms にも、1 割半ほど別のまとまりがあります。これが何なのかは、まだ分かっていません。

【補足】回ごとの中央値は −277、−275、−282、−268、−278 ms。前半と後半は、1 回目 −288 / −280、2 回目 −282 / −280、3 回目 −292 / −284、4 回目 −288 / −280、5 回目 −280 / −276 ms です。
""",
    "cause": """\nここまでをもとに、原因の候補を整理しました。

左の 2 つは消えました。

1 つは、標本化周波数のずれです。筋電の 1 秒あたりのサンプル数が、決めた値と少しずれていると、時間がたつほどずれが大きくなります。でも、前半と後半で山の位置が変わらないので、違います。

もう 1 つは、機器の中の遅れです。筋電を別のソフトで取るときのメーカー側の解説（ADInstruments のサポート記事）に、古い Trigno のセンサーではアナログ出力の筋電が 48 ms 遅れる、と書いてありました。今使っている Avanti というセンサーの値は書いてありません。大事なのは向きで、機器の中で遅れると、筋電は実際より後ろにずれて記録されます。今回は前にずれているので、説明になりません。

右の 2 つが残りました。

A は、記録開始の遅れです。今は、筋電の 0 秒を「記録開始の命令が返った瞬間」にしています。もし、実際にセンサーがサンプルを取り始めるのが、それより約 0.23 秒遅いと、筋電の時刻がすべて 0.23 秒早くつきます。マウスの時刻は正しいので、筋電の山だけがクリックより早く見えます。毎回の遅れはほぼ同じはずなので、山が毎回同じ位置に出ることとよく合います。0.23 秒戻すと、山はクリックの約 50 ms 前に来て、Chopra さんの値と合います。

B は、クリックの前に指を持ち上げる動きです。タイピングでは、押す 0.15 秒以上前から伸筋で指を持ち上げていました。今回の山が出たのも伸筋側なので、合う点があります。ただ、マウスのクリックで指を持ち上げているかは分かりません。手首を固める動き（6・7 ページ）は、山がすぐ戻るので外しました。

今週は計測系が使えなかったので、A と B のどちらかはまだ決められていません。

【補足】11 月に決めた「マウスの記録を筋電より少し先に始める」は、原因ではありません。ずらした分は記録の時刻から引いていて、先週のデータでは ±0.5 ms 以内でした。
""",
    "next": """\n次やることです。研究室で、筋電とクリックのずれを直接測って、A か B かを決めます。

1 つ目は、今週コードに足した時刻を見ることです。記録開始の命令を出してから、最初のデータが届くまで何秒かかったかが、記録に残るようにしました。これが約 0.2 秒なら、A の有力な手がかりになります。ただ、センサーの中の遅れまでは分からないので、これだけでは決めません。

2 つ目は、センサーを指でたたくと同時にクリックすることです。この動きなら、筋電とクリックは本当に同時に起きます。記録でもそろっていれば A ではなく、筋電が 0.2 秒ほど早く出れば A です。

A なら、ずれの分を直す方法を決めて、先週のデータを直して見直します。B なら、0.28 秒前の動きが何なのかを調べます。

そのうえで、M2 の残り（センサーを直に貼る、マウスの設定、録画、回ごとの一覧）を進めます。
""",
    "summary": """\nまとめです。

大きな目標の M2「毎回取れる形になる」は、今週は計測系が使えず、内訳は進んでいません。期限を 1/14 に延ばしました。

小さな目標の「クリック前の山の原因を考える」は、文献を調べた結果、押すための筋電は数十 ms 前に出るので、今回の 0.28 秒前は早すぎることが分かりました。ただ、タイピングでは押す 0.15 秒以上前から伸筋で指を持ち上げていて、これなら今回の山に届くかもしれません。原因は、記録開始の遅れと、指を持ち上げる動きの 2 つに絞りました。次の研究室で、ずれを直接測って決めます。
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
