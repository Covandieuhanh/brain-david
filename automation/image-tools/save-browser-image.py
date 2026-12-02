#!/usr/bin/env python3
"""Lưu ảnh lấy từ trang web trong trình duyệt tách biệt của AI (ví dụ ảnh ChatGPT vừa vẽ) ra tệp, không mở hộp thoại nào trên máy David.

Cách lấy dữ liệu ảnh trên trang (chạy bằng công cụ chạy JavaScript của trình duyệt tách biệt):
    const img=document.querySelector('main img[alt^="Ảnh được tạo"]');
    const c=document.createElement('canvas'); c.width=img.naturalWidth; c.height=img.naturalHeight;
    c.getContext('2d').drawImage(img,0,0); 'IMAGEDATA1:'+c.toDataURL('image/jpeg',0.95)+':END'
Trang có nhiều ảnh thì chọn theo thuộc tính alt ("Ảnh được tạo 2") hoặc đánh số IMAGEDATA1, IMAGEDATA2.
Kết quả quá dài nên công cụ ghi ra một tệp kết quả; lệnh này đọc tệp đó.

Cách dùng: python3 -I save-browser-image.py <tệp kết quả của công cụ> <thư mục lưu> [tiền tố tên tệp]
Kết quả: <tiền tố>-<số thứ tự>.png cho từng ảnh tìm thấy (đổi sang PNG bằng thư viện Pillow); máy chưa có Pillow thì giữ tệp gốc .jpg.

Không dùng: thẻ tải xuống trên trang (mở hộp thoại lưu tệp trên màn hình David), bộ nhớ tạm, token hay cookie đăng nhập.
"""
import base64
import pathlib
import re
import sys

if len(sys.argv) < 3:
    sys.exit("Cách dùng: python3 -I save-browser-image.py <tệp kết quả của công cụ> <thư mục lưu> [tiền tố tên tệp]")

result_text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
output_directory = pathlib.Path(sys.argv[2])
output_directory.mkdir(parents=True, exist_ok=True)
file_prefix = sys.argv[3] if len(sys.argv) > 3 else "browser-image"

matches = re.findall(r"IMAGEDATA(\d*):data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)", result_text)
if not matches:
    sys.exit("Không tìm thấy dữ liệu ảnh có dấu IMAGEDATA trong tệp kết quả.")
for position, (number, image_format, encoded_data) in enumerate(matches, start=1):
    image_bytes = base64.decodebytes(encoded_data.encode("ascii"))
    output_path = output_directory / f"{file_prefix}-{number or position}.png"
    try:
        import io
        from PIL import Image
        Image.open(io.BytesIO(image_bytes)).save(output_path)
    except ImportError:
        output_path = output_path.with_suffix(".jpg" if image_format == "jpeg" else ".png")
        output_path.write_bytes(image_bytes)
    print("Đã lưu:", output_path)
