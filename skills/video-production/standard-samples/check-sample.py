#!/usr/bin/env python3
"""BỘ MẪU CHUẨN — chạy sau MỖI lần sửa khối / thư viện hình / hồ sơ (đợt 4, 2026-11-04).
  python3 -I check-sample.py [tên mẫu …] [--approve]
Với mỗi mẫu trong samples.json: dựng lại dự án mẫu bằng KHUNG DỰNG + THƯ VIỆN + HỒ SƠ hiện tại (chép template mới, giữ dữ liệu cũ của dự
án: lời, kịch bản, mốc), chụp các khung cố định, ghép tờ `<tên>/new.jpg`, so với `<tên>/standard.jpg` (SSIM dưới 0,97 = có thay đổi hình
→ mở 2 tờ xem có đúng ý không). `--approve` = nhận bản mới làm chuẩn. Không can thiệp vào dự án gốc (làm trong thư mục tạm)."""
import json, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.realpath(__file__)); VIDEO_PRODUCTION_DIR = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(VIDEO_PRODUCTION_DIR, "modules")); import brand_profile
NODE_ENVIRONMENT = dict(os.environ, PATH="/opt/homebrew/bin:" + os.environ.get("PATH", ""))
TEMPLATES = {"remotion": os.path.join(VIDEO_PRODUCTION_DIR, "edit-video-by-style/assets/remotion-template"), "montage": os.path.join(VIDEO_PRODUCTION_DIR, "edit-video-by-style/archive/montage-template")}
DATA_FILES = {"remotion": ["captions.js", "scenes.js", "projects.js", "position.js", "speakers.js", "audio-envelope.js", "highlights.js", "output.js"],
              "montage": ["cut-list.js", "layer-lift.js"]}
# samples.json mỗi mẫu: {"name", "profile_type", "template": "remotion" | "montage", "project", "shots": [[mã cảnh, giây]], "still_seconds"?, "extra_scenes"?}
# Mã cảnh "background" không có trong dự án nên ảnh chụp chỉ còn nền (dùng làm nền cho podcast).
selected_names = [argument for argument in sys.argv[1:] if not argument.startswith("--")]; APPROVE = "--approve" in sys.argv
run = lambda *command, **options: subprocess.run(list(command), check=True, env=NODE_ENVIRONMENT, **options)
def link_tree(source_dir, destination_dir):
    for root, _, files in os.walk(source_dir):
        relative_dir = os.path.join(destination_dir, os.path.relpath(root, source_dir)); os.makedirs(relative_dir, exist_ok=True)
        for file_name in files:
            source_path, target_path = os.path.join(root, file_name), os.path.join(relative_dir, file_name)
            try: os.link(os.path.realpath(source_path), target_path)
            except OSError: shutil.copy2(source_path, target_path)
def contact_sheet(images, output_path, width=360):
    inputs = sum((["-i", image] for image in images), [])
    filter_graph = ";".join(f"[{index}]scale={width}:-2,pad={width}:ih:0:0[s{index}]" for index in range(len(images))) + ";" + "".join(f"[s{index}]" for index in range(len(images))) + f"hstack=inputs={len(images)}"
    run("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", filter_graph, "-frames:v", "1", output_path)
