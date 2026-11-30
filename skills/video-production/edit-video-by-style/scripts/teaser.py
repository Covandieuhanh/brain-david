# TEASER MỞ ĐẦU cho video dài (David duyệt 2026-11-04 — học Have A Sip #118, Tuấn Tiền Tỉ, Trấn Thành: 15–30 s câu then chốt trước
# khi chào): teaser.py <dự án> <từ-đến> [<từ-đến> …]   (giây trong final-video.mp4 bản đã dựng, vd 812.4-818.9)
# Chọn 2–3 câu then chốt (nguyên văn, trọn câu — mốc lấy từ phụ đề), tổng 15–25 s. Cắt cứng, đã có sẵn phụ đề/đồ hoạ của bản dựng;
# điểm nối fade âm 30 ms + 0,25 s đen nhẹ cuối teaser rồi vào video. Giữ bản cũ là final-video-without-teaser.mp4.
# Ghi publishing/teaser.json {duration} → chapters.py tự cộng độ dài teaser vào mốc chương.
import json, os, subprocess, sys
project_dir = os.path.expanduser(sys.argv[1]); segments = [tuple(map(float, span.split("-"))) for span in sys.argv[2:]]
env = dict(os.environ, PATH="/opt/homebrew/bin:" + os.environ.get("PATH", ""))
source_path = os.path.join(project_dir, "final-video-without-teaser.mp4")
final_path = os.path.join(project_dir, "final-video.mp4")
if not os.path.exists(source_path): os.rename(final_path, source_path)
# Mỗi đoạn teaser là một đầu vào riêng (-ss/-t): dùng chung một đầu vào cho nhiều nhánh làm ffmpeg giữ cả video trong bộ nhớ
# → video dài bị hệ điều hành giết (SIGKILL, 08/11/2026)
filters, concat_inputs, inputs = [], "", []
for i, (start, end) in enumerate(segments):
    duration = end - start; is_last = i == len(segments) - 1
    inputs += ["-ss", f"{start:.3f}", "-t", f"{duration:.3f}", "-i", source_path]
    filters.append(f"[{i}:v]setpts=PTS-STARTPTS" + (f",fade=t=out:st={duration - 0.25:.3f}:d=0.25" if is_last else "") + f"[v{i}]")
    filters.append(f"[{i}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={max(0, duration - 0.03):.3f}:d=0.03[a{i}]")
    concat_inputs += f"[v{i}][a{i}]"
count = len(segments)
filters.append(f"{concat_inputs}[{count}:v][{count}:a]concat=n={count + 1}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-i", source_path, "-filter_complex", ";".join(filters), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", final_path], check=True, env=env)
teaser_duration = round(sum(end - start for start, end in segments), 3)
os.makedirs(os.path.join(project_dir, "publishing"), exist_ok=True)
json.dump({"duration": teaser_duration, "segments": segments}, open(os.path.join(project_dir, "publishing/teaser.json"), "w"))
print(f"teaser {teaser_duration:.1f} s ({len(segments)} đoạn) → {final_path}  · bản không teaser: {source_path}")
# Cập nhật dấu xuất chính thức (quy trình phiếu việc, mã A10): chỉ khi bản không teaser đúng là bản đã có dấu (vân tay khớp); không thì bỏ dấu, phải xuất lại
stamp_path = os.path.join(project_dir, "checks/export-stamp.json")
if os.path.exists(stamp_path):
    import hashlib
    def file_sha256(file_path):
        hasher = hashlib.sha256()
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(1 << 20), b""): hasher.update(chunk)
        return hasher.hexdigest()
    stamp = json.load(open(stamp_path, encoding="utf-8"))
    source_sha = file_sha256(source_path)
    if source_sha in (stamp.get("sha256"), stamp.get("sha256_before_teaser")):   # lần đầu: src là bản vừa có dấu; chạy lại teaser: src là bản trước teaser đã ghi
        stamp.update(sha256_before_teaser=source_sha, sha256=file_sha256(final_path), teaser_seconds=teaser_duration, command=stamp.get("command", "").split(" + ")[0] + " + teaser.py",
                  exported_seconds=round(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", final_path], env=env).decode()), 2))
        json.dump(stamp, open(stamp_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    else:
        os.remove(stamp_path)
        print("⛔ bản không teaser không phải bản có dấu xuất chính thức: đã bỏ dấu xuất; xuất lại bằng export-final.py rồi chạy teaser")
