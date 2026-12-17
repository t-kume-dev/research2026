"""修論の下書き（TeX）を、LaTeX なしで読める PDF にする（確認用の簡易版）。

    python docs/thesis/preview.py

    python docs/thesis/preview.py --sort-refs   # refs.tex を本文で初めて引用した順に並べ替えてから作る

main.tex の \\input の順に章を読み、見出し・箇条書き・太字・引用番号・【要確認】・画像の予定場所だけを HTML にして、
Edge（なければ Chrome）で PDF に印刷する。出力は docs/thesis/preview.pdf（Git の管理外）。
本番の見た目は Overleaf（LuaLaTeX）で確かめること。数式や図は変換しない。
"""
import html
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"]


def strip_comments(s: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in s.splitlines())


FIGS: dict = {}  # ラベル → "2.1" など（本文を読む前に数える）


def inline(s: str, cites: dict) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\\ref\{([^}]*)\}", lambda m: FIGS.get(m.group(1), "?"), s)
    s = re.sub(r"\\cite\{([^}]*)\}", lambda m: "[" + ",".join(str(cites.get(k.strip(), "?")) for k in m.group(1).split(",")) + "]", s)
    s = re.sub(r"\\kakunin\{([^}]*)\}", r'<span class="todo">【\1】</span>', s)
    s = re.sub(r"\\textbf\{([^}]*)\}", r"<b>\1</b>", s)
    s = re.sub(r"\\url\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\textit\{([^}]*)\}", r"<i>\1</i>", s)
    s = s.replace("{\\o}", "ø").replace("{\\O}", "Ø")
    s = s.replace("--", "–").replace("\\\\", "<br>").replace("\\&", "&amp;")
    return s


def body_html(tex: str, cites: dict, counters: dict) -> str:
    out, para = [], []

    def flush():
        if para:
            text = para[0]
            for nxt in para[1:]:  # 日本語どうしの改行はつなげる（LaTeX と同じく空白を入れない）
                text += ("" if ord(text[-1]) > 0x2E7F or ord(nxt[0]) > 0x2E7F else " ") + nxt
            out.append("<p>" + inline(text, cites) + "</p>")
            para.clear()

    for raw in strip_comments(tex).splitlines():
        line = raw.strip()
        if not line:
            flush(); continue
        m = re.match(r"\\figplaceholder\{(.*)\}\{([^}]*)\}$", line)
        if m:
            flush()
            out.append(f'<div class="fig"><div class="box">画像の予定場所（後で差し替え）</div>'
                       f'<div class="cap">図{FIGS.get(m.group(2), "?")}　{inline(m.group(1), cites)}</div></div>')
            continue
        m = re.match(r"\\(chapter|section|subsection)\{(.*)\}$", line)
        if m:
            flush()
            kind, title = m.groups()
            if kind == "chapter":
                counters.update(ch=counters["ch"] + 1, sec=0, sub=0)
                out.append(f'<h1>第{counters["ch"]}章　{inline(title, cites)}</h1>')
            elif kind == "section":
                counters.update(sec=counters["sec"] + 1, sub=0)
                out.append(f'<h2>{counters["ch"]}.{counters["sec"]}　{inline(title, cites)}</h2>')
            else:
                counters["sub"] += 1
                out.append(f'<h3>{counters["ch"]}.{counters["sec"]}.{counters["sub"]}　{inline(title, cites)}</h3>')
            continue
        if re.match(r"\\begin\{(itemize|enumerate)\}", line):
            flush(); out.append("<ul>" if "itemize" in line else "<ol>"); continue
        if re.match(r"\\end\{(itemize|enumerate)\}", line):
            flush(); out.append("</li></ul>" if "itemize" in line else "</li></ol>"); continue
        if line.startswith("\\item"):
            flush()
            prev = out[-1] if out else ""
            out.append(("" if prev in ("<ul>", "<ol>") else "</li>") + "<li>" + inline(line[5:].strip(), cites))
            continue
        if out and out[-1].startswith(("<li>", "</li><li>")) and not para:
            out[-1] += " " + inline(line, cites); continue
        para.append(line)
    flush()
    return "\n".join(out)


def refs_html(tex: str):
    tex = strip_comments(tex)
    items = re.split(r"\\bibitem\{([^}]*)\}", tex.split("\\begin{thebibliography}{99}")[1].split("\\end{thebibliography}")[0])
    cites, rows = {}, []
    for n, (key, text) in enumerate(zip(items[1::2], items[2::2]), 1):
        cites[key] = n
        rows.append(f"<li value='{n}'>{inline(' '.join(text.split()), {})}</li>")
    return cites, "<h1>参考文献</h1><ol class='refs'>" + "\n".join(rows) + "</ol>"


def chapter_names(main_tex: str) -> list[str]:
    return [n for n in re.findall(r"\\input\{([^}]*)\}", main_tex) if n != "refs"]


