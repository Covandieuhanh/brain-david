#!/usr/bin/env python3
"""Bảng thay từ khẩu ngữ → thuật ngữ chuẩn (nguồn duy nhất: knowledge-base/glossary.md mục "Thuật ngữ trong văn bản").
Dùng bởi check-wording.py (quét, và --fix để thay). Không đụng vào lời trích trong ngoặc kép (lời David, lời nguồn) và dòng trích dẫn (> ).
Thêm từ mới: thêm một cặp vào REPLACEMENTS (thứ tự: cụm dài trước cụm ngắn) và một dòng vào bảng thuật ngữ."""
import re, unicodedata

# (từ cũ, từ chuẩn) — cụm dài đứng trước cụm ngắn cùng gốc
REPLACEMENTS = [
 ('Không móc được vào', 'Không liên kết được với'), ('móc được vào', 'liên kết được với'), ('móc vào', 'liên kết với'), ('Móc vào', 'Liên kết với'),
 ('Nhà duy nhất của', 'Nguồn duy nhất của'), ('nhà duy nhất của', 'nguồn duy nhất của'), ('nhà duy nhất', 'nguồn duy nhất'), ('Nhà duy nhất', 'Nguồn duy nhất'),
 ('Một ý một nhà', 'Một ý một nguồn duy nhất'), ('một ý một nhà', 'một ý một nguồn duy nhất'), ('mỗi ý chỉ **một nhà**', 'mỗi ý chỉ **một nguồn duy nhất**'),
 ('mỗi ý một nhà', 'mỗi ý một nguồn duy nhất'), ('Mỗi ý một nhà', 'Mỗi ý một nguồn duy nhất'), ('một nhà', 'một nguồn duy nhất'), ('Một nhà', 'Một nguồn duy nhất'),
 ('nhà của', 'nguồn của'), ('Nhà của', 'Nguồn của'), ('Nhà: `', 'Nguồn duy nhất: `'), ('nhà: `', 'nguồn duy nhất: `'), ('(nhà: ', '(nguồn duy nhất: '),
 ('Đã có nhà chưa?', 'Đã có nguồn duy nhất chưa?'), ('có nhà trong', 'có nguồn trong'), ('có nhà', 'có nguồn duy nhất'), ('nhà mới ở', 'nguồn mới ở'), ('nhà mới', 'nguồn mới'),
 ('Đề xuất nhà:', 'Đề xuất nguồn:'), ('nhà nên ở', 'nguồn nên ở'), ('Nhà nên ở', 'Nguồn nên ở'), ('MÁY ĐO', 'CÔNG CỤ ĐO'), ('MÁY CHẤM', 'CÔNG CỤ CHẤM'), ('thiếu nhà', 'thiếu nguồn'), ('mất nhà', 'mất nguồn'), ('nhà ở `', 'nguồn ở `'), ('nhà ở khối', 'nguồn ở khối'), ('nhà ở rules', 'nguồn ở rules'), ('nay nhà ở', 'nay nguồn ở'), ('nhà chính', 'nguồn chính'), ('nhà luật', 'nguồn luật'), ('nhà chi tiết', 'nguồn chi tiết'), ('Gộp nhà', 'Gộp nguồn'), ('chốt nhà', 'chốt nguồn'), ('theo nhà', 'theo nguồn'), ('(nhà)', '(nguồn)'), ('đúng nhà', 'đúng nguồn'), ('nhiều nhà', 'nhiều nguồn'), ('nhà chung', 'nguồn chung'), ('nhà riêng của luật', 'nguồn riêng của luật'), ('về nhà nào', 'về nguồn nào'), ('nhà nào', 'nguồn nào'),
 ('Luật đi lên', 'Luật thăng cấp'), ('luật đi lên', 'luật thăng cấp'), ('đi lên tầng', 'thăng cấp lên tầng'), ('biểu đồ đi lên', 'biểu đồ tăng'),
 ('→ tỉa →', '→ cắt giảm →'), ('chưng cất, tỉa, dọn', 'chưng cất, cắt giảm, dọn'), ('đề xuất tỉa', 'đề xuất cắt giảm'), ('tỉa:', 'cắt giảm:'), ('Tỉa:', 'Cắt giảm:'), ('(tỉa)', '(cắt giảm)'),
 ('máy gác cổng', 'cổng kiểm soát'), ('Máy gác cổng', 'Cổng kiểm soát'), ('gác cổng', 'cổng kiểm soát'),
 ('người đọc lạnh', 'người đọc mới'), ('Người đọc lạnh', 'Người đọc mới'), ('xem lạnh', 'xem với góc nhìn mới'),
 ('Đến tận nơi xem', 'Kiểm tra tại hiện trường'), ('đến tận nơi xem', 'kiểm tra tại hiện trường'),
 ('sửa tay', 'sửa thủ công'), ('Sửa tay', 'Sửa thủ công'), ('làm tay', 'làm thủ công'), ('gộp tay', 'gộp thủ công'),
 ('máy kiểm', 'công cụ kiểm tra'), ('Máy kiểm', 'Công cụ kiểm tra'), ('MÁY KIỂM', 'CÔNG CỤ KIỂM TRA'), ('máy chấm', 'công cụ chấm'), ('Máy chấm', 'Công cụ chấm'), ('máy đo', 'công cụ đo'), ('Máy đo', 'Công cụ đo'),
 ('luật đang sống', 'luật hiện hành'), ('Luật đang sống', 'Luật hiện hành'), ('hai bản cùng sống', 'hai bản cùng tồn tại'),
 ('câu đắt nhất', 'câu then chốt'), ('câu đắt', 'câu then chốt'), ('Câu đắt', 'Câu then chốt'),
 ('chỗ vấp', 'lỗi đã gặp'), ('chỗ kẹt', 'vướng mắc'), ('Chỗ kẹt', 'Vướng mắc'), ('kẹt việc lặp lại', 'vướng việc lặp lại'),
 ('làm dở', 'làm chưa xong'), ('Làm dở', 'Làm chưa xong'),
 ('giữ Mac nhẹ', 'giữ dung lượng Mac thấp'), ('Giữ Mac nhẹ', 'Giữ dung lượng Mac thấp'), ('nhẹ máy', 'giải phóng dung lượng máy'), ('nhẹ bộ nhớ', 'giải phóng dung lượng'),
 ('bịa ca', 'bịa đặt trường hợp'), ('bịa', 'bịa đặt'), ('Bịa', 'Bịa đặt'), ('trôi nổi', 'không rõ nguồn gốc'),
 ('file quá nặng', 'file dung lượng quá lớn'), ('file nặng', 'file dung lượng lớn'), ('dựng nặng', 'dựng công phu'),
 ('bị đụng tới', 'bị ảnh hưởng'), ('bị đụng:', 'bị can thiệp:'), ('không cần đụng tới', 'không cần can thiệp'), ('Không cần đụng tới', 'Không cần can thiệp'), ('không đụng vào', 'không can thiệp vào'), ('Không đụng vào', 'Không can thiệp vào'), ('không đụng', 'không can thiệp vào'), ('Không đụng', 'Không can thiệp vào'), ('đụng vào', 'can thiệp vào'), ('đụng tới', 'liên quan tới'), ('đụng luật', 'xung đột với luật'), ('đụng tài khoản', 'thao tác tài khoản'), ('đụng skill', 'xung đột với skill'), ('đụng bộ khác', 'liên quan tới bộ khác'), ('đụng David', 'cần David'), ('việc đụng', 'việc liên quan'),
 ('dính tới', 'liên quan tới'), ('dính lỗi', 'mắc lỗi'), ('cũng dính)', 'cũng mắc lỗi)'),
 ('soi bằng', 'xét bằng'), ('Cách soi', 'Cách xét'), ('soi mục tiêu', 'xét mục tiêu'), ('tự soi lỗi', 'tự kiểm lỗi'), ('soi lỗi', 'kiểm lỗi'), ('soi cảnh', 'kiểm cảnh'), ('soi chữ', 'kiểm chữ'), ('soi phụ đề', 'kiểm phụ đề'), ('soi lại', 'kiểm lại'),
 ('lọt từ câu bên cạnh', 'tràn từ câu bên cạnh'), ('lọt chữ', 'tràn chữ'), ('lọt vùng đỏ', 'tràn vào vùng đỏ'),
 ('ca thật', 'trường hợp thực tế'), ('Ca thật', 'Trường hợp thực tế'), ('ca mẫu', 'trường hợp mẫu'), ('Ca mẫu', 'Trường hợp mẫu'), ('ca khách', 'trường hợp khách'), ('Ca khách', 'Trường hợp khách'), ('ca cùng gốc', 'trường hợp cùng gốc'),
 ('số cứng', 'số cố định'), ('Số cứng', 'Số cố định'), ('lịch cứng', 'lịch cố định'), ('Lịch cứng', 'Lịch cố định'), ('Kẹt ', 'Vướng '), ('mốc cứng', 'mốc cố định'), ('giới hạn cứng', 'giới hạn cố định'),
 ('báo xong khi', 'báo hoàn thành khi'), ('Báo xong khi', 'Báo hoàn thành khi'), ('## Xong khi', '## Tiêu chí nghiệm thu'), ('**Xong khi', '**Tiêu chí nghiệm thu'), ('| Xong khi |', '| Tiêu chí nghiệm thu |'), ('Xong khi:', 'Tiêu chí nghiệm thu:'), ('Xong khi', 'Hoàn thành khi'), ('xong khi', 'hoàn thành khi'), ('điểm duyệt gửi tin, tài khoản và xoá', 'điểm chặn gửi tin, tài khoản và xoá'), ('Điểm duyệt gửi tin, tài khoản và xoá', 'Điểm chặn gửi tin, tài khoản và xoá'),
 ('bắt chước', 'học theo'), ('Bắt chước', 'Học theo'), ('mối nối', 'điểm nối'), ('Mối nối', 'Điểm nối'), ('Nhà luật', 'Nguồn luật'), ('Câu then chốt nhất', 'Câu then chốt'), ('câu then chốt nhất', 'câu then chốt'),
]
REGEX_REPLACEMENTS = [
 (r'\bép tay\b', 'chỉ định thủ công'), (r'\bÉp tay\b', 'Chỉ định thủ công'), (r'\bbằng tay\b(?! chân)', 'thủ công'),
 (r'\bca đó\b', 'trường hợp đó'), (r'nhật ký ca\b', 'nhật ký trường hợp'), (r'\bThêm ca\b', 'Thêm trường hợp'),
 (r'\b(các|một|nhiều|từng|mỗi|\d+) ca\b', r'\1 trường hợp'), (r'\b(Các|Một|Nhiều|Từng|Mỗi) ca\b', r'\1 trường hợp'),
 (r'\bkhúc\b', 'phân đoạn'), (r'\bKhúc\b', 'Phân đoạn'),
 (r'\bkhuôn\b', 'mẫu'), (r'\bKhuôn\b', 'Mẫu'),
]
# cụm giữ nguyên (không phải khẩu ngữ, hoặc nghĩa khác): thay bằng dấu giữ chỗ trước, trả lại sau
PROTECTED_PHRASES = ['bịa đặt', 'nhà ở xã hội', 'nhà sử học', 'nhà đào tạo', 'nhà sáng lập', 'nhà đầu tư', 'nhà nghiên cứu', 'nhà khoa học', 'nhà văn', 'nhà báo', 'nhà thiết kế', 'nhà phát triển', 'nhà sản xuất', 'nhà cung cấp', 'nhà quản lý', 'nhà lãnh đạo', 'nhà tuyển dụng', 'nhà tư vấn', 'nhà chiến lược', 'nhà phân tích', 'nhà tiếp thị', 'nhà huấn luyện', 'nhà kinh tế', 'nhà tâm lý', 'nhà xuất bản', 'nhà hàng', 'nhà máy', 'nhà kho', 'điệp khúc', 'nhạc khúc', 'dập khuôn', 'rập khuôn', 'khuôn áo', 'Khuôn:', 'máy đo giải pháp', 'bằng tay chân', 'chỗ nói vấp', 'khuôn hình', 'khuôn mặt', 'khuôn khổ', 'khuôn mẫu', 'Khuôn hình', 'Khuôn mặt', 'ca khúc', 'băng dính', 'phần cứng', 'cắt cứng', 'liên kết cứng', 'soi gương', 'soi tỏ', 'check-wording', 'soat', 'soi-']
# từ cũ để quét (chỉ báo, không thay): cụm còn sót sau khi thay
OLD_PHRASES = ['móc vào', 'nhà duy nhất', 'một nhà', 'nhà của', 'luật đi lên', 'gác cổng', 'người đọc lạnh', 'đến tận nơi xem', 'sửa tay', 'ép tay', 'bằng tay',
         'máy kiểm', 'máy đo', 'máy chấm', 'luật đang sống', 'câu đắt', 'chỗ vấp', 'chỗ kẹt', 'làm dở', 'nhẹ máy', 'giữ mac nhẹ', 'trôi nổi', 'file nặng', 'đụng tới',
         'dính tới', 'soi bằng', 'ca thật', 'ca mẫu', 'số cứng', 'lịch cứng', 'bắt chước', 'mối nối', 'chỗ kẹt', 'nhà nên ở', 'đề xuất nhà', 'nhà luật', 'xong khi']

