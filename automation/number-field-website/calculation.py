#!/usr/bin/env python3
"""Phần tính Từ trường số cho trang tutruongso.nhanviec.vn.

Nguồn duy nhất của cách tính và nội dung diễn giải: knowledge-base/metaphysics-base-data.md mục 7
"Từ trường số (nội dung hướng trainer) và công cụ số học". Sửa nội dung ở đó trước, rồi chép đúng sang đây.

- Mệnh: tổng mọi chữ số của ngày tháng năm sinh, rút gọn như số đường đời của thần số học (giữ số 11, 22, 33).
- Vận: tổng giá trị chữ cái của họ và tên đầy đủ theo bảng Pythagoras, rút gọn như số sứ mệnh (giữ số 11, 22, 33).
- Trở ngại = |Mệnh - Vận|, Đỉnh thành công = Mệnh + Vận, Nhân bản = Mệnh × Vận, tính trên số một chữ số của Mệnh và Vận.

Chỉ dùng thư viện chuẩn của Python. Không ghi lại dữ liệu người dùng nhập.
"""
import datetime
import unicodedata

MASTER_NUMBERS = (11, 22, 33)

LIFE_SECTION = {
    1: {'name': 'Kết nối', 'branches': 'Kết nối tài chính, kết nối thị trường, kết nối con người',
        'category': 'Tài chính: tiền ngắn hạn, cơ hội mới'},
    2: {'name': 'Đàm phán', 'branches': 'Chia sẻ', 'category': 'Con người: giữ người'},
    3: {'name': 'Marketing', 'branches': 'Marketing, ngôn ngữ', 'category': 'Thị trường: dịch vụ'},
    4: {'name': 'Bán hàng', 'branches': 'Xây dựng nền tảng', 'category': 'Tài chính: dòng tiền, nền tảng'},
    5: {'name': 'Nghiên cứu và phát triển',
        'branches': 'Tính logic, kiên định. Đối tượng nghiên cứu có thể gồm thị trường, sản phẩm, dịch vụ và quy trình.',
        'category': 'Thị trường: sản phẩm dịch vụ, như quán cà phê hoặc quán ăn có địa điểm kinh doanh cố định'},
    6: {'name': 'Điều hành',
        'branches': 'Quy trình, văn hoá, điều hành và đối tác. Khi làm việc với đối tác, cần làm rõ quyền lợi và lợi ích của các bên.',
        'category': 'Con người: chăm người'},
    7: {'name': 'Tài chính', 'branches': 'Thường liên quan đến bất động sản', 'category': 'Tài chính: đầu tư, dài hạn, cơ hội xa'},
    8: {'name': 'Kinh doanh', 'branches': 'Hệ thống, chính sách, chiến lược, cố vấn chiến lược', 'category': 'Thị trường: sản phẩm'},
    9: {'name': 'Chăm sóc khách hàng', 'branches': 'Đào tạo, vai trò người thầy', 'category': 'Con người: kéo người'},
}

LEVEL_BY_NUMBER = {1: 'Nhận biết', 2: 'Nhận biết', 3: 'Nhận biết',
                   4: 'Thấu hiểu', 5: 'Thấu hiểu', 6: 'Thấu hiểu',
                   7: 'Vận dụng', 8: 'Vận dụng', 9: 'Vận dụng'}

# Bốn bước ở các số 1, 2, 3, 4 đối chiếu qua bóng với các số 6, 7, 8, 9.
STEP_BY_NUMBER = {1: 'Mục tiêu, định hướng', 2: 'Kế hoạch', 3: 'Quy trình', 4: 'Thực thi'}

SPIRIT_SECTION = {
    1: {'group': 'Địa · Năng lượng · Đạo Mẫu Việt Nam', 'position': 'Địa của Địa', 'meaning': 'Mộ, thổ địa, phần dưới đất, các thần'},
    4: {'group': 'Địa · Năng lượng · Đạo Mẫu Việt Nam', 'position': 'Nhân của Địa', 'meaning': 'Gia tiên, các cảnh cùng sống với con người'},
    7: {'group': 'Địa · Năng lượng · Đạo Mẫu Việt Nam', 'position': 'Thiên của Địa', 'meaning': 'Các thánh nhân, các vị thánh được thờ'},
    2: {'group': 'Nhân · Tần số · Đạo Phật', 'position': 'Địa của Nhân',
        'meaning': 'Tâm địa, phần sâu bên trong con người, tu Kim Cang thừa, tự tu tâm'},
    6: {'group': 'Nhân · Tần số · Đạo Phật', 'position': 'Nhân của Nhân', 'meaning': 'Tu Tiểu thừa, các chú, Chú Đại Bi'},
    9: {'group': 'Nhân · Tần số · Đạo Phật', 'position': 'Thiên của Nhân', 'meaning': 'Hưởng phước các thánh nhân, tu Đại thừa'},
    3: {'group': 'Thiên · Từ trường · Đạo Lão Tử', 'position': 'Địa của Thiên',
        'meaning': 'Từ trường thuộc Thiên có thể xử lý những việc liên quan đến Địa'},
    5: {'group': 'Thiên · Từ trường · Đạo Lão Tử', 'position': 'Nhân của Thiên', 'meaning': 'Từ trường đặc biệt, hội tụ và định'},
    8: {'group': 'Thiên · Từ trường · Đạo Lão Tử', 'position': 'Thiên của Thiên', 'meaning': 'Từ trường cho kinh doanh'},
}

