import os, subprocess
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

COLORS = dict(paper="F7F5F0", ink="15202B", orange="E8742A", rust="B04A12", soft="F2A26B",
              grey="4A5560", light_grey="6B737C", card="FFFDF9", line="E4DED2", dark_card="1F2D3A",
              dark_line="2C3E4F", dark_text="C9D3DC", code="0F1720", green="8FD3A8")
HEADING_FONT = "Be Vietnam Pro"; BODY_FONT = "Arial"; MONOSPACE_FONT = "Menlo"
FOOTER_TEXT = "Dựng video bằng AI trên máy tính"

def rgb(hex_color): return RGBColor.from_string(hex_color)

class Deck:
    def __init__(self, title):
        self.presentation = Presentation()
        self.presentation.slide_width, self.presentation.slide_height = Inches(13.333), Inches(7.5)
        self.presentation.core_properties.title = title
        self.presentation.core_properties.author = "David Trần"
        self.footer_text = FOOTER_TEXT

    def slide(self, theme="paper"):
        slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[6])
        background_color = {"paper": COLORS["paper"], "dark": COLORS["ink"], "accent": COLORS["orange"]}[theme]
        fill = slide.background.fill; fill.solid(); fill.fore_color.rgb = rgb(background_color)
        slide._theme = theme
        return slide

    def save(self, path):
        # Quick Look lẫn hình giữa các slide khi mã số hoặc tên hình trùng nhau: đặt mã số và tên duy nhất trong toàn bộ tệp.
        shape_counter = 1000
        for slide_index, slide in enumerate(self.presentation.slides, 1):
            for shape in slide.shapes:
                shape_counter += 1
                name_property = shape._element.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}cNvPr')
                if name_property is not None:
                    name_property.set('id', str(shape_counter)); name_property.set('name', f'slide{slide_index}-shape{shape_counter}')
            set_vietnamese_fonts(slide._element)
        self.presentation.save(path)

def set_vietnamese_fonts(root):
    # Quick Look coi chữ có dấu (ắ, ụ, ề…) là chữ của hệ chữ khác và lấy font khai ở ea hoặc cs; ô đó trống thì Quick Look nhảy sang font Times.
    # Khai cùng một font cho latin, ea, cs, sym kèm ngôn ngữ vi-VN thì dấu tiếng Việt hiện đúng.
    from pptx.oxml.ns import qn
    from lxml import etree
    for run_properties in root.iter(qn('a:rPr'), qn('a:endParaRPr'), qn('a:defRPr')):
        run_properties.set('lang', 'vi-VN')
        latin_element = run_properties.find(qn('a:latin'))
        if latin_element is None: continue
        typeface = latin_element.get('typeface')
        for tag in ('a:ea', 'a:cs', 'a:sym'):
            element = run_properties.find(qn(tag))
            if element is None:
                element = etree.Element(qn(tag))
                if tag == 'a:ea': latin_element.addnext(element)
                else: run_properties.find(qn('a:ea' if tag == 'a:cs' else 'a:cs')).addnext(element)
            element.set('typeface', typeface)

def text_box(slide, x, y, width, height, text, size=20, color=None, bold=False, font=BODY_FONT, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, spacing=1.3):
    dark = slide._theme == "dark"
    color = color or (COLORS["dark_text"] if dark else COLORS["grey"])
    box_shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(height))
    text_frame = box_shape.text_frame; text_frame.word_wrap = True; text_frame.vertical_anchor = anchor
    text_frame.margin_left = text_frame.margin_right = text_frame.margin_top = text_frame.margin_bottom = 0
    lines = text if isinstance(text, list) else [text]
    for index, line in enumerate(lines):
        paragraph = text_frame.paragraphs[0] if index == 0 else text_frame.add_paragraph()
        paragraph.alignment = align; paragraph.line_spacing = spacing
        if index > 0 and font != MONOSPACE_FONT: paragraph.space_before = Pt(round(size * 0.35))
        run_specifications = line if isinstance(line, list) else [(line, {})]
        for run_specification in run_specifications:
            if isinstance(run_specification, str): run_specification = (run_specification, {})
            run_text, options = run_specification
            run = paragraph.add_run(); run.text = run_text
            run_font = run.font; run_font.name = options.get("font", font); run_font.size = Pt(options.get("size", size))
            run_font.bold = options.get("bold", bold); run_font.color.rgb = rgb(options.get("color", color))
    return box_shape

def eyebrow(slide, text, y=0.75):
    color = {"dark": COLORS["soft"], "accent": COLORS["ink"]}.get(slide._theme, COLORS["rust"])
    text_box(slide, 0.9, y, 11.5, 0.4, text.upper(), 14, color, True, HEADING_FONT)