results = []
for sample in json.load(open(os.path.join(HERE, "samples.json"), encoding="utf-8")):
    if selected_names and sample["name"] not in selected_names: continue
    project_dir = os.path.expanduser(sample["project"]); work_dir = tempfile.mkdtemp(prefix=f"sample-{sample['name']}-"); motion_dir = os.path.join(work_dir, "motion")
    shutil.copytree(TEMPLATES[sample["template"]], motion_dir, symlinks=False)   # bản thật thư viện hình (src/lib)
    for file_name in DATA_FILES[sample["template"]]:
        source_path = os.path.join(project_dir, "motion/src", file_name)
        if os.path.exists(source_path): shutil.copy2(source_path, os.path.join(motion_dir, "src", file_name))
    brand_profile.dump(sample["profile_type"], os.path.join(motion_dir, "src/profile.json"))
    os.symlink(os.path.join(project_dir, "motion/node_modules"), os.path.join(motion_dir, "node_modules"))
    if os.path.isdir(os.path.join(project_dir, "motion/public")): link_tree(os.path.join(project_dir, "motion/public"), os.path.join(motion_dir, "public"))
    for extra_scene in sample.get("extra_scenes", []):
        scenes_path = os.path.join(motion_dir, "src/scenes.js"); scenes_source = open(scenes_path, encoding="utf-8").read()
        scenes_source = scenes_source.replace("export const SCENES = [\n", "export const SCENES = [\n  " + extra_scene + ",\n", 1); open(scenes_path, "w", encoding="utf-8").write(scenes_source)
    images = []
    if sample["template"] == "remotion":
        os.symlink(os.path.join(project_dir, "media"), os.path.join(work_dir, "media"))   # preview-stills.mjs đọc ../media/<source>
        shots = [f"{scene_id}@{seconds}" for scene_id, seconds in sample["shots"]] + [f"captions@{seconds}" for _, seconds in sample["shots"]]
        run("node", "preview-stills.mjs", *shots, cwd=motion_dir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        is_podcast = "podcast: true" in open(os.path.join(motion_dir, "src/projects.js")).read()
        base_video = os.path.join(project_dir, "media/source-video.mp4")
        for scene_id, seconds in sample["shots"]:
            output_image = os.path.join(work_dir, f"{scene_id}@{seconds}.jpg"); overlay_image = os.path.join(work_dir, "checks/motion", f"{scene_id}@{seconds}.png"); captions_image = os.path.join(work_dir, "checks/motion", f"captions@{seconds}.png")
            if is_podcast or not os.path.exists(base_video):
                background_image = os.path.join(work_dir, "checks/motion", f"background@{seconds}.png")
                if not os.path.exists(background_image): run("node", "preview-stills.mjs", f"background@{seconds}", cwd=motion_dir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                run("ffmpeg", "-v", "error", "-y", "-i", background_image, "-i", overlay_image, "-i", captions_image, "-filter_complex", "[0][1]overlay[combined];[combined][2]overlay", "-frames:v", "1", output_image)
            else:
                run("ffmpeg", "-v", "error", "-y", "-ss", str(seconds), "-i", base_video, "-i", overlay_image, "-i", captions_image, "-filter_complex",
                    "[1]scale=iw:ih[overlay_scaled];[0][overlay_scaled]scale2ref[base_scaled][overlay_matched];[base_scaled][overlay_matched]overlay[combined];[combined][2]overlay", "-frames:v", "1", output_image)
            images.append(output_image)
    else:
        run("node", "stills.mjs", *map(str, sample["still_seconds"]), cwd=motion_dir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        images = [os.path.join(work_dir, "checks/stills", f"{seconds}.jpg") for seconds in sample["still_seconds"]]
    sample_dir = os.path.join(HERE, sample["name"]); os.makedirs(sample_dir, exist_ok=True)
    new_sheet, standard_sheet = os.path.join(sample_dir, "new.jpg"), os.path.join(sample_dir, "standard.jpg"); contact_sheet(images, new_sheet)
    if APPROVE or not os.path.exists(standard_sheet):
        shutil.copy2(new_sheet, standard_sheet); results.append(f"{sample['name']}: CHỐT làm chuẩn"); continue
    ssim_log = subprocess.run(["ffmpeg", "-v", "info", "-i", new_sheet, "-i", standard_sheet, "-lavfi", "[0][1]scale2ref[new_scaled][standard_matched];[new_scaled][standard_matched]ssim", "-f", "null", "-"],
                              capture_output=True, text=True, env=NODE_ENVIRONMENT).stderr
    ssim_match = re.search(r"All:([\d.]+)", ssim_log)
    ssim = float(ssim_match.group(1)) if ssim_match else 0
    results.append(f"{sample['name']}: SSIM {ssim:.3f}" + ("  ⚠ hình đổi — mở new.jpg / standard.jpg xem có đúng ý" if ssim < 0.97 else "  ✓ giữ nguyên"))
    shutil.rmtree(work_dir, ignore_errors=True)
print("\n".join(results))