RESULT_DESCRIPTION = {
    'destiny': 'Mệnh là nghiệp: bài học người đó vẫn sẽ đi qua để thấu hiểu và buông bỏ.',
    'fortune': 'Vận là phước: hướng phát huy để tạo phước, đạt kết quả tốt nhất và giữ kết quả đến cùng.',
    'obstacle': 'Trở ngại: điều cần bổ sung để hoàn thiện.',
    'peak': 'Đỉnh thành công: năng lực phát huy và đích hướng tới.',
    'humanity': 'Nhân bản: tích của Mệnh và Vận.',
}

RESULT_LABEL = {'destiny': 'Mệnh', 'fortune': 'Vận', 'obstacle': 'Trở ngại', 'peak': 'Đỉnh thành công', 'humanity': 'Nhân bản'}


class InputError(ValueError):
    """Dữ liệu nhập không hợp lệ; thông điệp viết tiếng Việt để hiện thẳng cho người dùng."""


def digit_sum(value):
    return sum(int(character) for character in str(value))


def reduce_number(value, keep_master=True):
    """Cộng dồn chữ số tới khi còn một chữ số; giữ 11, 22, 33 khi keep_master là True."""
    while value > 9 and not (keep_master and value in MASTER_NUMBERS):
        value = digit_sum(value)
    return value


def letter_value(letter):
    """Bảng Pythagoras: A, J, S = 1; B, K, T = 2; …; I, R = 9."""
    return (ord(letter) - ord('A')) % 9 + 1


def normalize_name(full_name):
    """Bỏ dấu tiếng Việt, đổi Đ thành D, chỉ giữ chữ cái A tới Z."""
    text = unicodedata.normalize('NFC', full_name).replace('Đ', 'D').replace('đ', 'd')
    text = ''.join(character for character in unicodedata.normalize('NFD', text) if unicodedata.category(character) != 'Mn')
    return ''.join(character for character in text.upper() if 'A' <= character <= 'Z')


def parse_birth_date(day, month, year):
    try:
        birth_date = datetime.date(int(year), int(month), int(day))
    except (TypeError, ValueError):
        raise InputError('Ngày sinh không hợp lệ. Hãy nhập đúng ngày, tháng, năm dương lịch.')
    if birth_date.year < 1900 or birth_date > datetime.date.today():
        raise InputError('Ngày sinh không hợp lệ. Năm sinh phải từ 1900 tới nay.')
    return birth_date


def age_on(birth_date, today):
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))


def describe_number(value):
    """Nội dung diễn giải của một số. Số lớn hơn 9 được tra bảng theo số rút gọn một chữ số."""
    lookup = reduce_number(value, keep_master=False) if value > 9 else value
    shadow = (lookup + 5) % 10
    description = {'value': value, 'lookup': lookup, 'shadow': shadow}
    if lookup == 0:
        description['note'] = 'Mệnh và Vận bằng nhau nên Trở ngại bằng 0. Số 0 có bóng là số 5.'
        return description
    description['life'] = LIFE_SECTION[lookup]
    description['level'] = LEVEL_BY_NUMBER[lookup]
    description['spirit'] = SPIRIT_SECTION[lookup]
    if lookup in STEP_BY_NUMBER:
        description['step'] = f'Số {lookup} là bước {STEP_BY_NUMBER[lookup]}; bóng của nó là số {shadow}.'
    elif shadow in STEP_BY_NUMBER:
        description['step'] = f'Số {lookup} là bóng của số {shadow}, bước {STEP_BY_NUMBER[shadow]}.'
    return description


def calculate(full_name, day, month, year, today=None):
    today = today or datetime.date.today()
    full_name = (full_name or '').strip()
    if len(full_name) > 120:
        raise InputError('Họ và tên quá dài.')
    letters = normalize_name(full_name)
    if len(letters) < 2:
        raise InputError('Hãy nhập họ và tên đầy đủ như trong giấy khai sinh.')
    birth_date = parse_birth_date(day, month, year)
    if age_on(birth_date, today) < 18:
        raise InputError('Trang này chỉ dành cho người từ 18 tuổi trở lên.')

    date_digits = birth_date.strftime('%d%m%Y')
    destiny_full = reduce_number(digit_sum(date_digits))
    fortune_full = reduce_number(sum(letter_value(letter) for letter in letters))
    destiny = reduce_number(destiny_full, keep_master=False)
    fortune = reduce_number(fortune_full, keep_master=False)

    values = {
        'destiny': destiny,
        'fortune': fortune,
        'obstacle': abs(destiny - fortune),
        'peak': destiny + fortune,
        'humanity': destiny * fortune,
    }
    display = {key: str(value) for key, value in values.items()}
    if destiny_full != destiny:
        display['destiny'] = f'{destiny_full}/{destiny}'
    if fortune_full != fortune:
        display['fortune'] = f'{fortune_full}/{fortune}'

    results = []
    for key, value in values.items():
        results.append({'key': key, 'label': RESULT_LABEL[key], 'display': display[key],
                        'summary': RESULT_DESCRIPTION[key], 'detail': describe_number(value)})
    return {'results': results}


if __name__ == '__main__':
    import json
    import sys
    if len(sys.argv) != 5:
        sys.exit('Cách dùng: calculation.py "<họ và tên>" <ngày> <tháng> <năm>')
    print(json.dumps(calculate(*sys.argv[1:]), ensure_ascii=False, indent=2))
