# Hàm dùng chung cho các script Python của quy trình
import json, os, subprocess, urllib.parse

USER_AGENT = "video-edit-local/1.0"   # không đưa thông tin cá nhân vào User-Agent

def node_env():
    env = dict(os.environ)
    nvm_directory = os.path.expanduser("~/.nvm/versions/node")
    if os.path.isdir(nvm_directory):
        versions = sorted(os.listdir(nvm_directory))
        if versions: env["PATH"] = os.path.join(nvm_directory, versions[-1], "bin") + ":" + env.get("PATH", "")
    env["PATH"] = "/opt/homebrew/bin:" + env["PATH"]
    return env

_H264_ENCODER = None

def h264_encoder_arguments(bitrate="20M"):
    """Tham số ffmpeg mã hoá H.264 hợp với MÁY ĐANG CHẠY — để máy nào kéo GitHub về cũng chạy được, không ghi cứng bộ mã hoá của một máy:
    Mac → h264_videotoolbox · máy có card NVIDIA (Windows WSL, Linux) → h264_nvenc · còn lại → libx264 (chậm hơn nhưng máy nào cũng có).
    Thử mã hoá 1 khung để chắc bộ đó chạy thật (ffmpeg có thể liệt kê nvenc mà máy không có card)."""
    global _H264_ENCODER
    if _H264_ENCODER is None:
        _H264_ENCODER = "libx264"
        for encoder in ("h264_videotoolbox", "h264_nvenc"):
            result = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=black:s=256x144:d=0.1", "-frames:v", "1",
                                "-c:v", encoder, "-f", "null", "-"], capture_output=True, env=node_env())
            if result.returncode == 0:
                _H264_ENCODER = encoder
                break
    if _H264_ENCODER == "libx264":
        return ["-c:v", "libx264", "-preset", "fast", "-crf", "17"]
    return ["-c:v", _H264_ENCODER, "-b:v", bitrate]

def node_eval(project, expression):
    """Đọc dữ liệu JS của dự án (projects.js / scenes.js) qua node."""
    code = (f"Promise.all([import('./src/projects.js'), import('./src/scenes.js'), import('./src/output.js').catch(() => ({{}}))])"
            f".then(([projectsModule, scenesModule, outputModule]) => console.log(JSON.stringify({expression})))")
    output = subprocess.check_output(["node", "-e", code], cwd=os.path.join(project, "motion"), env=node_env(), stderr=subprocess.DEVNULL)
    return json.loads(output)

def load(project):
    """project = khung video gốc (khung thiết kế); output_frame = khung xuất {width, height, base, layout} (= video gốc nếu không đổi khung)."""
    data = node_eval(project, "{project: projectsModule.default, scenes: scenesModule.SCENES, output: outputModule.default || null}")
    output_module, project = data["output"], data["project"]
    data["output_frame"] = dict(width=output_module["width"], height=output_module["height"], base=output_module["base"], layout=output_module["layout"], column=output_module.get("column") or "center") if output_module else \
        dict(width=project["width"], height=project["height"], base=project["source"], layout=None, column="center")
    return data

def count_frames(path):
    output = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
                                   "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", path], env=node_env()).decode()
    return int(output.strip().split(",")[0])

def wikimedia_thumbnail(url, width):
    """Wikimedia chỉ cho phép một số độ rộng ảnh thu nhỏ chuẩn (500, 960, 1280...)."""
    if "upload.wikimedia.org" not in url or url.lower().endswith((".svg", ".tif", ".tiff")) or "/thumbnail/" in url:
        return url
    parts = urllib.parse.urlparse(url).path.split("/")
    return "https://upload.wikimedia.org" + "/".join(parts[:3]) + "/thumbnail/" + "/".join(parts[3:]) + f"/{width}px-{parts[-1]}"

def curl(url, destination, timeout=90):
    """Tải bằng curl (Wikimedia chặn urllib của Python với lỗi 429)."""
    result = subprocess.run(["curl", "-s", "-f", "-L", "-m", str(timeout), "-A", USER_AGENT, "-o", destination, url])
    if result.returncode != 0 and os.path.exists(destination):
        os.remove(destination)
    return result.returncode == 0

def safe_zone(width, height):
    if height > width:
        return dict(left=70, right=width - 180, top=210, bottom=height - 500)
    return dict(left=round(width * .05), right=round(width * .95), top=round(height * .05), bottom=round(height * .85))

def system_font_path(bold=True, unicode=False):
    """Font Arial của máy (Pillow): Mac → Windows (WSL2 đọc C:\\Windows\\Fonts) → Linux (ttf-mscorefonts) → DejaVu (báo lệch)."""
    mac_font = "/System/Library/Fonts/Supplemental/" + ("Arial Unicode.ttf" if unicode else "Arial Bold.ttf" if bold else "Arial.ttf")
    candidates = [mac_font, "/mnt/c/Windows/Fonts/" + ("arialbd.ttf" if bold and not unicode else "arial.ttf"),
          "/usr/share/fonts/truetype/msttcorefonts/" + ("Arial_Bold.ttf" if bold and not unicode else "Arial.ttf"),
          "/usr/share/fonts/truetype/dejavu/" + ("DejaVuSans-Bold.ttf" if bold and not unicode else "DejaVuSans.ttf")]
    for candidate_path in candidates:
        if os.path.exists(candidate_path):
            if "dejavu" in candidate_path: print("⚠ Máy này không có Arial → dùng DejaVu, chữ sẽ khác bản Mac (cài: sudo apt install ttf-mscorefonts-installer)")
            return candidate_path
    raise FileNotFoundError("không tìm thấy font Arial / DejaVu")
