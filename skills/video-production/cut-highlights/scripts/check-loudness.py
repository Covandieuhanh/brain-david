# Soát điểm cắt bằng độ lớn tiếng thật: check-loudness.py <dự án> [mã phương án]
# Mốc từ của Whisper hay lệch ở chỗ ngắt câu (chữ đầu bị kéo sớm vào khoảng lặng, chữ cuối kéo dài) → cắt theo đó dễ tràn đuôi
# chữ câu trước hoặc mất đầu chữ. Script đọc checks/source/loudness-005s.txt (create-highlights.sh tạo, 0,05 s/dòng) và options.json,
# với mỗi câu in dải độ lớn quanh start/end (█ có tiếng · ▁ lặng) + mốc đề xuất:
#   start → chỗ tiếng bắt đầu sau khoảng lặng chứa/đứng trước mốc Whisper (lặng bắt đầu không muộn hơn start + 0,3 s, dứt không muộn hơn start + 1,8 s)
#   end   → chỗ tiếng dứt ở khoảng lặng ĐẦU TIÊN bắt đầu sau chữ cuối (từ end − 0,15 s, trong 1 s) — không lấy chỗ ngập
#           ngừng giữa câu (đã gặp: "…nhìn nhận được ‖ mình là ai" — lấy lặng dài nhất sẽ cắt mất "là ai")
# "⚠ nói liền" = không có khoảng lặng ít nhất 0,15 s đúng chỗ (câu nối liền câu khác) → giữ mốc Whisper, đối chiếu lời ở bước kiểm
# (cut-highlights.py chép lời lại bản cắt). "⚠ lệch > 1 s" = mốc Whisper sai nhiều, xem kỹ dải trước khi theo.
# Chỉ in — Claude sửa options.json theo đề xuất hợp lý rồi chạy cut-highlights.py.
import json, os, sys

project_dir = os.path.expanduser(sys.argv[1]); only = sys.argv[2] if len(sys.argv) > 2 else None
loudness = [tuple(map(float, line.split())) for line in open(os.path.join(project_dir, "checks/source/loudness-005s.txt")) if line.strip()]
levels = sorted(level for _, level in loudness)
percentile_10, percentile_50 = levels[len(levels) // 10], levels[len(levels) // 2]
THRESHOLD = percentile_10 + 0.35 * (percentile_50 - percentile_10)   # nền ồn → lời nói: ngưỡng gần phía nền (thu ngoài trời/podcast có nhạc vẫn bắt được)
STEP, MIN_QUIET_CELLS = 0.05, 3              # một khoảng lặng ít nhất 3 ô = 0,15 s
index_of = lambda seconds: max(0, min(len(loudness) - 1, round(seconds / STEP)))
is_loud = lambda i: loudness[i][1] >= THRESHOLD


def quiet_runs(start, end):
    runs, run_start = [], None
    for i in range(index_of(start), index_of(end) + 1):
        if not is_loud(i): run_start = i if run_start is None else run_start
        else:
            if run_start is not None and i - run_start >= MIN_QUIET_CELLS: runs.append((run_start, i))
            run_start = None
    if run_start is not None and index_of(end) + 1 - run_start >= MIN_QUIET_CELLS: runs.append((run_start, index_of(end) + 1))
    return runs


def loudness_strip(seconds, before, after):
    first, last = index_of(seconds - before), index_of(seconds + after)
    return "".join(("│" if i == index_of(seconds) else "") + ("█" if is_loud(i) else "▁") for i in range(first, last + 1))


plan = json.load(open(os.path.join(project_dir, "options.json"), encoding="utf-8"))
print(f"Ngưỡng có tiếng {THRESHOLD:.1f} dB (nền {percentile_10:.0f}, giữa {percentile_50:.0f}) · │ = mốc hiện tại · mỗi ô 0,05 s")
for option in plan["options"]:
    if only and option["id"] != only: continue
    print(f"\n=== Phương án {option['id']}")
    for number, piece in enumerate(option["pieces"], 1):
        start, end = piece["start"], piece["end"]
        start_runs = [run for run in quiet_runs(start - 0.8, start + 1.8) if run[0] <= index_of(start + 0.3) and run[1] <= index_of(start + 1.8)]
        suggested_start = round(start_runs[-1][1] * STEP, 2) if start_runs else None
        end_runs = [run for run in quiet_runs(end - 0.15, end + 1.0) if run[0] >= index_of(end - 0.15)]
        suggested_end = round(end_runs[0][0] * STEP, 2) if end_runs else None
        far = lambda suggested, current: "  ⚠ lệch > 1 s" if abs(suggested - current) > 1 else ""
        start_text = f"{suggested_start:.2f}{far(suggested_start, start)}" if suggested_start is not None else "⚠ nói liền"
        end_text = f"{suggested_end:.2f}{far(suggested_end, end)}" if suggested_end is not None else "⚠ nói liền"
        print(f"{number}. {piece.get('role', '')} «{piece.get('text', '')[:60]}»")
        print(f"   start {start:7.2f} → {start_text:>10}   {loudness_strip(start, 0.8, 1.8)}")
        print(f"   end   {end:7.2f} → {end_text:>10}   {loudness_strip(end, 1.0, 1.0)}")
