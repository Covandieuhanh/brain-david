#!/usr/bin/env python3
"""Chặn khoảng cách dòng quá sát làm dấu tiếng Việt chồng lên nhau.

Chữ tiếng Việt có dấu chồng phía trên (Ấ, Ề, Ỗ) và dấu nặng phía dưới (Ệ, Ặ). Khi khoảng cách dòng
nhỏ hơn khoảng 1,2 lần cỡ chữ, dấu của dòng dưới đâm vào dấu của dòng trên; chữ in hoa còn cao hơn nên cần
ít nhất 1,4. Công cụ đọc kiểu dáng trong tệp HTML (thẻ style và thuộc tính style), tệp CSS và đối tượng
kiểu dáng trong tệp JSX hoặc TSX (Remotion), rồi báo từng quy tắc vi phạm.

Ngưỡng:
- Chữ cỡ từ 20 điểm ảnh trở lên (tiêu đề): khoảng cách dòng ít nhất 1,2.
- Chữ in hoa (text-transform: uppercase hoặc textTransform: 'uppercase') ở mọi cỡ: ít nhất 1,4.
- Mọi chữ: ít nhất 1,15.

Cách đọc:
- Bỏ chú thích CSS trước khi đọc; quy tắc lồng trong @media, @supports vẫn được đọc.
- Trong một quy tắc, khai báo viết sau cùng có hiệu lực (giống trình duyệt).
- Với từng bộ chọn (bộ chọn ghép a, b được tách riêng), công cụ tính kiểu dáng cuối cùng ở từng chiều rộng màn hình
  (các mốc ngắt của @media và cỡ điện thoại, máy tính phổ biến): quy tắc gốc cộng mọi @media khớp chiều rộng đó, theo
  thứ tự viết; khai báo có !important thắng khai báo thường viết sau. Cỡ chữ, khoảng cách dòng và chữ in hoa cuối cùng
  mới được kiểm. Điều kiện không theo chiều rộng (prefers-reduced-motion, hover) được thử bật từng cái một.
- Hàm clamp, min, max trong khoảng cách dòng được tính đệ quy; clamp lấy cận dưới.
- Công cụ là bộ kiểm tĩnh: không mô phỏng độ ưu tiên giữa các bộ chọn khác nhau, kế thừa giữa phần tử hay giá trị biến CSS.
  Ca đặc biệt thì ghi chú dấu bỏ qua trong quy tắc.
- Bộ chọn của biểu tượng (lớp hay thẻ đúng tên icon, icons, svg) và quy tắc có ghi chú `vietnamese-line-height: ignore`
  (chỉ chứa chữ số hoặc ký hiệu) được bỏ qua.

Cách dùng:
  python3 -I check-vietnamese-line-height.py <tệp hoặc thư mục> [...]
  python3 -I check-vietnamese-line-height.py --new-only <tệp bản cũ> <tệp bản mới>
      chỉ báo vi phạm mới so với bản cũ (dùng khi soát tệp vừa sửa, để vi phạm cũ không chặn việc khác).
Mã thoát 1 khi có vi phạm.
"""
import re
import sys
from collections import Counter
from pathlib import Path

HEADING_SIZE = 20
HEADING_MINIMUM = 1.2
UPPERCASE_MINIMUM = 1.4
BODY_MINIMUM = 1.15
IGNORE_MARK = 'vietnamese-line-height: ignore'
SKIPPED_FOLDERS = {'node_modules', '.git', 'dist', 'build', 'out'}
ICON_SELECTOR = re.compile(r'(?:^|[\s.#>+~,])(?:icon|icons|svg)(?![\w-])', re.IGNORECASE)


def size_in_pixels(value):
    """Lấy cỡ chữ đọc được (px, rem, clamp, số trần trong JSX); không đọc được thì trả None."""
    if value is None:
        return None
    numbers = [float(n) * (16 if unit in ('rem', 'em') else 1)
               for n, unit in re.findall(r'(\d*\.?\d+)\s*(px|rem|em)', value)]
    if not numbers and re.fullmatch(r'\s*\d*\.?\d+\s*', value):
        numbers = [float(value)]
    if not numbers:
        return None
    return max(numbers)


def split_arguments(text):
    """Tách các đối số của một hàm CSS theo dấu phẩy ở tầng ngoài cùng."""
    parts, depth, current = [], 0, ''
    for character in text:
        if character == ',' and depth == 0:
            parts.append(current)
            current = ''
            continue
        depth += character == '('
        depth -= character == ')'
        current += character
    parts.append(current)
    return [part.strip() for part in parts]


