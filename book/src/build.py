"""Ghép giáo trình thành MỘT file HTML.

Chạy (từ thư mục repo):  python -I book/src/build.py
Kết quả: book/rust-embedded-book.html

Nguồn:
  book/src/head.html            CSS, biểu tượng, bộ mô phỏng SIM
  book/src/chapters/front.html  bìa + lời nói đầu
  book/src/chapters/chNN.html   chương NN (NN = 01..22), mỗi file một <section class="chapter">
  book/src/chapters/app-a.html  phụ lục A (cài đặt)
  book/src/data/chNN.json       {"errors":[...], "terms":[...]} cho phụ lục B, C
"""
import html
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.dirname(HERE)
CH = os.path.join(HERE, "chapters")
DATA = os.path.join(HERE, "data")
OUT = os.path.join(BOOK, "rust-embedded-book.html")

PARTS = [
    ("I", "Làm quen với Rust", "Cài đặt, in ra màn hình, kiểu dữ liệu, an toàn bộ nhớ và viết test ngay từ đầu.", range(1, 6)),
    ("II", "Mượn, sở hữu và điều khiển luồng", "Tham chiếu, rẽ nhánh, chuỗi, ownership và vòng lặp: phần làm nên khác biệt của Rust.", range(6, 11)),
    ("III", "Tự tạo kiểu dữ liệu", "Tuple, struct, enum và các collection Vec, HashMap.", range(11, 15)),
    ("IV", "Viết code chắc chắn", "Xử lý lỗi, generic, lifetime, trait, closure và iterator.", range(15, 20)),
    ("V", "Tổ chức và nâng cao", "Module và crate, smart pointer, macro.", range(20, 23)),
]


def rd(p):
    with io.open(p, encoding="utf-8") as f:
        return f.read()


def chapter_meta(src, num):
    m = re.search(r'<section[^>]*class="chapter"[^>]*>', src)
    tag = m.group(0) if m else ""
    title = re.search(r'data-title="([^"]*)"', tag)
    subs = re.findall(r'<h2 id="([^"]+)"><small>([^<]*)(?:<i>[^<]*</i>)?</small>(.*?)</h2>', src, re.S)
    subs = [(i, n.strip(), html.unescape(re.sub(r"<[^>]+>", "", t)).strip()) for i, n, t in subs]
    return {"id": f"ch{num:02d}", "title": html.unescape(title.group(1)) if title else f"Chương {num}", "subs": subs}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    head = rd(os.path.join(HERE, "head.html"))
    parts_html, toc = [], []

    front = os.path.join(CH, "front.html")
    if os.path.exists(front):
        parts_html.append(rd(front))
        toc.append('<li><a href="#front">Lời nói đầu</a></li>')

    for pid, pname, pdesc, rng in PARTS:
        parts_html.append(f'<div class="partban" id="part-{pid}"><div class="page"><div class="pn">Phần {pid}</div><h2>{pname}</h2><p>{pdesc}</p></div></div>')
        toc.append(f'<li class="part">PHẦN {pid} · {pname.upper()}</li>')
        for n in rng:
            p = os.path.join(CH, f"ch{n:02d}.html")
            if os.path.exists(p):
                src = rd(p)
                meta = chapter_meta(src, n)
            else:
                src = f'<section class="chapter" id="ch{n:02d}" data-title="Chương {n}"><div class="band"><div class="page"><div class="pending">Chương {n} đang được soạn.</div></div></div></section>'
                meta = {"id": f"ch{n:02d}", "title": f"Chương {n}", "subs": []}
            parts_html.append(src)
            sub = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, _, t in meta["subs"])
            toc.append(f'<li><a href="#{meta["id"]}"><b>{n}</b>{html.escape(meta["title"])}</a>' + (f'<ol class="sub" hidden>{sub}</ol>' if sub else "") + "</li>")

    # Phụ lục
    toc.append('<li class="part">PHỤ LỤC</li>')
    app_a = os.path.join(CH, "app-a.html")
    if os.path.exists(app_a):
        parts_html.append(rd(app_a))
        toc.append('<li><a href="#app-a"><b>A</b>Cài đặt môi trường</a></li>')

    errors, terms = {}, {}
    if os.path.isdir(DATA):
        for fn in sorted(os.listdir(DATA)):
            if not fn.endswith(".json"):
                continue
            try:
                d = json.loads(rd(os.path.join(DATA, fn)))
            except Exception as e:  # noqa: BLE001
                print("BỎ QUA", fn, e, file=sys.stderr)
                continue
            for e in d.get("errors", []):
                errors.setdefault(e["code"], e)
            for t in d.get("terms", []):
                terms.setdefault(t["en"].lower(), t)

    def link(w):
        return f' <a href="#{html.escape(w)}">→</a>' if w else ""

    rows = "".join(
        f'<tr><td><code>{html.escape(c)}</code></td><td>{html.escape(e.get("msg", ""))}</td><td>{html.escape(e.get("hint", ""))}{link(e.get("where"))}</td></tr>'
        for c, e in sorted(errors.items())
    )
    parts_html.append(
        '<section class="chapter" id="app-b"><div class="band"><div class="page"><div class="num">Phụ lục B</div><h1>Tra cứu mã lỗi compiler</h1>'
        '<p>Gặp lỗi lạ? Tìm mã ở đây, đọc gợi ý sửa, rồi bấm → để về đúng chỗ sách giải thích.</p>'
        f'<div class="scroll"><table><tr><th>Mã</th><th>Thông báo</th><th>Thường do đâu, sửa thế nào</th></tr>{rows}</table></div></div></div></section>'
    )
    toc.append('<li><a href="#app-b"><b>B</b>Tra cứu mã lỗi</a></li>')

    trow = "".join(
        f'<tr><td><b>{html.escape(t["en"])}</b></td><td>{html.escape(t.get("vi", ""))}</td><td>{html.escape(t.get("note", ""))}{link(t.get("where"))}</td></tr>'
        for _, t in sorted(terms.items())
    )
    parts_html.append(
        '<section class="chapter" id="app-c"><div class="band"><div class="page"><div class="num">Phụ lục C</div><h1>Thuật ngữ Anh – Việt</h1>'
        f'<div class="scroll"><table><tr><th>Tiếng Anh</th><th>Tiếng Việt</th><th>Ghi chú</th></tr>{trow}</table></div></div></div></section>'
    )
    toc.append('<li><a href="#app-c"><b>C</b>Thuật ngữ Anh – Việt</a></li>')

    nav = (
        '<nav class="toc" aria-label="Mục lục"><details id="tocd" open><summary>☰ Mục lục</summary>'
        '<div class="brand">Rust cho dân Embedded</div><div class="tag">Giáo trình nội bộ · khóa FastBit Rust</div>'
        f'<ol>{"".join(toc)}</ol></details></nav>'
    )
    tail = rd(os.path.join(HERE, "tail.js"))
    doc = head + '<div class="layout">' + nav + "<main>" + "\n".join(parts_html) + "</main></div><script>" + tail + "</script>"
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print(f"OK → {OUT} ({len(doc) // 1024} KB, {len(errors)} mã lỗi, {len(terms)} thuật ngữ)")


if __name__ == "__main__":
    main()
