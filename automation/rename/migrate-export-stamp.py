#!/usr/bin/env python3
"""Chuyển dấu xuất chính thức (checks/export-stamp.json) từ khoá tiếng Việt cũ sang khoá tiếng Anh mới.

Cách dùng: python3 -I migrate-export-stamp.py <đường dẫn export-stamp.json> [--write]
Không có --write thì chỉ in bản sau khi chuyển, không ghi tệp.
Vân tay sha256 giữ nguyên, nên check-final.py vẫn đối chiếu được với bản cuối đã xuất.
Khoá đã là tên mới thì giữ nguyên; tệp đã chuyển rồi chạy lại không đổi gì.
"""
import json, sys

KEY_RENAMES = {  # keep-old-name: cột trái là khoá cũ của dấu xuất đã có
    "luc": "timestamp", "lenh": "command", "rong": "width", "cao": "height", "nen": "base",
    "canh": "scenes", "lop": "layers", "bo_qua_soat": "skip_scene_review",
    "giay_nen": "base_seconds", "giay_xuat": "exported_seconds",
    "sha_truoc_teaser": "sha256_before_teaser", "gioi_thieu": "teaser_seconds",
}

def migrate(stamp):
    migrated = {}
    for key, value in stamp.items():
        new_key = KEY_RENAMES.get(key, key)
        if new_key in migrated and new_key != key: continue   # khoá mới đã có sẵn thì giữ giá trị của khoá mới
        migrated[new_key] = value
    return migrated

if __name__ == "__main__":
    arguments = [argument for argument in sys.argv[1:] if not argument.startswith("--")]
    if not arguments: sys.exit("cách dùng: migrate-export-stamp.py <export-stamp.json> [--write]")
    stamp_path = arguments[0]
    stamp = json.load(open(stamp_path, encoding="utf-8"))
    migrated = migrate(stamp)
    leftover = [key for key in migrated if key in KEY_RENAMES]
    if leftover: sys.exit(f"⛔ còn khoá cũ chưa chuyển: {leftover}")
    if "--write" in sys.argv:
        json.dump(migrated, open(stamp_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"đã chuyển {sum(1 for key in stamp if key in KEY_RENAMES)} khoá → {stamp_path}")
    else:
        print(json.dumps(migrated, ensure_ascii=False, indent=1))
