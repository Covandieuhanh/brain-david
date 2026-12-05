"""Sinh hoạ tiết mặt trống đồng Đông Sơn và cờ Việt Nam bay, dạng SVG nội tuyến cho ảnh bìa.

Cách dùng: python3 drum-and-flag.py drum  (in phần thân SVG mặt trống, khung 600x624)
           python3 drum-and-flag.py flag  (in phần thân SVG cờ, khung 200x200)
Mặt trống vẽ bằng nét currentColor, nên màu và độ mờ đặt ở thẻ <svg> bên ngoài.
Thẻ <svg> chứa hoạ tiết phải có lớp "background" để công cụ đo chữ bỏ qua.
"""
import math
import sys


def star_points(center_x, center_y, count, outer_radius, inner_radius, rotation=-90):
    points = []
    for index in range(2 * count):
        radius = outer_radius if index % 2 == 0 else inner_radius
        angle = math.radians(rotation + index * 180 / count)
        points.append(f"{center_x + radius * math.cos(angle):.1f},{center_y + radius * math.sin(angle):.1f}")
    return " ".join(points)


def ring(center_x, center_y, radius, stroke_width=1.4):
    return f'<circle cx="{center_x}" cy="{center_y}" r="{radius}" fill="none" stroke-width="{stroke_width}"/>'


def radial_ticks(center_x, center_y, inner_radius, outer_radius, count):
    parts = []
    for index in range(count):
        angle = 2 * math.pi * index / count
        parts.append(
            f'<line x1="{center_x + inner_radius * math.cos(angle):.1f}" y1="{center_y + inner_radius * math.sin(angle):.1f}" '
            f'x2="{center_x + outer_radius * math.cos(angle):.1f}" y2="{center_y + outer_radius * math.sin(angle):.1f}" stroke-width="1"/>')
    return parts


# Chim Lạc: đầu tròn tách khỏi thân, mỏ dài, mào ngả sau, một cánh cong vút lên, đuôi xoè; lưng hướng ra ngoài vành.
BIRD = ('<g transform="translate({x:.1f},{y:.1f}) rotate({rotation:.1f}) scale(1.15)">'
        '<path d="M-22,2 C-10,-6 6,-8 14,-4 C18,-2 18,2 14,3 C4,8 -10,8 -22,2 Z" fill="currentColor" stroke="none"/>'
        '<circle cx="15" cy="-6" r="6" fill="currentColor" stroke="none"/>'
        '<path d="M19,-8 L48,-5 L19,-3.5 Z" fill="currentColor" stroke="none"/>'
        '<path d="M10,-6 C4,-15 -6,-19 -16,-19 C-7,-13 -1,-9 5,-5 Z" fill="currentColor" stroke="none" opacity=".8"/>'
        '<path d="M3,-5 C-1,-19 -12,-30 -28,-34 C-21,-23 -16,-12 -11,-3 Z" fill="currentColor" stroke="none"/>'
        '<path d="M-22,2 C-30,-2 -36,-6 -42,-12 M-22,2 C-31,2 -38,1 -46,0 M-22,2 C-30,6 -36,10 -41,15" stroke-width="2" fill="none"/>'
        '</g>')


