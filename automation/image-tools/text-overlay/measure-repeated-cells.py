#!/usr/bin/env python3
"""Đo các khối lặp lại trong tệp HTML ghép chữ (ví dụ sáu ô nỗi đau) để soát chuẩn bố cục.

Cách dùng: python3 measure-repeated-cells.py <tệp overlay.html> <bộ chọn CSS> [rộng] [cao]
Ví dụ:    python3 measure-repeated-cells.py round-ten/ivory-gold-horizontal/overlay.html ".pain-card" 1600 900

Công cụ mở tệp bằng Chrome không giao diện, đo từng khối và báo:
- các khối có cùng rộng, cùng cao không (lệch tối đa 1 điểm ảnh);
- các khối cùng hàng có cùng mép trên, các khối cùng cột có cùng mép trái không;
- chữ trong mỗi khối có được căn giữa không (text-align và khoảng cách hai bên).
Mã thoát 0 khi đạt, 1 khi có điểm chưa đạt.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

MEASURE_SCRIPT = """
<script>
window.addEventListener('load', () => setTimeout(() => {
  const cells = [...document.querySelectorAll(%s)].map(element => {
    const box = element.getBoundingClientRect();
    const style = getComputedStyle(element);
    const children = [...element.children].map(child => {
      const range = document.createRange(); range.selectNodeContents(child);
      const textBox = range.getBoundingClientRect();
      return {left: textBox.left - box.left, right: box.right - textBox.right};
    });
    return {x: box.left, y: box.top, width: box.width, height: box.height,
            textAlign: style.textAlign, children};
  });
  const output = document.createElement('pre'); output.id = 'measure-result';
  output.textContent = JSON.stringify(cells); document.body.appendChild(output);
}, 800));
</script>
"""


def find_chrome():
    candidates = [os.environ.get("CHROME_BINARY", ""),
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  shutil.which("google-chrome") or "", shutil.which("chromium") or ""]
    for candidate in candidates:
        if candidate and os.access(candidate, os.X_OK):
            return candidate
    sys.exit("Không tìm thấy Chrome; đặt biến CHROME_BINARY.")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    html_path = pathlib.Path(sys.argv[1]).resolve()
    selector = sys.argv[2]
    width = sys.argv[3] if len(sys.argv) > 3 else "1600"
    height = sys.argv[4] if len(sys.argv) > 4 else "900"
    source = html_path.read_text(encoding="utf-8")
    probe = source.replace("</body>", MEASURE_SCRIPT % json.dumps(selector) + "</body>")
    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=html_path.parent, delete=False, encoding="utf-8") as handle:
        handle.write(probe)
        probe_path = handle.name
    try:
        dom = subprocess.run([find_chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                              f"--window-size={width},{height}", "--virtual-time-budget=4000",
                              "--allow-file-access-from-files", "--dump-dom", f"file://{probe_path}"],
                             capture_output=True, text=True, timeout=120).stdout
    finally:
        os.unlink(probe_path)
    start = dom.find('<pre id="measure-result">')
    if start < 0:
        sys.exit("Không đo được: không tìm thấy kết quả trong trang.")
    raw = dom[start + len('<pre id="measure-result">'):dom.find("</pre>", start)]
    cells = json.loads(raw.replace("&quot;", '"').replace("&amp;", "&"))
    if not cells:
        sys.exit(f"Không có khối nào khớp bộ chọn {selector}.")
    problems = []
    widths = [cell["width"] for cell in cells]
    heights = [cell["height"] for cell in cells]
    if max(widths) - min(widths) > 1:
        problems.append(f"Các khối không cùng rộng: {[round(value) for value in widths]}")
    if max(heights) - min(heights) > 1:
        problems.append(f"Các khối không cùng cao: {[round(value) for value in heights]}")
    for position_key, label in (("y", "mép trên của các khối cùng hàng"), ("x", "mép trái của các khối cùng cột")):
        groups = {}
        for cell in cells:
            groups.setdefault(round(cell[position_key] / 20), []).append(cell[position_key])
        for values in groups.values():
            if max(values) - min(values) > 1:
                problems.append(f"Lệch {label}: {[round(value) for value in values]}")
    for index, cell in enumerate(cells, 1):
        if cell["textAlign"] not in ("center", "-webkit-center"):
            problems.append(f"Khối {index}: chữ chưa căn giữa (text-align {cell['textAlign']})")
        for child in cell["children"]:
            if abs(child["left"] - child["right"]) > 4:
                problems.append(f"Khối {index}: chữ lệch, cách trái {round(child['left'])}, cách phải {round(child['right'])}")
    print(f"{len(cells)} khối: rộng {sorted({round(value) for value in widths})}, cao {sorted({round(value) for value in heights})}")
    for problem in problems:
        print("CHƯA ĐẠT:", problem)
    print("ĐẠT" if not problems else f"CHƯA ĐẠT {len(problems)} điểm")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
