#!/usr/bin/env python3
"""Dựng bộ slide giảng quy trình của một gói năng lực từ tệp nội dung JSON.

Mỗi slide theo kiểu khẳng định kèm bằng chứng: tiêu đề là một câu khẳng định trọn ý, thân slide là một sơ đồ,
chữ phụ nhiều nhất một dòng chú thích; phần giải thích chi tiết nằm trong ghi chú người nói (phím N) để người
quay video nói thành lời. Hình mẫu: knowledge-base/role-models/4-people-trainer.md mục 4.7 "Slide giảng quy trình cho video".

Chạy: python3 -I build-slide-deck.py content/<tên gói>.json   (ghi <tên gói>/index.html cạnh tệp này)
Không ghi tên gói thì dựng mọi tệp trong content/.
Cấu trúc tệp nội dung: xem content/README.md.
"""
import json
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRAND = json.loads((HERE.parents[2] / 'skills' / 'brand-guide' / 'brand-tokens.json').read_text())

ICON_PATHS = {
    'brain': '<path d="M18 8a7 7 0 0 0-7 7 7 7 0 0 0-3 12 7 7 0 0 0 6 11h4V8z"/><path d="M30 8a7 7 0 0 1 7 7 7 7 0 0 1 3 12 7 7 0 0 1-6 11h-4V8z"/><path d="M18 20h-4M30 20h4M18 30h-3M30 30h3M24 8v30"/>',
    'folder': '<path d="M5 13h14l4 5h20v20H5z"/><path d="M5 18h38"/>',
    'file': '<path d="M12 5h17l9 9v29H12z"/><path d="M29 5v9h9M18 24h14M18 31h14M18 38h9"/>',
    'chat': '<path d="M6 9h28v20H17l-7 6v-6H6z"/><path d="M38 17h5v18h-4v5l-6-5H22v-3"/>',
    'check': '<circle cx="24" cy="24" r="18"/><path d="M15 24l6 6 12-13"/>',
    'cross': '<circle cx="24" cy="24" r="18"/><path d="M17 17l14 14M31 17L17 31"/>',
    'target': '<circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="10"/><circle cx="24" cy="24" r="2"/>',
    'coin': '<ellipse cx="24" cy="13" rx="15" ry="6"/><path d="M9 13v11c0 3.3 6.7 6 15 6s15-2.7 15-6V13"/><path d="M9 24v11c0 3.3 6.7 6 15 6s15-2.7 15-6V24"/>',
    'market': '<path d="M6 18l4-10h28l4 10"/><path d="M6 18c0 3 2 5 4.5 5S15 21 15 18c0 3 2 5 4.5 5S24 21 24 18c0 3 2 5 4.5 5S33 21 33 18c0 3 2 5 4.5 5S42 21 42 18"/><path d="M9 23v18h30V23M20 41V30h8v11"/>',
    'people': '<circle cx="17" cy="16" r="6"/><circle cx="33" cy="18" r="5"/><path d="M5 40c1-8 6-12 12-12s11 4 12 12"/><path d="M29 29c6-1 13 2 14 11"/>',
    'person': '<circle cx="24" cy="15" r="8"/><path d="M8 42c2-9 8-14 16-14s14 5 16 14"/>',
    'gear': '<circle cx="24" cy="24" r="7"/><path d="M24 5v7M24 36v7M5 24h7M36 24h7M10.6 10.6l5 5M32.4 32.4l5 5M10.6 37.4l5-5M32.4 15.6l5-5"/>',
    'clock': '<circle cx="24" cy="24" r="18"/><path d="M24 13v12l8 5"/>',
    'warning': '<path d="M24 6l20 34H4z"/><path d="M24 19v10M24 34v1"/>',
    'lock': '<rect x="10" y="21" width="28" height="21" rx="2"/><path d="M16 21v-6a8 8 0 0 1 16 0v6M24 29v6"/>',
    'loop': '<path d="M38 18A15 15 0 0 0 10 16"/><path d="M10 7v9h9"/><path d="M10 30a15 15 0 0 0 28 2"/><path d="M38 41v-9h-9"/>',
    'megaphone': '<path d="M6 19v10h7l18 9V10l-18 9z"/><path d="M13 29l3 11h6l-3-10M37 18a7 7 0 0 1 0 12"/>',
    'box': '<path d="M24 5l18 9v20l-18 9-18-9V14z"/><path d="M6 14l18 9 18-9M24 23v20"/>',
    'calendar': '<rect x="7" y="10" width="34" height="31" rx="2"/><path d="M7 19h34M16 6v8M32 6v8"/><path d="M17 29l5 5 9-9"/>',
    'search': '<circle cx="21" cy="21" r="13"/><path d="M31 31l11 11"/>',
    'shield': '<path d="M24 5l16 6v12c0 10-7 17-16 20C15 40 8 33 8 23V11z"/><path d="M17 24l5 5 9-10"/>',
    'pen': '<path d="M32 7l9 9-23 23H9v-9z"/><path d="M27 12l9 9"/>',
    'video': '<rect x="5" y="12" width="28" height="24" rx="2"/><path d="M33 21l10-6v18l-10-6"/>',
    'layers': '<path d="M24 6l19 10-19 10L5 16z"/><path d="M5 24l19 10 19-10M5 32l19 10 19-10"/>',
    'list': '<path d="M17 12h25M17 24h25M17 36h25"/><circle cx="8" cy="12" r="2"/><circle cx="8" cy="24" r="2"/><circle cx="8" cy="36" r="2"/>',
    'inbox': '<path d="M5 26l6-17h26l6 17v14H5z"/><path d="M5 26h11l3 5h10l3-5h11"/>',
    'send': '<path d="M43 5L5 21l15 6 6 16z"/><path d="M43 5L20 27"/>',
    'hand': '<path d="M14 26V12a3 3 0 0 1 6 0v10V8a3 3 0 0 1 6 0v14V10a3 3 0 0 1 6 0v14-8a3 3 0 0 1 6 0v12c0 9-6 15-14 15-6 0-9-3-12-7l-6-9a3 3 0 0 1 5-3z"/>',
    'star': '<path d="M24 5l6 12 13 2-9 9 2 13-12-6-12 6 2-13-9-9 13-2z"/>',
    'chart': '<path d="M6 42h36"/><path d="M12 35v-8M21 35V19M30 35V24M39 35V11"/>',
    'key': '<circle cx="15" cy="30" r="9"/><path d="M21 24L40 5M33 12l5 5M28 17l4 4"/>',
    'phone': '<rect x="13" y="4" width="22" height="40" rx="3"/><path d="M21 38h6"/>',
    'book': '<path d="M6 9c6-2 12-2 18 2v30c-6-4-12-4-18-2z"/><path d="M42 9c-6-2-12-2-18 2v30c6-4 12-4 18-2z"/>',
    'flag': '<path d="M10 43V6"/><path d="M10 8h26l-5 8 5 8H10"/>',
    'mic': '<rect x="17" y="5" width="14" height="24" rx="7"/><path d="M10 23a14 14 0 0 0 28 0M24 37v6M17 43h14"/>',
    'tag': '<path d="M6 6h17l19 19-17 17L6 23z"/><circle cx="15" cy="15" r="3"/>',
    'eye': '<path d="M3 24s8-13 21-13 21 13 21 13-8 13-21 13S3 24 3 24z"/><circle cx="24" cy="24" r="6"/>',
}
ARROW = '<span class="arrow"><svg viewBox="0 0 90 60"><path d="M8 30h70M58 12l20 18-20 18"/></svg></span>'
MARK = {'ok': '<path d="M8 18l7 7 13-14"/>', 'no': '<path d="M10 10l14 14M24 10L10 24"/>', 'pending': '<path d="M17 8v12M17 26v1"/>'}
CATEGORY = {'finance': ('Tài chính', 'coin'), 'market': ('Thị trường', 'market'), 'people': ('Con người', 'people')}