_QUOTE_PATTERN = re.compile(r'("[^"]*"|“[^”]*”|`[^`]*`)')   # lời trích và mã inline: giữ nguyên
_JSON_QUOTE_PATTERN = re.compile(r'(\\"[^"]*?\\")')   # trong JSON: lời trích nằm giữa hai \" (đã thoát)

def _replace_segment(text):
    for i, phrase in enumerate(PROTECTED_PHRASES): text = text.replace(phrase, f'\x00{i}\x00')
    for old, new in REPLACEMENTS: text = text.replace(old, new)
    for old, new in REGEX_REPLACEMENTS: text = re.sub(old, new, text)
    for i, phrase in enumerate(PROTECTED_PHRASES): text = text.replace(f'\x00{i}\x00', phrase)
    return text

def replace_line(line, protect_quotes=True):
    if protect_quotes and line.lstrip().startswith('>'): return line
    if line.startswith('description:'): return _replace_segment(line)   # mô tả đầu file: không phải lời trích
    if not protect_quotes: return _replace_segment(line)
    parts = _QUOTE_PATTERN.split(line)
    return ''.join(part if i % 2 else _replace_segment(part) for i, part in enumerate(parts))

def line_applies(line, kind):
    """Dòng nào được thay/quét: file mã chỉ chú thích và thông báo; file khác mọi dòng."""
    if kind != 'code': return True
    stripped = line.lstrip()
    return stripped.startswith(('#', '//', '"""', '* ', '/*')) or 'print(' in line or 'echo ' in line or 'sys.exit(' in line or 'console.log(' in line

def replace_text(text, kind):
    """kind: 'md' (bảo vệ trích), 'json' (thay hết trong chuỗi), 'code' (chỉ dòng chú thích và thông báo). Chữ đưa về dạng NFC."""
    text = unicodedata.normalize('NFC', text)
    output = []
    for line in text.split('\n'):
        stripped = line.lstrip()
        if kind == 'code':
            output.append(replace_line(line, protect_quotes=False) if line_applies(line, kind) else line)
        elif kind == 'json':
            parts = _JSON_QUOTE_PATTERN.split(line); output.append(''.join(part if i % 2 else _replace_segment(part) for i, part in enumerate(parts)))
        else: output.append(replace_line(line, protect_quotes=True))
    return '\n'.join(output)
