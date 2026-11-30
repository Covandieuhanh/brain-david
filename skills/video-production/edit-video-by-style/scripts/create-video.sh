#!/bin/zsh
# LỆNH TẠO DỰ ÁN CHUNG cho mọi loại video (khuôn dựng duy nhất, David duyệt 30/11/2026):
#   create-video.sh <tên ngắn> <nguồn> [audio]
# Mọi video (bản dài, clip nổi bật, vlog ghép, podcast) đi qua một quy trình dựng và một khuôn dựng duy nhất (assets/remotion-template)
# có đủ kho hiệu ứng. Các video chỉ khác nhau ở tham số:
#   - nguồn có hình người nói hay chỉ có tiếng: tệp không có hình, hoặc tham số thứ ba là "audio" → sân khấu podcast (create-podcast.sh)
#   - số đoạn ghép nhiều hay ít: <nguồn> là MỘT tệp video, hoặc tệp danh sách đoạn .tsv (mỗi dòng: <tệp>\t<giây vào>\t<giây ra>[\tmute][\tx<tốc độ>])
#     → các đoạn được chuẩn về cùng khung, 30 hình/giây, tiếng 48 kHz, mờ tiếng 15/30 ms ở mỗi mối, rồi nối thành media/source-video.mp4
#     (mute: giữ hình, tắt tiếng — cảnh câm của đoạn mở đầu vlog; x1.6: tua đoạn đi đường; x0.4 kèm mute: phát chậm khoảnh khắc cảm xúc)
#   - khung dọc hay ngang: khung theo nguồn; đổi khung bằng bước đổi khung của quy trình (analyze-reframe.sh, reframe-plan.py)
#   - thời lượng dài hay ngắn: hồ sơ tham số tự đọc từ thời lượng (progress-bar.js: SHORT, NGAN_DOC)
# Tên ngắn quyết định chỗ lưu (storage-location.sh): "highlight-<tập>-<mã>" thành clip nổi bật, "vlog-<tên>" thành vlog, tên khác thành bản dài.
# Clip nổi bật: <nguồn> là cuts/<mã>.mp4 do cut-highlights.py cắt (đã cắt cứng, rút lặng); sau đó chạy apply-highlights.py để có nhạc theo tông.
set -e
[ -d /opt/homebrew/bin ] && export PATH=/opt/homebrew/bin:$PATH
HERE=${0:A:h}
NAME=${1:?thiếu tên ngắn}; SRC=${2:?thiếu nguồn (tệp video, tệp âm thanh hoặc danh sách đoạn .tsv)}; KIND=${3:-}
SRC=${SRC:A}

if [[ ${SRC:e:l} == tsv ]]; then
  TMP=$(mktemp -d "${TMPDIR:-/tmp}/create-video.XXXXXX"); trap 'rm -rf "$TMP"' EXIT
  python3 -I - "$SRC" "$TMP" <<'PY'
import os, subprocess, sys
lst, tmp = sys.argv[1], sys.argv[2]
rows = [l.rstrip("\n").split("\t") for l in open(lst, encoding="utf-8") if l.strip() and not l.startswith("#")]
base = os.path.dirname(lst)
def probe(f):
    o = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height:stream_side_data=rotation", "-of", "default=nw=1:nk=1", f], text=True).split()
    w, h = int(o[0]), int(o[1])
    return (h, w) if len(o) > 2 and o[2].lstrip("-") in ("90", "270") else (w, h)
W, H = probe(os.path.join(base, rows[0][0]))   # khung theo đoạn đầu; đoạn khác khung thì thu vào giữa, viền đen
parts = []
for i, r in enumerate(rows):
    f = os.path.join(base, r[0]); a, b = float(r[1]), float(r[2]); opts = [x.strip() for x in r[3:]]
    mute = "mute" in opts
    sp = next((float(x[1:]) for x in opts if x.startswith("x")), 1.0)
    d = b - a; od = d / sp; out = os.path.join(tmp, f"{i:03d}.mp4")
    tempo, k = [], sp
    while k > 2.0: tempo.append("atempo=2.0"); k /= 2.0
    while k < 0.5: tempo.append("atempo=0.5"); k /= 0.5
    if abs(k - 1.0) > 1e-6: tempo.append(f"atempo={k:.4f}")
    af = ",".join(tempo + [f"afade=t=in:d=0.015,afade=t=out:st={max(0, od - 0.03):.3f}:d=0.03,aresample=48000,aformat=channel_layouts=stereo"])
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f]
    if mute: cmd += ["-f", "lavfi", "-t", f"{od:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
    cmd += ["-vf", f"setpts=PTS/{sp},scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,setsar=1",
            "-map", "0:v:0", "-map", "1:a:0" if mute else "0:a:0?"]
    if not mute: cmd += ["-af", af]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", out]
    subprocess.run(cmd, check=True); parts.append(out)
open(os.path.join(tmp, "list.txt"), "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"), "-c", "copy",
                os.path.join(tmp, "source-video.mp4")], check=True)
print(f"Đã nối {len(parts)} đoạn thành một nguồn {W}x{H}")
PY
  SRC=$TMP/source-video.mp4; export SKIP_SOURCE=1
fi

HAS_VIDEO=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_type -of csv=p=0 "$SRC" | head -1)
if [[ $KIND == audio || -z $HAS_VIDEO ]]; then
  exec zsh "$HERE/../../edit-podcast/scripts/create-podcast.sh" "$SRC" "$NAME"
fi
[[ $NAME == highlight-* ]] && export SKIP_SOURCE=1   # clip nổi bật: nguồn là đoạn đã cắt, video gốc đã nằm ở source/ của tập
zsh "$HERE/create-project.sh" "$SRC" "" "$NAME"   # không exec: còn xoá thư mục tạm của các đoạn nối