def icon(name):
    return f'<span class="icon"><svg viewBox="0 0 48 48">{ICON_PATHS[name]}</svg></span>'


def text(value):
    """Cho phép in đậm bằng **chữ** trong tệp nội dung."""
    parts = escape(value).replace('&lt;br&gt;', '<br>').split('**')
    return ''.join(f'<b>{part}</b>' if index % 2 else part for index, part in enumerate(parts))


# ---------- Các loại sơ đồ ----------

def visual_flow(spec):
    hot = spec.get('hot', [])
    nodes = ''.join(
        f'<div class="flow-node{" hot" if index in hot else ""}"><div class="dot">{icon(step.get("icon", "check"))}'
        f'<span class="num">{index}</span></div><b>{text(step["name"])}</b>'
        + (f'<p>{text(step["hint"])}</p>' if step.get('hint') else '') + '</div>'
        for index, step in enumerate(spec['steps'], start=1))
    return f'<div class="flow">{nodes}</div>'


def chips(items, kind=''):
    return ''.join(f'<div class="chip {kind}">{icon(item.get("icon", "file"))}<span>{text(item["text"])}</span></div>' for item in items)


def visual_io(spec):
    hub = spec['hub']
    return (f'<div class="io"><div class="io-col"><div class="io-head">{text(spec.get("in_title", "Đầu vào"))}</div>{chips(spec["inputs"])}</div>'
            f'{ARROW}<div class="hub">{icon(hub.get("icon", "gear"))}<b>{text(hub["name"])}</b>'
            + (f'<p>{text(hub["hint"])}</p>' if hub.get('hint') else '') +
            f'</div>{ARROW}<div class="io-col"><div class="io-head">{text(spec.get("out_title", "Đầu ra"))}</div>{chips(spec["outputs"], "out")}</div></div>')