def drum(center_x=300, center_y=312):
    parts = [f'<polygon points="{star_points(center_x, center_y, 14, 74, 24)}" fill="currentColor" stroke="none" opacity=".75"/>']
    # Vạch lông công giữa các cánh sao.
    for index in range(14):
        angle = math.radians(-90 + (index + .5) * 360 / 14)
        parts.append(
            f'<line x1="{center_x + 30 * math.cos(angle):.1f}" y1="{center_y + 30 * math.sin(angle):.1f}" '
            f'x2="{center_x + 66 * math.cos(angle):.1f}" y2="{center_y + 66 * math.sin(angle):.1f}" stroke-width="1.2" stroke-dasharray="3 4"/>')
    parts += [ring(center_x, center_y, radius) for radius in (80, 86)]
    # Chuỗi vòng tròn tiếp tuyến có chấm giữa.
    for index in range(30):
        angle = 2 * math.pi * index / 30
        x, y = center_x + 97 * math.cos(angle), center_y + 97 * math.sin(angle)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke-width="1.2"/>'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="currentColor" stroke="none"/>')
    parts += [ring(center_x, center_y, radius) for radius in (108, 114)]
    parts += radial_ticks(center_x, center_y, 114, 128, 120)
    parts += [ring(center_x, center_y, radius) for radius in (128, 134)]
    for index in range(10):
        angle = 2 * math.pi * index / 10
        parts.append(BIRD.format(x=center_x + 170 * math.cos(angle), y=center_y + 170 * math.sin(angle),
                                 rotation=math.degrees(angle) + 90))
    parts += [ring(center_x, center_y, radius) for radius in (206, 212)]
    # Dải răng cưa.
    zigzag = []
    for index in range(145):
        angle = 2 * math.pi * index / 144
        radius = 214 if index % 2 == 0 else 228
        zigzag.append(f"{center_x + radius * math.cos(angle):.1f},{center_y + radius * math.sin(angle):.1f}")
    parts.append(f'<polyline points="{" ".join(zigzag)}" fill="none" stroke-width="1.2"/>')
    parts += [ring(center_x, center_y, radius) for radius in (230, 236)]
    # Chuỗi vòng tròn đồng tâm nhỏ.
    for index in range(64):
        angle = 2 * math.pi * index / 64
        x, y = center_x + 248 * math.cos(angle), center_y + 248 * math.sin(angle)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="none" stroke-width="1.1"/>'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke-width="1"/>')
    parts += [ring(center_x, center_y, radius) for radius in (260, 266)]
    parts += radial_ticks(center_x, center_y, 266, 280, 160)
    parts += [ring(center_x, center_y, radius, 1.6) for radius in (280, 290)]
    return "\n".join(parts)


def flag(width=180, height=120, amplitude=5):
    """Cờ đỏ sao vàng gợn sóng, cán cờ bên trái; màu đúng chuẩn đỏ #DA251D, vàng #FFFF00."""
    steps = 40

    def wave_offset(x):
        return amplitude * math.sin(2 * math.pi * x / width * 1.15 + .3) * (x / width * 0.8 + .2)

    top_edge = [(x, 14 + wave_offset(x)) for x in (width * index / steps for index in range(steps + 1))]
    bottom_edge = [(x, 14 + height + wave_offset(x) * 1.1) for x in (width * index / steps for index in reversed(range(steps + 1)))]
    path_data = "M" + " L".join(f"{x + 8:.1f},{y:.1f}" for x, y in top_edge + bottom_edge) + " Z"
    star_x, star_y = width / 2 + 8, 14 + height / 2 + wave_offset(width / 2)
    stops = []
    for index in range(11):
        offset = index / 10
        shade = math.sin(2 * math.pi * offset * 1.15 + .3 + math.pi / 2)
        color = "#000" if shade < 0 else "#fff"
        stops.append(f'<stop offset="{offset:.2f}" stop-color="{color}" stop-opacity="{abs(shade) * 0.10:.2f}"/>')
    return f'''<defs><linearGradient id="flag-shade" x1="0" x2="1" y1="0" y2="0">{"".join(stops)}</linearGradient>
<clipPath id="flag-shape"><path d="{path_data}"/></clipPath></defs>
<rect x="2" y="2" width="4" height="{height + 70}" rx="2" fill="#9C7A55"/>
<circle cx="4" cy="3" r="5" fill="#C9A16E"/>
<g clip-path="url(#flag-shape)"><rect x="0" y="0" width="{width + 20}" height="{height + 40}" fill="#DA251D"/>
<polygon points="{star_points(star_x, star_y, 5, height * 0.30, height * 0.30 * 0.382)}" fill="#FFFF00"/>
<rect x="8" y="0" width="{width}" height="{height + 40}" fill="url(#flag-shade)"/></g>'''


if __name__ == "__main__":
    print(drum() if sys.argv[1] == "drum" else flag())
