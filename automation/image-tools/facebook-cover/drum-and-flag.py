"""Hoạ tiết bản sắc Việt cho ảnh bìa: mặt trống đồng Ngọc Lũ thật đổi màu đồng, và cờ Việt Nam bay uốn lượn.

Mặt trống không tự vẽ phỏng (David 05/12/2026: "đã sử dụng hoạ tiết thì phải lấy chính xác hoạ tiết trống đồng").
Nguồn: bản vẽ vector mặt trống Ngọc Lũ trên Wikimedia Commons, tác giả Ebaychatter0, giấy phép CC BY-SA 3.0
(https://commons.wikimedia.org/wiki/File:Trong_Dong_Ngoc_Lu.svg). Khi đăng ảnh bìa có mặt trống, ghi nguồn này trong mô tả ảnh.
Tệp nguồn không đưa lên repo; lệnh drum tự tải về khi chưa có (David đã cho phép tải ngày 05/12/2026).

Cách dùng:
  python3 drum-and-flag.py drum <thư mục nguồn> <màu, ví dụ #C8925E> <tệp ra .svg>
  python3 drum-and-flag.py flag <tệp ra .png> [chiều rộng vải] [biên độ sóng] [số sóng] [pole|no-pole]
Thẻ chứa hoạ tiết trong mẫu ảnh bìa phải có lớp "background" để công cụ đo chữ bỏ qua.
"""
import math
import pathlib
import re
import sys
import urllib.request

DRUM_SOURCE_URL = "https://commons.wikimedia.org/wiki/Special:FilePath/Trong_Dong_Ngoc_Lu.svg"
DRUM_SOURCE_NAME = "ngoc-lu-drum.svg"


def recolor_drum(source_folder, color, output_path):
    """Đổi mọi màu nét và màu tô của mặt trống sang một màu đồng duy nhất, giữ nguyên hình nét gốc."""
    source_path = pathlib.Path(source_folder) / DRUM_SOURCE_NAME
    if not source_path.exists():
        source_path.parent.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(DRUM_SOURCE_URL, headers={"User-Agent": "cover-design-script/1.0"})
        source_path.write_bytes(urllib.request.urlopen(request, timeout=60).read())
    text = source_path.read_text(encoding="utf-8")
    if "<script" in text or "onload" in text:
        raise SystemExit("Tệp nguồn mặt trống có mã chạy, dừng lại để kiểm tra.")
    text = re.sub(r"(fill|stroke):#[0-9a-fA-F]{6}", lambda match: f"{match.group(1)}:{color}", text)
    text = re.sub(r'(fill|stroke)="#[0-9a-fA-F]{3,6}"', lambda match: f'{match.group(1)}="{color}"', text)
    text = text.replace("opacity:0.38829597", "opacity:0.9")  # ngôi sao giữa mặt trống hiện rõ như trên trống thật
    closing = text.rstrip().rfind("</svg>")
    text = text[:closing] + geometric_bands(color) + "\n</svg>\n"
    pathlib.Path(output_path).write_text(text, encoding="utf-8")


def geometric_bands(color, center_x=498.9, center_y=498.4):
    """Bản vẽ nguồn chỉ có các vành hình người, nhà sàn, hươu và chim Lạc; mặt trống Ngọc Lũ thật còn các vành
    hoa văn hình học: vạch răng lược và vòng tròn có chấm giữa nối tiếp nhau. Hàm này vẽ các vành đó vào hai
    khoảng trống của bản vẽ nguồn (bán kính 140–200 quanh ngôi sao và 420–490 ngoài vành chim), không đè lên nét gốc."""
    parts = [f'<g fill="none" stroke="{color}" stroke-width="1.2">']

    def ring(radius):
        parts.append(f'<circle cx="{center_x}" cy="{center_y}" r="{radius}"/>')

    def comb(inner_radius, outer_radius, count):
        for index in range(count):
            angle = 2 * math.pi * index / count
            parts.append(f'<line x1="{center_x + inner_radius * math.cos(angle):.1f}" y1="{center_y + inner_radius * math.sin(angle):.1f}" '
                         f'x2="{center_x + outer_radius * math.cos(angle):.1f}" y2="{center_y + outer_radius * math.sin(angle):.1f}"/>')

    def circle_chain(radius, small_radius):
        count = int(2 * math.pi * radius / (2 * small_radius + 2))
        for index in range(count):
            angle = 2 * math.pi * index / count
            x, y = center_x + radius * math.cos(angle), center_y + radius * math.sin(angle)
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{small_radius}"/>'
                         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="{color}" stroke="none"/>')

    ring(141); comb(141, 157, 180); ring(158); circle_chain(173, 8.5); ring(189); comb(189, 199, 150)
    ring(422); comb(422, 438, 240); ring(440); circle_chain(453, 9.5); ring(467); comb(467, 482, 260); ring(484)
    parts.append('</g>')
    return "\n".join(parts)