def line_height_ratio(value, size):
    """Đổi khoảng cách dòng về tỷ lệ so với cỡ chữ (giá trị theo px cần biết cỡ chữ).

    Hàm clamp, min, max được tính đệ quy; giá trị không đổi được (vw, biến) bị bỏ qua, clamp lấy cận dưới.
    """
    value = re.sub(r'!\s*important', '', value).strip().strip('\'"').strip()
    function = re.fullmatch(r'(clamp|min|max)\((.*)\)', value, flags=re.S)
    if function:
        values = [line_height_ratio(argument, size) for argument in split_arguments(function.group(2))]
        if function.group(1) == 'clamp':
            return values[0] if values and values[0] is not None else None
        known = [item for item in values if item is not None]
        # min có đối số chưa tính được vẫn không lớn hơn giá trị đã biết nhỏ nhất; max thì không biết chắc nên bỏ qua.
        if not known or (function.group(1) == 'max' and len(known) < len(values)):
            return None
        return min(known) if function.group(1) == 'min' else max(known)
    match = re.fullmatch(r'(\d*\.?\d+)(px|%|rem|em)?', value)
    if not match:
        return None
    number, unit = float(match.group(1)), match.group(2)
    if unit == '%':
        return number / 100
    if unit == 'em' or unit is None:
        return number
    return number * (16 if unit == 'rem' else 1) / size if size else None


FUNCTION_VALUE = r'(?:clamp|min|max)\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)'


def declarations(body):
    """Các khai báo liên quan của một quy tắc theo thứ tự viết: (loại, giá trị, có !important)."""
    found = []
    pattern = (r'(?<![-\w])(?:(font)\s*:\s*([^;}\n]+)|(font-size|fontSize|line-height|lineHeight)\s*:\s*'
               r'(' + FUNCTION_VALUE + r'\s*(?:!\s*important)?|[^;,}\n]+)'
               r'|(text-transform|textTransform)\s*:\s*[\'"]?([\w-]+[^;,}\n]*))')
    for match in re.finditer(pattern, body):
        if match.group(1):
            value = match.group(2)
            is_important = bool(re.search(r'!\s*important', value))
            size_part = r'(' + FUNCTION_VALUE + r'|[\d.]+(?:px|rem|em))'
            part = re.search(size_part + r'\s*/\s*(' + FUNCTION_VALUE + r'|[\d.]+(?:px|%|rem|em)?)', value)
            size_match = re.search(size_part, value)
            if part:
                found += [('size', part.group(1), is_important), ('line', part.group(2), is_important)]
            elif size_match:
                found += [('size', size_match.group(1), is_important), ('line', 'normal', is_important)]
        elif match.group(3):
            value = match.group(4)
            found.append(('size' if match.group(3) in ('font-size', 'fontSize') else 'line', value,
                          bool(re.search(r'!\s*important', value))))
        else:
            value = match.group(6)
            keyword = re.match(r'[\w-]+', value).group(0)
            found.append(('uppercase', keyword == 'uppercase', bool(re.search(r'!\s*important', value))))
    return found


def strip_comments(text):
    """Bỏ chú thích CSS nhưng giữ dấu bỏ qua, và giữ nguyên số dòng."""
    def replace(match):
        kept = IGNORE_MARK if IGNORE_MARK in match.group(0) else ''
        return kept + '\n' * match.group(0).count('\n')
    text = re.sub(r'/\*.*?\*/', replace, text, flags=re.S)
    # Thẻ thay thế của mẫu như {{BRAND_COLORS_ACCENT}} có dấu ngoặc nhọn; đổi thành chữ thường để quy tắc chứa nó không bị coi là khối lồng nhau rồi bị bỏ sót.
    return re.sub(r'\{\{\s*[\w.-]+\s*\}\}', 'template-token', text)


def leaf_rules(text, line_offset=0):
    """Trả về các quy tắc không chứa quy tắc khác, mỗi quy tắc gồm bối cảnh @media bao ngoài, bộ chọn, thân và số dòng."""
    rules = []
    stack = []
    start = 0
    for index, character in enumerate(text):
        if character == '{':
            stack.append((' '.join(text[start:index].split()), index + 1))
            start = index + 1
        elif character == '}':
            if not stack:
                start = index + 1
                continue
            selector, body_start = stack.pop()
            body = text[body_start:index]
            if '{' not in body and ':' in body:
                context = ' | '.join(item[0] for item in stack)
                rules.append((context, selector or '(kiểu dáng)', body, text.count('\n', 0, body_start) + 1 + line_offset))
            start = index + 1
    return rules