def title(slide, text, y=1.15, size=34, width=11.5):
    color = COLORS["paper"] if slide._theme == "dark" else COLORS["ink"]
    text_box(slide, 0.9, y, width, 1.2, text, size, color, True, HEADING_FONT, spacing=1.15)

def footer(slide, extra=""):
    color = {"dark": COLORS["light_grey"], "accent": COLORS["ink"]}.get(slide._theme, COLORS["light_grey"])
    text_box(slide, 0.9, 6.85, 11.5, 0.3, FOOTER_TEXT + (" · " + extra if extra else ""), 11, color)

def _set_cell_border(cell, color):
    from pptx.oxml.ns import qn
    from lxml import etree
    cell_properties = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        border_line = etree.SubElement(cell_properties, qn(tag), w=str(Pt(1.25)) if color else "0")
        if color:
            solid_fill = etree.SubElement(border_line, qn("a:solidFill")); etree.SubElement(solid_fill, qn("a:srgbClr"), val=color)
        else:
            etree.SubElement(border_line, qn("a:noFill"))
    # Thứ tự chuẩn của định dạng tệp: viền đứng trước màu nền.
    for fill_element in cell_properties.findall(qn("a:solidFill")): cell_properties.remove(fill_element); cell_properties.append(fill_element)

def box(slide, x, y, width, height, fill, line=None, radius=0.08):
    # Ô nền là bảng một ô (không dùng hình vẽ), vì Quick Look lẫn các hình vẽ giống nhau giữa các slide.
    table = slide.shapes.add_table(1, 1, Inches(x), Inches(y), Inches(width), Inches(height)).table
    table.columns[0].width = Inches(width); table.rows[0].height = Inches(height)
    table_properties = table._tbl.tblPr
    for attribute in ("firstRow", "bandRow"): table_properties.set(attribute, "0")
    cell = table.cell(0, 0); cell.fill.solid(); cell.fill.fore_color.rgb = rgb(fill)
    cell.text_frame.paragraphs[0].text = ""
    _set_cell_border(cell, line)
    return table

def card(slide, x, y, width, height, heading, description, highlighted=False, description_size=15, icon=None):
    dark = slide._theme == "dark"
    if highlighted: fill, line, heading_color, description_color = COLORS["ink"], None, COLORS["soft"], COLORS["dark_text"]
    elif dark: fill, line, heading_color, description_color = COLORS["dark_card"], COLORS["dark_line"], COLORS["soft"], COLORS["dark_text"]
    else: fill, line, heading_color, description_color = COLORS["card"], COLORS["line"], COLORS["rust"], COLORS["grey"]
    box(slide, x, y, width, height, fill, line)
    icon_offset = 0
    if icon: icon_picture(slide, icon, x + 0.25, y + 0.18, 0.42, heading_color); icon_offset = 0.58
    text_box(slide, x + 0.25 + icon_offset, y + 0.24, width - 0.5 - icon_offset, 0.4, heading, 13 if len(heading) > 18 else 14, heading_color, True, HEADING_FONT)
    text_box(slide, x + 0.25, y + 0.72 if icon else y + 0.62, width - 0.5, height - 0.9, description, description_size, description_color)

ICON_DIRECTORY = os.path.expanduser("~/Library/Caches/slide-icons")
def icon_picture(slide, name, x, y, size, color):
    # Biểu tượng Lucide được vẽ thành ảnh PNG bằng icons.mjs và lưu sẵn để lần sau không phải vẽ lại.
    os.makedirs(ICON_DIRECTORY, exist_ok=True)
    icon_path = f"{ICON_DIRECTORY}/{name}-{color}.png"
    if not os.path.exists(icon_path):
        subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons.mjs"), ICON_DIRECTORY, f"{name}:{color}"], check=True)
    return slide.shapes.add_picture(icon_path, Inches(x), Inches(y), Inches(size), Inches(size))

def tile(slide, x, y, width, height, icon, heading, description, dark_tile=False, heading_size=17, description_size=14):
    # Ô có biểu tượng lớn ở trên, dùng cho hình tổng quan và slide từ mới.
    fill, line = (COLORS["ink"], None) if dark_tile else (COLORS["card"], COLORS["line"])
    icon_color, heading_color, description_color = (COLORS["soft"], COLORS["paper"], COLORS["dark_text"]) if dark_tile else (COLORS["rust"], COLORS["ink"], COLORS["grey"])
    box(slide, x, y, width, height, fill, line)
    icon_picture(slide, icon, x + 0.3, y + 0.28, 0.62, icon_color)
    text_box(slide, x + 0.3, y + 1.05, width - 0.6, 0.5, heading, heading_size, heading_color, True, HEADING_FONT)
    if description: text_box(slide, x + 0.3, y + 1.05 + heading_size / 40, width - 0.6, height - 1.2 - heading_size / 40, description, description_size, description_color)