def visual_files(spec):
    columns = spec.get('columns', 2)
    cards = ''.join(
        f'<div class="file">{icon(item.get("icon", "file"))}<div><code>{escape(item["name"])}</code><p>{text(item["note"])}</p></div>'
        + (f'<span class="badge" style="background:var(--{item.get("tone", "accent")})">{escape(item["badge"])}</span>' if item.get('badge') else '')
        + '</div>' for item in spec['items'])
    return f'<div class="files" style="grid-template-columns:repeat({columns},1fr)">{cards}</div>'


def visual_chat(spec):
    bubbles = ''.join(
        f'<div class="bubble {message.get("side", "left")}">' + (f'<small>{escape(message["who"])}</small>' if message.get('who') else '')
        + f'{text(message["text"])}</div>' for message in spec['messages'])
    side = ''
    if spec.get('side'):
        side = f'<div class="chat-side">{chips(spec["side"], "out")}</div>'
    return f'<div class="chat-wrap"><div class="phone">{bubbles}</div>{side}</div>'


def visual_groups(spec):
    blocks = []
    for index, group in enumerate(spec['groups']):
        items = ''.join(f'<div class="item {item.get("tone", "")}">{text(item["text"])}</div>' for item in group['items'])
        blocks.append(f'<div class="group {group.get("tone", "")}"><div class="head">{icon(group.get("icon", "folder"))}<b>{text(group["name"])}</b></div>{items}</div>')
        if spec.get('arrows') and index < len(spec['groups']) - 1:
            blocks.append(f'<div class="group-arrow">{ARROW}</div>')
    return f'<div class="groups">{"".join(blocks)}</div>'


def visual_cycle(spec):
    import math
    nodes = spec['nodes']
    width, height, radius_x, radius_y = 1500, 560, 590, 190
    html = []
    points = []
    for index, node in enumerate(nodes):
        angle = -math.pi / 2 + 2 * math.pi * index / len(nodes)
        x, y = width / 2 + radius_x * math.cos(angle), height / 2 + radius_y * math.sin(angle)
        points.append((x, y))
        html.append(f'<div class="cycle-node" style="left:{x:.0f}px;top:{y:.0f}px">{icon(node.get("icon", "check"))}<b>{text(node["name"])}</b>'
                    + (f'<p>{text(node["hint"])}</p>' if node.get('hint') else '') + '</div>')
    ring = (f'<svg class="ring" viewBox="0 0 {width} {height}"><defs><marker id="head" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="15" refY="15" orient="auto">'
            f'<path d="M0 0L30 15L0 30z" fill="#D97757"/></marker></defs>'
            f'<ellipse cx="{width/2}" cy="{height/2}" rx="{radius_x}" ry="{radius_y}" fill="none" stroke="#DCD4C8" stroke-width="6"/>')
    for index in range(len(nodes)):
        a1 = -math.pi / 2 + 2 * math.pi * (index + 0.5) / len(nodes)
        x, y = width / 2 + radius_x * math.cos(a1), height / 2 + radius_y * math.sin(a1)
        delta_x, delta_y = -radius_x * math.sin(a1), radius_y * math.cos(a1)
        length = math.hypot(delta_x, delta_y)
        ring += f'<line x1="{x - delta_x/length*10:.0f}" y1="{y - delta_y/length*10:.0f}" x2="{x + delta_x/length*10:.0f}" y2="{y + delta_y/length*10:.0f}" stroke="#D97757" stroke-width="6" marker-end="url(#head)"/>'
    ring += '</svg>'
    center = f'<div class="cycle-center">{text(spec["center"])}</div>' if spec.get('center') else ''
    return f'<div class="cycle">{ring}{center}{"".join(html)}</div>'


