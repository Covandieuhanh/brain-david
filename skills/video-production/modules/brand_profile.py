"""Đọc HỒ SƠ THAM SỐ (video-production/profile): load('talking-video') → shared.json gộp với talking-video.json (khoá loại ghi đè, gộp sâu).
Mọi script lấy con số từ đây — đổi tham số chỉ sửa tệp hồ sơ, không sửa mã. get(config, 'silence_cut.long.min_seconds', 1.2) có mặc định.
Khoá trong tệp hồ sơ (brand-profiles/*.json) do tệp hồ sơ quy định, mô-đun này không đổi tên khoá."""
import json, os
PROFILES_DIR = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "brand-profiles")
def _merge(base, override):
    merged = dict(base)
    for key, value in override.items():
        merged[key] = _merge(merged[key], value) if isinstance(value, dict) and isinstance(merged.get(key), dict) else value
    return merged
def load(profile_type):
    """profile_type có thể là nhiều lớp nối bằng "+" (khuôn dựng duy nhất: "talking-video+highlights"), lớp sau ghi đè lớp trước."""
    config = json.load(open(os.path.join(PROFILES_DIR, "shared.json"), encoding="utf-8"))
    for layer in profile_type.split("+"):
        path = os.path.join(PROFILES_DIR, layer + ".json")
        if os.path.exists(path): config = _merge(config, json.load(open(path, encoding="utf-8")))
    return config
def get(config, path, default=None):
    for key in path.split("."):
        if not isinstance(config, dict) or key not in config: return default
        config = config[key]
    return config
def dump(profile_type, destination):
    """Chép hồ sơ đã gộp vào dự án (motion/src/profile.json) cho khung dựng đọc."""
    json.dump(load(profile_type), open(destination, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 2: dump(sys.argv[1], sys.argv[2]); print(sys.argv[2])
    else: print(json.dumps(load(sys.argv[1] if len(sys.argv) > 1 else "shared"), ensure_ascii=False, indent=1))
