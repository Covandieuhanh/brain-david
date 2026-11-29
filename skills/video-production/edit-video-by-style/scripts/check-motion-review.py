#!/usr/bin/env python3
"""Kiểm cấu trúc bằng chứng duyệt chuyển động của phiếu quy trình dựng video tự quay (mã B6)."""
import hashlib
import json
from pathlib import Path
import re
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def meaningful(value):
    return isinstance(value, str) and bool(value.strip())


def main(project, stage):
    checks = project / "checks"
    plan = json.loads((checks / "motion-plan.json").read_text())
    require(isinstance(plan, list) and bool(plan), "Bản đồ ý phải có ít nhất một đoạn.")
    previous = 0
    names = set()
    for segment in plan:
        name = segment["id"]
        require(meaningful(name) and name not in names, "Mỗi đoạn cần một mã riêng.")
        names.add(name)
        start, end = segment["start"], segment["end"]
        require(abs(start - previous) <= 0.1 and end > start,
                f"{name}: các đoạn phải nối tiếp từ giây 0.")
        previous = end
        fields = ("idea", "viewer_need", "treatment", "reason")
        require(all(meaningful(segment.get(field)) for field in fields),
                f"{name}: thiếu ý, nhu cầu người xem, cách thể hiện hoặc lý do.")
    project_config = (project / "motion/src/projects.js").read_text()
    duration = re.search(r"\bduration:\s*(\d+(?:\.\d+)?)", project_config)
    require(duration is not None, "Không đọc được thời lượng bản dựng trong projects.js.")
    require(abs(previous - float(duration[1])) <= 0.1,
            "Bản đồ ý phải kết thúc ở mốc hết nội dung bản dựng.")
    if stage == "final":
        review = json.loads((checks / "final/motion-review.json").read_text())
        require(review.get("playback") == "continuous",
                "Cần phát chính bản xuất liền mạch để duyệt.")
        with (project / "final-video.mp4").open("rb") as video:
            checksum = hashlib.sha256()
            for chunk in iter(lambda: video.read(1024 * 1024), b""):
                checksum.update(chunk)
            digest = checksum.hexdigest()
        require(review.get("sha256") == digest, "Biên bản phải khớp bản xuất hiện tại.")
        plan_text = (project / "scene-plan.md").read_text()
        references = re.search(r"^Nguồn kho:[ \t]*(.*)$", plan_text, re.MULTILINE)
        model_ids = {
            entry.split("←", 1)[0].strip()
            for entry in (references[1].split(";") if references else [])
            if "←" in entry
        }
        model_checks = review.get("model_checks", {})
        require(set(model_checks) == model_ids,
                "Biên bản cần đối chiếu đủ các cảnh có dẫn mẫu trong Nguồn kho.")
        for name, result in model_checks.items():
            require(result.get("status") == "pass" and meaningful(result.get("observation")),
                    f"{name}: thiếu nhận xét đối chiếu giao diện mẫu hoặc vẫn còn lệch.")
        results = review["segments"]
        require(set(results) == names, "Biên bản phải đối chiếu mọi đoạn ý trong kế hoạch.")
        for name, result in results.items():
            require(result.get("status") == "pass" and meaningful(result.get("observation")),
                    f"{name}: cần nhận xét theo mốc và kết luận đạt sau khi xem.")
    print("Đủ hồ sơ kiểm chuyển động.")


if __name__ == "__main__":
    try:
        require(len(sys.argv) == 3 and sys.argv[2] in {"plan", "final"},
                "Dùng: check-motion-review.py <dự án> plan|final")
        main(Path(sys.argv[1]), sys.argv[2])
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        sys.exit(f"Kiểm chuyển động chưa đạt: {error}")