def star_polygon(center_x, center_y, outer_radius):
    points = []
    for index in range(10):
        radius = outer_radius if index % 2 == 0 else outer_radius * 0.382
        angle = math.radians(-90 + index * 36)
        points.append((center_x + radius * math.cos(angle), center_y + radius * math.sin(angle)))
    return points


def waving_flag(output_path, width=600, amplitude=34, waves=1.7, with_pole=True):
    """Cờ đỏ sao vàng tỉ lệ 3:2, màu chuẩn đỏ #DA251D và vàng #FFFF00, xuất PNG nền trong suốt.
    Vẽ lá cờ phẳng gấp ba lần cỡ ra, rồi dịch từng cột điểm ảnh theo sóng: ngôi sao uốn theo vải,
    biên độ tăng dần về phía mép bay, mỗi cột được làm sáng hoặc tối theo độ dốc sóng để thành nếp vải."""
    from PIL import Image, ImageDraw
    scale = 3
    flag_width = int(width * scale)
    flag_height = int(flag_width * 2 / 3)
    flat = Image.new("RGB", (flag_width, flag_height), "#DA251D")
    ImageDraw.Draw(flat).polygon(star_polygon(flag_width / 2, flag_height / 2, flag_height * 0.30), fill="#FFFF00")
    pole_space = int((28 if with_pole else 0) * scale)
    margin = int(amplitude * scale * 1.3 + 8 * scale)
    canvas_height = flag_height + 2 * margin + (int(120 * scale) if with_pole else 0)
    canvas = Image.new("RGBA", (flag_width + pole_space + 4 * scale, canvas_height), (0, 0, 0, 0))
    white = Image.new("RGB", (1, flag_height), "#FFFFFF")
    black = Image.new("RGB", (1, flag_height), "#000000")
    for x in range(flag_width):
        progress = x / flag_width
        phase = 2 * math.pi * waves * progress
        envelope = 0.15 + 0.85 * progress
        offset = amplitude * scale * envelope * math.sin(phase)
        slope = math.cos(phase) * envelope
        squeeze = 1 - 0.06 * envelope * abs(math.sin(phase + 0.6))
        column = flat.crop((x, 0, x + 1, flag_height))
        column = Image.blend(column, white if slope > 0 else black, min(0.32, abs(slope) * 0.28))
        column_height = max(1, int(flag_height * squeeze))
        column = column.resize((1, column_height))
        top = int(margin + offset + (flag_height - column_height) / 2)
        canvas.paste(column, (pole_space + x, top))
    if with_pole:
        draw = ImageDraw.Draw(canvas)
        draw.rounded_rectangle((8 * scale, 6 * scale, 15 * scale, canvas_height - 6 * scale), radius=4 * scale, fill="#B08A5E")
        draw.ellipse((4 * scale, 0, 19 * scale, 15 * scale), fill="#D8B27A")
    canvas = canvas.resize((canvas.width // scale, canvas.height // scale), Image.LANCZOS)
    canvas.save(output_path)


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "drum":
        recolor_drum(sys.argv[2], sys.argv[3], sys.argv[4])
    elif command == "flag":
        arguments = sys.argv[3:] + [None] * 4
        waving_flag(sys.argv[2], width=int(arguments[0] or 600), amplitude=float(arguments[1] or 34),
                    waves=float(arguments[2] or 1.7), with_pole=(arguments[3] or "pole") == "pole")
    else:
        raise SystemExit("Lệnh phải là drum hoặc flag.")