COMMON_WIDTHS = (320, 360, 375, 390, 414, 768, 1024, 1280, 1440, 1920)


def media_condition(context):
    """Đổi bối cảnh @media thành (hàm kiểm theo chiều rộng và tập điều kiện đang bật, các điều kiện khác, các mốc ngắt).

    Điều kiện không theo chiều rộng (prefers-reduced-motion, hover, orientation) được gọi theo đúng chữ của nó,
    để cùng một điều kiện ở nhiều khối được bật hoặc tắt cùng lúc.
    """
    break_points, features, checks = set(), set(), []
    for part in context.split(' | '):
        if not part.startswith('@media'):
            continue  # @supports và bối cảnh khác coi như luôn khớp.
        alternatives = []
        for alternative in split_arguments(part[len('@media'):].strip()):
            alternative = alternative.lower()
            if re.search(r'\bprint\b', alternative) and not re.search(r'\bnot\s+print\b', alternative):
                continue  # Nhánh chỉ cho bản in không áp dụng trên màn hình.
            limits = []
            for minimum_or_maximum, number, unit in re.findall(r'(min|max)-width\s*:\s*(\d*\.?\d+)(px|em|rem)?', alternative):
                value = float(number) * (16 if unit in ('em', 'rem') else 1)
                limits.append((minimum_or_maximum == 'min', value, True))
                break_points.add(value)
            for operator, number, unit in re.findall(r'width\s*(>=|<=|>|<)\s*(\d*\.?\d+)(px|em|rem)?', alternative):
                value = float(number) * (16 if unit in ('em', 'rem') else 1)
                limits.append((operator.startswith('>'), value, '=' in operator))
                break_points.add(value)
            needed = {re.sub(r'\s+', '', item) for item in re.findall(r'\(\s*((?!(?:min-|max-)?width\b)[a-z-]+\s*(?::[^)]*)?)\)', alternative)}
            features |= needed
            alternatives.append((limits, needed))

        def holds(width, enabled, alternatives=alternatives):
            for limits, needed in alternatives:
                if needed <= enabled and all(
                        (width >= value if inclusive else width > value) if lower else
                        (width <= value if inclusive else width < value) for lower, value, inclusive in limits):
                    return True
            return False
        checks.append(holds)
    return (lambda width, enabled: all(check(width, enabled) for check in checks)), features, break_points


