# Giáo trình "Rust cho dân Embedded": quy ước viết chương

Mỗi chương là một **fragment HTML** trong `book/src/chapters/chNN.html` (NN = 01..22, Chương N = Section N của khóa).
`book/src/build.py` ghép tất cả thành `book/rust-embedded-book.html`. CSS, biểu tượng và bộ mô phỏng `SIM` nằm trong `book/src/head.html`; KHÔNG viết lại CSS trong chương.

**Mẫu chuẩn để bắt chước giọng văn và bố cục:** `book/ch21-box.html` (đã được người dùng duyệt). Đọc nó trước khi viết.

## Nguồn nội dung
- Note gốc: `notes/sectionNN-*.md` (code, output, lỗi compiler trong đó là THẬT, đã chạy). Code đầy đủ: `projects/sNN_*`, `exercises/sNN_*`.
- KHÔNG bịa output, KHÔNG bịa thông báo lỗi. Chỉ chép output/lỗi có trong note hoặc tự chạy lại crate (`cargo run -q -p <crate>` trong `TheRustProgrammingLanguage/`). Địa chỉ bộ nhớ trong mô phỏng nếu không lấy từ output thật thì ghi rõ "minh họa".
- Giữ đủ kiến thức quan trọng của mọi bài trong section (kể cả các mục "bổ sung" và đính chính bài giảng), nhưng viết lại cho dễ đọc. Bỏ: dòng "Slide: trang…", phần trùng lặp, quiz/bài tập lẻ của từng bài (gom lại cuối chương).
- Bài bị thiếu transcript (27, 104): ghi một dòng chú thích nhỏ ở chỗ tương ứng.

## Giọng văn (phong cách sách nhập môn kiểu "C For Dummies", tiếng Việt)
- Xưng "bạn", câu ngắn, thân thiện, có chút hài hước nhẹ. Người đọc: kỹ sư embedded C/C++ (ESP32, FreeRTOS, nRF), chưa biết Rust.
- Mỗi chương có **một hình ảnh ví von xuyên suốt** (vd Box = tủ gửi đồ). Mỗi khái niệm mới: vì sao cần → ví dụ nhỏ → chạy → "Chương trình chạy thế nào?" → bẫy.
- Thuật ngữ tiếng Anh giữ nguyên, giải thích lần đầu: "**ownership** (quyền sở hữu)".

## Khung chương (bắt buộc)
```html
<section class="chapter" id="chNN" data-title="Tên chương ngắn (tiếng Việt)">
<div class="band"><div class="page">
<div class="head"><span>Phần X · Tên phần</span><span>Udemy bài a–b</span></div>
<section class="opener">
  <div>
    <div class="num">Chương N</div>
    <h1>Tiêu đề vui, dễ nhớ</h1>
    <p class="orig">Tên section gốc tiếng Anh</p>
    <div class="inchap"><b>Trong chương này</b><ul><li>…4–6 dòng…</li></ul></div>
  </div>
  <figure><svg viewBox="…">…hình ví von…</svg><figcaption><b>Hình N-1.</b> …</figcaption></figure>
</section>
<section class="body">
  <p class="drop">Đoạn mở đầu kể chuyện…</p>
  <h2 id="chNN-1"><small>N.1 <i>· bài 28–29</i></small>Tiêu đề mục</h2>
  …
</section>
<div class="sim" id="chNN-sim1"></div>          <!-- mô phỏng đặt NGOÀI .body để rộng hết trang, hoặc trong .body (class sim tự trải 2 cột) -->
<script>{ const {rect,txt,arrow,line,region,cell,hlfill}=SIM; SIM.mount('chNN-sim1',{…}); }</script>
<section class="body"> …tiếp… </section>
<div class="foot"><span>Rust cho dân Embedded · Chương N</span><span>Tiếp theo: …</span></div>
</div></div>
</section>
```
- Phần phân theo Part: I = ch1–5 "Làm quen với Rust"; II = ch6–10 "Mượn, sở hữu và điều khiển luồng"; III = ch11–14 "Tự tạo kiểu dữ liệu"; IV = ch15–19 "Viết code chắc chắn"; V = ch20–22 "Tổ chức và nâng cao".
- Mọi `id` phải có tiền tố `chNN-` (vd `chNN-3`, `chNN-sim2`) để không trùng giữa các chương. h2 đúng dạng `<h2 id="chNN-k"><small>N.k <i>· bài x</i></small>Tiêu đề</h2>` (build.py đọc dạng này để làm mục lục).
- Cuối chương, theo thứ tự: `<h2>N.x Thử sức</h2>` (3–6 bài, mỗi bài `.try` có `.sol` Lời giải công khai + output thật), `<h2>N.y Tự kiểm tra</h2>` (6–10 câu `ol.quiz`, ngay sau là bảng đáp án), hộp `.remember` "Nhớ gì sau chương này" (lấy từ bảng Tổng kết Section).