def sort_refs(main_tex: str) -> None:
    """refs.tex の \\bibitem を、本文で初めて \\cite した順に並べ替える（先輩の修論と同じ番号の付け方）。"""
    order = []
    for name in chapter_names(main_tex):
        for group in re.findall(r"\\cite\{([^}]*)\}", strip_comments((HERE / f"{name}.tex").read_text(encoding="utf-8"))):
            for k in group.split(","):
                if k.strip() not in order:
                    order.append(k.strip())
    path = HERE / "refs.tex"
    src = path.read_text(encoding="utf-8")
    head, rest = src.split("\\begin{thebibliography}{99}")
    body, tail = rest.split("\\end{thebibliography}")
    parts = re.split(r"(?=\\bibitem\{)", body)
    items = {re.match(r"\\bibitem\{([^}]*)\}", p).group(1): p.strip() for p in parts if p.startswith("\\bibitem")}
    keys = [k for k in order if k in items] + [k for k in items if k not in order]
    path.write_text(head + "\\begin{thebibliography}{99}\n\n" + "\n\n".join(items[k] for k in keys) + "\n\n\\end{thebibliography}" + tail,
                    encoding="utf-8")
    unused = [k for k in items if k not in order]
    print("refs.tex を引用順に並べ替えた" + (f"（本文で引用していない：{', '.join(unused)}）" if unused else ""))


def main():
    import sys
    main_tex = strip_comments((HERE / "main.tex").read_text(encoding="utf-8"))
    if "--sort-refs" in sys.argv:
        sort_refs(main_tex)
    for ch, name in enumerate(chapter_names(main_tex), 1):
        labels = re.findall(r"\\figplaceholder\{.*\}\{([^}]*)\}", (HERE / f"{name}.tex").read_text(encoding="utf-8"))
        FIGS.update({lab: f"{ch}.{n}" for n, lab in enumerate(labels, 1)})
    title = re.search(r"\\title\{(.*)\}\n", main_tex).group(1)
    title = re.sub(r"\{\\(large|normalsize) ([^}]*)\}", r"<small>\2</small>", title)
    inputs = chapter_names(main_tex)
    cites, refs = refs_html((HERE / "refs.tex").read_text(encoding="utf-8"))
    counters = {"ch": 0, "sec": 0, "sub": 0}
    chapters = [body_html((HERE / f"{name}.tex").read_text(encoding="utf-8"), cites, counters)
                for name in inputs if name != "refs"]
    page = f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 22mm 20mm; }}
body {{ font-family: "Yu Mincho", "MS Mincho", serif; font-size: 10.5pt; line-height: 1.75; color: #111; }}
.title {{ text-align: center; font-size: 17pt; font-weight: bold; margin: 30mm 0 6mm; line-height: 1.5; }}
.title small {{ display: block; font-size: 12pt; font-weight: normal; }}
.note {{ text-align: center; color: #666; font-size: 9pt; margin-bottom: 20mm; }}
h1 {{ font-family: "Yu Gothic", sans-serif; font-size: 15pt; margin: 0 0 8mm; break-before: page; }}
h2 {{ font-family: "Yu Gothic", sans-serif; font-size: 12.5pt; margin: 7mm 0 2mm; }}
h3 {{ font-family: "Yu Gothic", sans-serif; font-size: 11pt; margin: 5mm 0 1mm; }}
p {{ text-indent: 1em; margin: 0 0 1mm; text-align: justify; }}
li {{ margin-bottom: 1mm; }}
.todo {{ color: #C00000; }}
.fig {{ margin: 5mm auto; text-align: center; break-inside: avoid; }}
.fig .box {{ width: 70%; height: 45mm; margin: 0 auto; border: 1px solid #888; color: #999; display: flex; align-items: center; justify-content: center; }}
.fig .cap {{ font-size: 9.5pt; margin-top: 2mm; }}
.refs {{ font-size: 9.5pt; line-height: 1.5; }} .refs li {{ margin-bottom: 2mm; }}
</style></head><body>
<div class="title">{inline(title.replace('<small>', '@@S').replace('</small>', '@@E'), cites).replace('@@S', '<small>').replace('@@E', '</small>')}</div>
<div class="note">確認用の簡易 PDF（TeX から自動変換）。本番の体裁は Overleaf で確認する</div>
{''.join(chapters)}
{refs}
</body></html>"""
    out_html = HERE / "preview.html"
    out_html.write_text(page, encoding="utf-8")
    browser = next(b for b in BROWSERS if Path(b).exists())
    out_pdf = HERE / "preview.pdf"
    subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out_pdf}", out_html.as_uri()], check=True, capture_output=True, timeout=60)
    out_html.unlink()
    print("saved", out_pdf)


if __name__ == "__main__":
    main()