def problems_in(text, name):
    rules = []
    if name.endswith(('.html', '.htm')) or re.match(r'\s*<', text):
        for match in re.finditer(r'<style[^>]*>(.*?)</style>', text, flags=re.S | re.I):
            rules += leaf_rules(strip_comments(match.group(1)), text.count('\n', 0, match.start(1)))
        for number, match in enumerate(re.finditer(r'\sstyle\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', text)):
            # Mỗi thuộc tính style là một phần tử riêng; tên hiện ra giữ chung để so với bản cũ.
            rules.append(('', f'(thuộc tính style)\x00{number}', match.group(1) or match.group(2) or '',
                          text.count('\n', 0, match.start()) + 1))
    else:
        rules = leaf_rules(strip_comments(text))
    # Tách bộ chọn ghép (a, b) thành từng bộ chọn; giữ thứ tự viết trong tệp.
    by_selector, by_selector_order = {}, []
    for context, selector_group, body, line in rules:
        items = declarations(body)
        ignored = IGNORE_MARK in body
        position = len(by_selector_order)
        by_selector_order.append(line)
        for selector in split_arguments(selector_group):
            if selector and not ICON_SELECTOR.search(selector):
                by_selector.setdefault(selector, []).append((context, items, (line, position), ignored))
    problems, reported = [], set()
    for selector, selector_rules in by_selector.items():
        # Mỗi bối cảnh @media là một khung màn hình: kiểu dáng gốc cộng các quy tắc của khung đó, theo thứ tự viết.
        contexts = sorted({context for context, _, _, _ in selector_rules if context})
        conditions = {context: media_condition(context) for context in contexts}
        widths = set(COMMON_WIDTHS)
        features = set()
        for _, context_features, break_points in conditions.values():
            features |= context_features
            widths |= break_points
        # Lấy mẫu mọi mốc ngắt, sát hai phía mỗi mốc, và điểm giữa của mọi khoảng giữa hai mốc liền kề (kể cả 767 và 768).
        points = sorted(widths)
        widths |= {value + offset for value in points for offset in (-0.01, 0.01)}
        widths |= {(first + second) / 2 for first, second in zip(points, points[1:])}
        widths = {width for width in widths if width >= 0}
        toggles = [frozenset()] + [frozenset([feature]) for feature in sorted(features)]
        # Mỗi khung là một chiều rộng màn hình; điều kiện không theo chiều rộng thì thử bật từng cái một.
        screens = {}
        for width in sorted(widths, key=lambda value: (value != round(value), value)):  # Báo chiều rộng số nguyên trước khi có.
            for enabled in toggles:
                active = tuple(context for context in contexts if conditions[context][0](width, enabled))
                screens.setdefault(active, width)
        for screen, width in screens.items():
            state = {'size': None, 'line': None, 'uppercase': False}
            important = {'size': False, 'line': False, 'uppercase': False}
            line_number, ignored = None, False
            for context, items, line, rule_ignored in selector_rules:
                if context and context not in screen:
                    continue
                for kind, value, is_important in items:
                    if important[kind] and not is_important:
                        continue
                    state[kind], important[kind] = value, is_important
                    if kind == 'line':
                        line_number, ignored = line, rule_ignored
            if state['line'] is None or ignored:
                continue
            size = size_in_pixels(state['size'])
            ratio = line_height_ratio(state['line'], size)
            if ratio is None:
                continue
            if state['uppercase']:
                minimum, reason = UPPERCASE_MINIMUM, 'chữ in hoa'
            elif size is not None and size >= HEADING_SIZE:
                minimum, reason = HEADING_MINIMUM, f'chữ cỡ {size:g} điểm ảnh'
            else:
                minimum, reason = BODY_MINIMUM, 'chữ thường'
            if ratio < minimum - 1e-9:
                message = f'khoảng cách dòng {ratio:g} nhỏ hơn {minimum:g} ({reason})'
                key = (line_number, selector, minimum)  # line_number gồm dòng và thứ tự quy tắc, nên hai quy tắc trên một dòng vẫn tách riêng.
                # Mỗi khai báo vi phạm chỉ báo một lần, kèm chiều rộng màn hình đầu tiên gặp lỗi.
                if key not in reported:
                    reported.add(key)
                    where = f'{message}, ở màn hình rộng {format(width, ".5f").rstrip("0").rstrip(".")} điểm ảnh' if contexts else message
                    problems.append((name, line_number[0], selector.split('\x00')[0][:60], f'ngưỡng {minimum:g}', where))
    return sorted(problems, key=lambda item: (item[1], item[2]))


def files_of(argument):
    path = Path(argument)
    if path.is_file():
        return [path]
    # Quét thư mục chỉ đọc HTML và CSS; mẫu Remotion có bộ chừa dấu riêng (VIETNAMESE_LINE_METRICS) nên chỉ kiểm khi chỉ đích danh tệp JSX hoặc TSX.
    if not path.exists():
        return []
    return [file for file in path.rglob('*') if file.is_file() and file.suffix.lower() in ('.html', '.htm', '.css') and not SKIPPED_FOLDERS & set(file.parts)]


def main(arguments):
    if not arguments:
        print(__doc__)
        return 2
    if arguments[0] == '--new-only':
        if len(arguments) != 3:
            print(__doc__)
            return 2
        old_path, new_path = Path(arguments[1]), Path(arguments[2])
        old_text = old_path.read_text(encoding='utf-8', errors='ignore') if old_path.is_file() else ''
        # Đếm theo số lần: một vi phạm mới trùng nội dung với vi phạm cũ vẫn được báo.
        old_counts = Counter((item[2], item[3]) for item in problems_in(old_text, str(new_path)))
        problems = []
        for item in problems_in(new_path.read_text(encoding='utf-8', errors='ignore'), str(new_path)):
            key = (item[2], item[3])
            if old_counts[key]:
                old_counts[key] -= 1
            else:
                problems.append(item)
    else:
        problems = []
        checked_count = 0
        for argument in arguments:
            files = files_of(argument)
            if not files:
                print(f'LỖI: "{argument}" không tồn tại hoặc không có tệp HTML, CSS nào để kiểm.')
                return 2
            for file in files:
                checked_count += 1
                problems += problems_in(file.read_text(encoding='utf-8', errors='ignore'), str(file))
        print(f'Đã kiểm {checked_count} tệp.')
    for name, line, selector, message, where in problems:
        print(f'VI PHẠM {name}:{line} · {selector} · {where}')
    print(f'Kiểm khoảng cách dòng tiếng Việt: {len(problems)} vi phạm.')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