## Thành phần có sẵn (class CSS)
| Thành phần | HTML |
|---|---|
| Listing | `<div class="lcap">Listing N-k <span>projects/…/main.rs</span></div><pre><code>…code đã escape…</code></pre>` |
| Lệnh + output | `<p class="run">Chạy thử:</p><pre class="term"><code><span class="pr">$</span> cargo run -q -p …\n…output…</code></pre>` (dòng cần chú ý: `<span class="hl">`) |
| Lỗi compiler | `<pre class="err"><code><span class="e">error[E0382]</span>: …</code></pre>` |
| Ghi chú gạch đầu dòng | `<ul class="notes"><li>…</li></ul>`; danh sách thường: `ul.plain`/`ol.plain` |
| Hộp có biểu tượng lề | `<div class="rail"><svg><use href="#i-c"/></svg>Góc C</div><div class="box c"><div class="t">Tiêu đề</div><p>…</p></div>` |
| Biểu tượng | `#i-c` Góc C (box c) · `#i-chip` Góc Embedded (box) · `#i-warn` Cảnh báo (box w) · `#i-pin` Ghi nhớ (box r) · `#i-tip` Mẹo (box tip) · `#i-tech` Chuyện kỹ thuật (dùng `div.side` thay box) · `#i-fix` Đính chính bài giảng (box fix) |
| Bảng | `<div class="scroll"><table>…</table></div>` (luôn bọc .scroll) |
| Biểu đồ thanh | `.bars > .bar` (xem ch21-box.html) |
| Hình tĩnh | `<figure><div class="figwrap"><svg viewBox="0 0 W H">…</svg></div><figcaption><b>Hình N-k.</b> …</figcaption></figure>`; chữ trong SVG ≥ 12 đơn vị; dùng `var(--acc)`, `var(--blue)`, `var(--ink)`, `var(--mute)`, `var(--tint)`, `var(--rule)`, `var(--bg)` để có chế độ tối |
| Thử sức | `<div class="try"><div class="t">✎ Thử sức N-k: …</div><p>đề</p><div class="sol">Lời giải</div><pre><code>…</code></pre><pre class="term"><code>…</code></pre></div>` |

**Escape HTML**: trong `<pre><code>` và văn bản, `<` → `&lt;`, `>` → `&gt;`, `&` → `&amp;` (vd `Box&lt;T&gt;`, `&amp;str`). Code KHÔNG cần tự tô màu: tail.js tự tô cú pháp Rust (đừng thêm span vào code thường).

## Mô phỏng tương tác (SIM.mount) — điểm nhấn của sách
Mỗi chương **1–3 mô phỏng bấm từng bước** cho cơ chế khó hình dung (bộ nhớ stack/heap, move/borrow, vòng lặp chạy từng vòng, match chọn nhánh, iterator kéo từng phần tử, lỗi borrow checker xảy ra ở đâu, module tree…). Thêm 2–4 hình SVG tĩnh mỗi chương.
```js
SIM.mount('chNN-sim1', {
  title: 'Mô phỏng N-1 · …', sub: 'phụ đề ngắn',
  W: 600, H: 300,                       // viewBox; vẽ trong 0..W, 0..H (svg tự min-width 520px + cuộn ngang)
  code: ['fn main() {', '    let s = …;', '}'],   // dòng code bên trái (text thô, không escape)
  bg: (s, i) => region(20,40,230,240,'STACK') + region(330,40,250,240,'HEAP'),  // vẽ chung mọi bước (tùy chọn)
  steps: [
    { l: 2, t: 'Tên bước', x: 'Giải thích 1–2 câu', out: 'output in ra tới bước này (tùy chọn)',
      d: () => cell(40,70,200,58,'s: String','ptr …',{hl:1}) + arrow(240,99,400,112) },
  ]
});
```
Hàm vẽ: `rect(x,y,w,h,{fill,stroke,sw,dash,op,rx})`, `txt(x,y,s,{fs,a:'middle',w:600,c:'var(--acc)',op,cls:'lab'})`, `arrow(x1,y1,x2,y2,color,{dash})` (đường cong ngang), `line(x1,y1,x2,y2,color,{dash,head:false})` (đường thẳng có mũi tên), `region(x,y,w,h,label)` (vùng nền có nhãn), `cell(x,y,w,h,nhãnTrên,giáTrị,{hl,dead,deadText,c,vc,vfs,dash})` (ô biến/ô nhớ; `dead` = gạch chéo xám, ví dụ sau khi move), `hlfill(color)`. `l` có thể là mảng dòng `[2,3]`. Mỗi `<script>` bọc trong `{ }`; chỉ dùng chuỗi thường trong `txt` (tự escape).

## Dữ liệu cho phụ lục
Ghi thêm `book/src/data/chNN.json`:
```json
{"errors":[{"code":"E0382","msg":"borrow of moved value","hint":"Dùng biến sau khi đã move. Clone, hoặc mượn & thay vì move.","where":"chNN-3"}],
 "terms":[{"en":"ownership","vi":"quyền sở hữu","note":"mỗi giá trị có đúng một chủ","where":"chNN-2"}]}
```
Mã lỗi: chỉ những mã xuất hiện thật trong chương. Thuật ngữ: 5–15 từ quan trọng của chương.

## Tự kiểm tra trước khi báo xong
1. `python -I book/src/build.py` chạy được (từ thư mục `TheRustProgrammingLanguage`).
2. Kiểm tra fragment hợp lệ: thẻ đóng mở khớp (có thể dùng `python -I -c "import html.parser"` để parse thử), không còn `<` chưa escape trong code, các `id` có tiền tố `chNN-`.
3. Chạy cú pháp JS: không có node trên máy, nên viết JS cẩn thận, chỉ dùng các hàm SIM ở trên, chuỗi dùng dấu nháy đơn/backtick đúng cặp.
4. KHÔNG sửa head.html, tail.js, build.py, ch21-box.html, notes/, projects/. KHÔNG commit.