def glossary(slide, x, y, items, column_width=5.6, row_height=1.25, columns=2):
    # Slide từ mới: mỗi mục gồm biểu tượng, thuật ngữ và nghĩa đời thường.
    for index, (icon, term, meaning) in enumerate(items):
        cell_x, cell_y = x + (index % columns) * (column_width + 0.35), y + (index // columns) * row_height
        box(slide, cell_x, cell_y + 0.02, 0.72, 0.72, COLORS["ink"])
        icon_picture(slide, icon, cell_x + 0.13, cell_y + 0.15, 0.46, COLORS["soft"])
        text_box(slide, cell_x + 0.95, cell_y, column_width - 0.95, 0.4, term, 17, COLORS["ink"], True, HEADING_FONT)
        text_box(slide, cell_x + 0.95, cell_y + 0.42, column_width - 0.95, row_height - 0.45, meaning, 14, COLORS["grey"])

def code_block(slide, x, y, width, height, text, size=12, label=None):
    box(slide, x, y, width, height, COLORS["code"], None, 0.04)
    text_y = y + 0.18
    if label:
        text_box(slide, x + 0.25, text_y, width - 0.5, 0.3, label, 11, COLORS["light_grey"], True, MONOSPACE_FONT); text_y += 0.35
    text_box(slide, x + 0.25, text_y, width - 0.5, height - (text_y - y) - 0.1, text.split("\n"), size, COLORS["soft"], font=MONOSPACE_FONT, spacing=1.35)

def data_table(slide, x, y, width, rows, column_weights, size=13, row_height=0.42, has_header_row=True):
    row_count, column_count = len(rows), len(rows[0])
    table = slide.shapes.add_table(row_count, column_count, Inches(x), Inches(y), Inches(width), Inches(row_height * row_count)).table
    total_weight = sum(column_weights)
    for column_index, column_weight in enumerate(column_weights): table.columns[column_index].width = Emu(int(Inches(width) * column_weight / total_weight))
    for row_index, row in enumerate(rows):
        for column_index, value in enumerate(row):
            cell = table.cell(row_index, column_index); cell.fill.solid()
            is_header = has_header_row and row_index == 0
            cell.fill.fore_color.rgb = rgb(COLORS["ink"] if is_header else (COLORS["card"] if row_index % 2 else "F1EEE7"))
            cell.margin_left = cell.margin_right = Inches(0.12); cell.margin_top = cell.margin_bottom = Inches(0.06)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            text_frame = cell.text_frame; text_frame.word_wrap = True
            paragraph = text_frame.paragraphs[0]; paragraph.text = ""; paragraph.line_spacing = 1.2
            run = paragraph.add_run(); run.text = str(value)
            run.font.size = Pt(size); run.font.name = HEADING_FONT if is_header else BODY_FONT
            run.font.bold = is_header or (column_index == 0 and not is_header and column_count > 2)
            run.font.color.rgb = rgb(COLORS["paper"] if is_header else (COLORS["ink"] if column_index == 0 else COLORS["grey"]))
    return table

def checklist(slide, x, y, width, items, size=17, gap=0.55, done=None):
    dark = slide._theme == "dark"
    for index, item in enumerate(items):
        is_done = done and done[index]
        mark = "☑" if is_done else "☐"
        mark_color = COLORS["green"] if is_done else (COLORS["soft"] if dark else COLORS["orange"])
        text_color = COLORS["paper"] if dark else COLORS["ink"]
        text_box(slide, x, y + index * gap, width, gap, [[(mark + "  ", {"color": mark_color, "size": size + 2, "font": BODY_FONT}), (item, {"color": text_color})]], size)

def numbered_steps(slide, x, y, width, items, size=17, gap=0.78, start=1):
    dark = slide._theme == "dark"
    for index, (heading, description) in enumerate(items):
        step_y = y + index * gap
        text_box(slide, x, step_y - 0.04, 0.6, 0.6, f"{start + index:02d}", size + 4, COLORS["orange"], True, HEADING_FONT)
        heading_color = COLORS["paper"] if dark else COLORS["ink"]; description_color = COLORS["dark_text"] if dark else COLORS["grey"]
        text_box(slide, x + 0.75, step_y + 0.02, width - 0.75, gap, [[(heading, {"bold": True, "color": heading_color, "font": HEADING_FONT}), ("  " + description if description else "", {"color": description_color})]], size)