def visual_checks(spec):
    rows = ''.join(
        f'<div class="check {item.get("state", "ok")}"><span class="mark"><svg viewBox="0 0 34 34">{MARK[item.get("state", "ok")]}</svg></span>'
        f'<span>{text(item["text"])}</span>' + (f'<em>{text(item["tail"])}</em>' if item.get('tail') else '') + '</div>'
        for item in spec['items'])
    return f'<div class="checks">{rows}</div>'


def visual_compare(spec):
    def column(side, good):
        items = ''.join(f'<li>{text(item)}</li>' for item in side['items'])
        return f'<div class="col{" good" if good else ""}"><h3>{icon(side.get("icon", "check" if good else "cross"))}{text(side["title"])}</h3><ul>{items}</ul></div>'
    return f'<div class="compare">{column(spec["left"], False)}{column(spec["right"], True)}</div>'


def visual_pairs(spec):
    rows = ''.join(f'<div class="pair"><div class="wrong">{text(item["wrong"])}</div>{ARROW}<div class="right">{text(item["right"])}</div></div>' for item in spec['items'])
    return f'<div class="pairs">{rows}</div>'


def visual_bars(spec):
    rows = []
    for item in spec['items']:
        value, maximum = item['value'], item.get('max', 10)
        goal = item.get('goal')
        goal_mark = f'<i class="goal" style="left:calc({goal / maximum * 100:.1f}% - 3px)"></i>' if goal is not None else ''
        rows.append(f'<div class="bar"><b>{text(item["label"])}</b><div class="track"><i class="fill" style="width:{value / maximum * 100:.1f}%"></i>{goal_mark}</div>'
                    f'<span>{escape(item.get("show", f"{value}/{maximum}"))}</span></div>')
    return f'<div class="bars">{"".join(rows)}</div>'


def visual_categories(spec):
    cards = []
    for item in spec['items']:
        name, icon_name = CATEGORY[item['category']]
        adds = ''.join(f'<li>{text(add)}</li>' for add in item['adds'])
        cards.append(f'<div class="cat {item["category"]}">{icon(icon_name)}<h3>{name}</h3><div class="q">{text(item["question"])}</div><ul>{adds}</ul>'
                     f'<div class="proof">{text(item["proof"])}</div></div>')
    return f'<div class="cats">{"".join(cards)}</div>'


def visual_metric(spec):
    share = spec.get('share', 1.0)
    circumference = 2 * 3.14159 * 210
    ring = (f'<div class="ring"><svg viewBox="0 0 500 500"><circle cx="250" cy="250" r="210" fill="none" stroke="#E4DCD0" stroke-width="44"/>'
            f'<circle cx="250" cy="250" r="210" fill="none" stroke="#D97757" stroke-width="44" stroke-dasharray="{circumference * share:.0f} {circumference:.0f}"/></svg>'
            f'<div class="value"><b>{escape(spec["value"])}</b><span>{text(spec["label"])}</span></div></div>')
    items = ''.join(f'<div>{icon(item.get("icon", "check"))}<span>{text(item["text"])}</span></div>' for item in spec['items'])
    return f'<div class="metric">{ring}<div class="metric-list">{items}</div></div>'


def visual_action(spec):
    steps = ''.join(f'<div><i>{index}</i><span>{text(step)}</span></div>' for index, step in enumerate(spec['steps'], start=1))
    result = f'<div class="result"><i>→</i><span>{text(spec["result"])}</span></div>' if spec.get('result') else ''
    return (f'<div class="action"><div class="clock">{icon("clock")}<b>{escape(spec["minutes"])}</b><span>{text(spec.get("unit", "phút"))}</span></div>'
            f'<div class="action-steps">{steps}{result}</div></div>')


def visual_funnel(spec):
    levels = spec['levels']
    rows = ''.join(
        f'<div style="width:{100 - index * (55 / max(1, len(levels) - 1)):.0f}%"><span>{text(level["name"])}</span><em>{text(level.get("hint", ""))}</em></div>'
        for index, level in enumerate(levels))
    return f'<div class="funnel">{rows}</div>'


