# Cắt khoảng lặng BÊN TRONG câu cho video ngắn (David chốt 2026-11-04: "sao chép chuẩn kênh lớn" — DOAC, Hormozi, Jay Shetty
# cắt sạch khoảng chết, nhịp nói liền). Dùng chung cho cut-highlights.py (bản kiểm lời, nhánh podcast) và highlight-cut-list.py (nhánh người nói).
# split(project_dir, start, end) → các đoạn giữ [(start1, end1), …] trong [start, end]: mỗi khoảng lặng từ MIN_GAP giây trở lên
# (theo checks/source/loudness-005s.txt, cùng ngưỡng check-loudness.py) bị rút còn 2 × KEEP giây. Không can thiệp vào 0,25 s đầu/cuối câu.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../modules")); import brand_profile   # tham số: brand-profiles/highlights
_HIGHLIGHT_PROFILE = brand_profile.load('highlights')
STEP = 0.05
MIN_GAP, KEEP, EDGE = brand_profile.get(_HIGHLIGHT_PROFILE, 'silence_cut.within_sentence_min_seconds', 0.45), brand_profile.get(_HIGHLIGHT_PROFILE, 'silence_cut.keep_seconds', 0.12), 0.25
_cache = {}


def _load(project_dir):
    if project_dir not in _cache:
        loudness = [tuple(map(float, line.split())) for line in open(os.path.join(project_dir, "checks/source/loudness-005s.txt")) if line.strip()]
        levels = sorted(level for _, level in loudness)
        percentile_10, percentile_50 = levels[len(levels) // 10], levels[len(levels) // 2]
        _cache[project_dir] = (loudness, percentile_10 + 0.35 * (percentile_50 - percentile_10))
    return _cache[project_dir]


def split(project_dir, start, end):
    if not os.path.exists(os.path.join(project_dir, "checks/source/loudness-005s.txt")):
        return [(start, end)]
    loudness, threshold = _load(project_dir)
    first_index, last_index = round((start + EDGE) / STEP), round((end - EDGE) / STEP)
    keep, current, quiet_start = [], start, None
    for i in range(max(0, first_index), min(len(loudness), last_index + 1)):
        if loudness[i][1] < threshold:
            quiet_start = i if quiet_start is None else quiet_start
            continue
        if quiet_start is not None and (i - quiet_start) * STEP >= MIN_GAP:
            keep.append((current, quiet_start * STEP + KEEP)); current = i * STEP - KEEP
        quiet_start = None
    keep.append((current, end))
    return [(round(part_start, 3), round(part_end, 3)) for part_start, part_end in keep if part_end - part_start > 0.1]