def visual_ladder(spec):
    steps = spec['steps']
    blocks = ''.join(
        f'<div style="height:{220 + index * (330 / max(1, len(steps) - 1)):.0f}px">{icon(step.get("icon", "flag"))}<b>{text(step["name"])}</b>'
        + (f'<p>{text(step["hint"])}</p>' if step.get('hint') else '') + '</div>' for index, step in enumerate(steps))
    return f'<div class="ladder">{blocks}</div>'


VISUALS = {name[len('visual_'):]: function for name, function in globals().items() if name.startswith('visual_')}


# ---------- Slide ----------

def footer(deck, number, total):
    return (f'<div class="footer"><span class="sig"><i></i><b>{escape(BRAND["name"])}</b> · {escape(BRAND["title"])}</span>'
            f'<span>{escape(deck["short_name"])} · {number}/{total}</span></div>')


def progress(deck, current):
    names = deck['steps']
    spans = ''.join(f'<span class="{"now" if index == current else "done" if index < current else ""}">{index}. {escape(name)}</span>'
                    for index, name in enumerate(names, start=1))
    return f'<div class="progress">{spans}</div>'


def cover_art(deck):
    icons = deck.get('cover_icons', ['brain', 'file', 'chat', 'check', 'people'])
    main, orbit = icons[0], icons[1:]
    import math
    parts = ['<svg viewBox="0 0 640 640" class="cover-art">',
             '<circle cx="320" cy="320" r="250" fill="none" stroke="#3A3532" stroke-width="4" stroke-dasharray="10 14"/>',
             '<circle cx="320" cy="320" r="150" fill="#D97757"/>',
             f'<g transform="translate(240 240) scale(3.33)" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICON_PATHS[main]}</g>']
    for index, name in enumerate(orbit):
        angle = -math.pi / 2 + 2 * math.pi * index / len(orbit)
        x, y = 320 + 250 * math.cos(angle), 320 + 250 * math.sin(angle)
        parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="62" fill="#1F1C1A" stroke="#D97757" stroke-width="4"/>'
                     f'<g transform="translate({x - 34:.0f} {y - 34:.0f}) scale(1.42)" fill="none" stroke="#F4F2EE" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{ICON_PATHS[name]}</g>')
    parts.append('</svg>')
    return ''.join(parts)


def build_slide(deck, slide, number, total):
    kind = slide.get('kind', 'visual')
    if kind in ('cover', 'closing'):
        body = (f'<div class="cover-text"><div class="kicker">{text(slide["kicker"])}</div><h1>{text(slide["title"])}</h1>'
                f'<p>{text(slide["subtitle"])}</p><div class="rule"></div></div>{cover_art(deck)}')
        return f'<section class="slide dark">{body}{footer(deck, number, total)}</section>'
    visual = slide['visual']
    stage = VISUALS[visual['type']](visual)
    strip = progress(deck, slide['step']) if slide.get('step') else ''
    caption = f'<div class="caption">{text(slide["caption"])}</div>' if slide.get('caption') else ''
    return (f'<section class="slide"><div class="frame"><div class="kicker">{text(slide["kicker"])}</div><h2>{text(slide["title"])}</h2>{strip}'
            f'<div class="stage">{stage}</div>{caption}</div>{footer(deck, number, total)}</section>')


def build(content_path):
    deck = json.loads(Path(content_path).read_text())
    slides = deck['slides']
    total = len(slides)
    html_slides = '\n'.join(build_slide(deck, slide, number, total) for number, slide in enumerate(slides, start=1))
    notes = '\n'.join(f'<div class="notes"><b>Slide {number}:</b> {escape(slide.get("notes", ""))}</div>' for number, slide in enumerate(slides, start=1))
    template = (HERE / 'slide-template.html').read_text()
    page = template.replace('{{TITLE}}', escape(deck['title'])).replace('{{SLIDES}}', html_slides).replace('{{NOTES}}', notes)
    output = HERE / deck['name'] / 'index.html'
    output.parent.mkdir(exist_ok=True)
    output.write_text(page)
    print(f'Đã dựng {total} slide: {output}')


if __name__ == '__main__':
    targets = sys.argv[1:] or sorted(str(path) for path in (HERE / 'content').glob('*.json'))
    for target in targets:
        build(target)
