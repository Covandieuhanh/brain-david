#!/usr/bin/env python3
"""Quản lý trang Facebook của David qua cổng lập trình chính thức của Meta (Graph API).

Luật không tự động vào mạng xã hội và quyền riêng tư của David (AGENTS.md):
- AI chỉ tự đăng bài đã có trong gói đăng David duyệt (thư mục bài có tệp approved.txt) và tự trả lời bình luận công khai.
- Không đọc, không gửi tin nhắn riêng; không đổi tên, ảnh, cài đặt trang; không chạy quảng cáo.
- Mã truy cập của trang nằm ở ~/.config/facebook-page/page-token (David tự lưu, ngoài repo). Script không bao giờ in mã.

Cách dùng:
  facebook-page.py check                                   kiểm mã: tên trang, loại mã, hạn, quyền
  facebook-page.py post <thư mục bài> [--schedule "YYYY-MM-DD HH:MM"] [--dry-run]
                                                           đăng hoặc hẹn giờ bài; thư mục có post.md (chữ đăng), có thể có image.png|jpg
                                                           hoặc video.mp4 (kèm thumbnail.jpg, title.txt nếu có), bắt buộc có approved.txt
  facebook-page.py schedule-due                            hẹn giờ các bài đã duyệt trong daily-posts khi giờ đăng ở card.json vào trong giới hạn 28 ngày của Facebook
  facebook-page.py test-post [--schedule "YYYY-MM-DD HH:MM"] tạo bài thử ẩn (không lên dòng thời gian) để kiểm quyền đăng
  facebook-page.py comments                                liệt kê bình luận mới chưa được trang trả lời (dạng JSON), ghi hàng chờ
  facebook-page.py reply <mã bình luận> "<câu trả lời>" [--dry-run]
  facebook-page.py comment <mã bài> "<nội dung>"           trang tự bình luận vào bài của chính trang (dùng cho bình luận ghim)
  facebook-page.py forward <mã bình luận> "<lý do>"         ghi bình luận đã chuyển David quyết (không trả lời)
  facebook-page.py delete <mã bài hoặc mã bình luận>        chỉ xoá được thứ chính script đã tạo (có trong nhật ký)
  facebook-page.py stats                                   số người theo dõi, số bài, bình luận 24 giờ qua
  facebook-page.py evening-report [--send]                 bản báo cuối ngày cho David (gửi qua bot Telegram khi có --send)
"""
import datetime
import json
import os
import pathlib
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

TOKEN_FILE = pathlib.Path.home() / ".config/facebook-page/page-token"
DATA_DIRECTORY = pathlib.Path.home() / "Documents/1-career/facebook-page-management/data"
ACTION_LOG = DATA_DIRECTORY / "action-log.jsonl"
STATE_FILE = DATA_DIRECTORY / "state.json"
PENDING_COMMENTS_FILE = DATA_DIRECTORY / "pending-comments.json"
REPOSITORY = pathlib.Path(__file__).resolve().parents[2]
GRAPH_ADDRESS = "https://graph.facebook.com/"
# Video tải lên qua máy chủ video riêng của Graph API (tài liệu chính thức của Meta: graph-video.facebook.com/<trang>/videos).
GRAPH_VIDEO_ADDRESS = "https://graph-video.facebook.com/"
CONTENT_TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".mp4": "video/mp4"}
SCHEDULE_LIMIT_DAYS = 28
DAILY_POSTS_DIRECTORY = pathlib.Path.home() / "Documents/1-career/facebook-page-management/daily-posts"


def read_token():
    if not TOKEN_FILE.exists():
        sys.exit(f"Chưa có tệp mã truy cập {TOKEN_FILE}. David tự lưu theo hướng dẫn lấy mã.")
    return TOKEN_FILE.read_text().strip()


def call_graph(method, resource, parameters=None, files=None, base_address=GRAPH_ADDRESS, timeout=60):
    """Gọi Graph API; mã truy cập đi trong phần đầu yêu cầu, lỗi trả về không chứa mã."""
    token = read_token()
    parameters = dict(parameters or {})
    headers = {"Authorization": "Bearer " + token}
    address = base_address + resource
    body = None
    if method == "GET" or method == "DELETE":
        if parameters:
            address += "?" + urllib.parse.urlencode(parameters)
    elif files:
        boundary = uuid.uuid4().hex
        parts = []
        for key, value in parameters.items():
            parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'.encode())
        for key, path in files.items():
            if isinstance(path, tuple):   # (tên tệp, dữ liệu) cho một phần của video khi tải từng phần
                name, data = path
            else:
                path = pathlib.Path(path); name, data = path.name, path.read_bytes()
            content_type = CONTENT_TYPES.get(pathlib.Path(name).suffix.lower(), "application/octet-stream")
            parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"; filename="{name}"\r\nContent-Type: {content_type}\r\n\r\n'.encode() + data + b"\r\n")
        parts.append(f"--{boundary}--\r\n".encode())
        body = b"".join(parts)
        headers["Content-Type"] = "multipart/form-data; boundary=" + boundary
    else:
        body = urllib.parse.urlencode(parameters).encode()
    request = urllib.request.Request(address, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        try:
            detail = json.load(error).get("error", {})
        except Exception:
            detail = {}
        message = str(detail.get("message", error.reason)).replace(token, "[mã]")
        raise SystemExit(f"Graph API báo lỗi (mã {detail.get('code')}): {message}")


def write_log(action, **details):
    DATA_DIRECTORY.mkdir(parents=True, exist_ok=True)
    record = {"time": datetime.datetime.now().replace(microsecond=0).isoformat(), "action": action, **details}
    with ACTION_LOG.open("a") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_log():
    if not ACTION_LOG.exists():
        return []
    return [json.loads(line) for line in ACTION_LOG.read_text().splitlines() if line.strip()]


def read_state():
    return json.loads(STATE_FILE.read_text()) if STATE_FILE.exists() else {}


def write_state(state):
    DATA_DIRECTORY.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2))


def page_identity():
    return call_graph("GET", "me", {"fields": "id,name"})


def schedule_timestamp(text):
    moment = datetime.datetime.strptime(text, "%Y-%m-%d %H:%M")
    seconds_ahead = (moment - datetime.datetime.now()).total_seconds()
    # Facebook nhận giờ hẹn từ 10 phút tới khoảng 29 ngày (đo 05/12/2026: 28 ngày 20 giờ được, 29 ngày 1 giờ bị từ chối); lấy 28 ngày cho chắc.
    if not 10 * 60 < seconds_ahead < SCHEDULE_LIMIT_DAYS * 24 * 3600:
        sys.exit(f"Giờ hẹn phải cách bây giờ từ 10 phút tới {SCHEDULE_LIMIT_DAYS} ngày (giới hạn của Facebook).")
    return int(moment.timestamp())


def command_schedule_due(arguments):
    """Hẹn giờ những bài đã duyệt (có approved.txt), chưa đăng (chưa có posted.json), có giờ đăng trong card.json đã vào trong giới hạn hẹn giờ của Facebook."""
    now = datetime.datetime.now()
    scheduled = 0
    for card_file in sorted(DAILY_POSTS_DIRECTORY.glob("week-*/*/card.json")):
        folder = card_file.parent
        if not (folder / "approved.txt").exists() or (folder / "posted.json").exists():
            continue
        schedule = json.loads(card_file.read_text()).get("schedule")
        if not schedule:
            continue
        seconds_ahead = (datetime.datetime.strptime(schedule, "%Y-%m-%d %H:%M") - now).total_seconds()
        if 15 * 60 < seconds_ahead < (SCHEDULE_LIMIT_DAYS * 24 - 1) * 3600:
            command_post([str(folder), "--schedule", schedule])
            scheduled += 1
    print(f"Hẹn giờ thêm {scheduled} bài đã duyệt.")
    return 0


def command_check(arguments):
    token = read_token()
    page = call_graph("GET", "me", {"fields": "id,name,category,followers_count,fan_count,link"})
    token_details = call_graph("GET", "debug_token", {"input_token": token}).get("data", {})
    required = {"pages_manage_posts", "pages_read_engagement", "pages_manage_engagement", "pages_read_user_content", "read_insights"}
    missing = sorted(required - set(token_details.get("scopes", [])))
    print(f"Trang: {page.get('name')} (mã trang {page.get('id')}) · loại mã {token_details.get('type')} · hợp lệ {token_details.get('is_valid')} · "
          f"hết hạn {'không bao giờ' if token_details.get('expires_at') == 0 else token_details.get('expires_at')}")
    print("Thiếu quyền: " + (", ".join(missing) if missing else "không"))
    return 0 if not missing and token_details.get("is_valid") else 1


def find_image(folder):
    for name in ("image.png", "image.jpg", "image.jpeg"):
        if (folder / name).exists():
            return folder / name
    return None


def upload_video(video, parameters, thumbnail):
    """Tải video từng phần (upload_phase start, transfer, finish của Graph API): tải một lần tệp lớn bị máy chủ ngắt (đo 05/12/2026, tệp 128 MB)."""
    size = video.stat().st_size
    session = call_graph("POST", "me/videos", {"upload_phase": "start", "file_size": str(size)}, base_address=GRAPH_VIDEO_ADDRESS)
    session_id, video_id = session["upload_session_id"], session["video_id"]
    start, end = int(session["start_offset"]), int(session["end_offset"])
    with video.open("rb") as file:
        while start < end:
            file.seek(start)
            chunk = file.read(end - start)
            for attempt in range(3):
                try:
                    answer = call_graph("POST", "me/videos", {"upload_phase": "transfer", "upload_session_id": session_id, "start_offset": str(start)},
                                        files={"video_file_chunk": ("chunk.mp4", chunk)}, base_address=GRAPH_VIDEO_ADDRESS, timeout=300)
                    break
                except (OSError, urllib.error.URLError):
                    if attempt == 2:
                        raise
            start, end = int(answer["start_offset"]), int(answer["end_offset"])
            print(f"  đã tải {start * 100 // size}%", flush=True)
    call_graph("POST", "me/videos", {"upload_phase": "finish", "upload_session_id": session_id, **parameters}, base_address=GRAPH_VIDEO_ADDRESS, timeout=300)
    if thumbnail:
        call_graph("POST", f"{video_id}/thumbnails", {"is_preferred": "true"}, files={"source": thumbnail})
    return video_id


def find_video(folder):
    return folder / "video.mp4" if (folder / "video.mp4").exists() else None


def command_post(arguments):
    if not arguments:
        sys.exit("Thiếu thư mục bài.")
    folder = pathlib.Path(arguments[0]).expanduser().resolve()
    dry_run = "--dry-run" in arguments
    schedule = arguments[arguments.index("--schedule") + 1] if "--schedule" in arguments else None
    text_file = folder / "post.md"
    if not text_file.exists():
        sys.exit(f"Không có {text_file}.")
    if not (folder / "approved.txt").exists():
        sys.exit("Bài chưa có approved.txt: chỉ đăng bài David đã duyệt (luật không tự động vào mạng xã hội).")
    if (folder / "posted.json").exists():
        sys.exit("Bài này đã đăng hoặc hẹn giờ rồi (có posted.json).")
    message = text_file.read_text().strip()
    video = find_video(folder)
    image = None if video else find_image(folder)
    if video:
        # bài video: chữ đăng là phần mô tả; thumbnail.jpg và title.txt có thì gửi kèm
        parameters = {"description": message}
        if (folder / "title.txt").exists():
            parameters["title"] = (folder / "title.txt").read_text().strip()
        thumbnail = folder / "thumbnail.jpg" if (folder / "thumbnail.jpg").exists() else None
    else:
        parameters = {"message": message} if not image else {"caption": message}
    if schedule:
        parameters.update(published="false", scheduled_publish_time=str(schedule_timestamp(schedule)))
    if dry_run:
        print(f"Chạy thử: sẽ {'hẹn giờ ' + schedule if schedule else 'đăng ngay'} bài {folder.name}, {len(message)} ký tự, ảnh: {image.name if image else 'không'}, video: {f"{video.name} dung lượng {video.stat().st_size // 1_000_000} triệu byte, thumbnail {'có' if thumbnail else 'không'}" if video else 'không'}.")
        return 0
    if video:
        post_id = upload_video(video, parameters, thumbnail)
    elif image:
        result = call_graph("POST", "me/photos", parameters, files={"source": image})
        post_id = result.get("post_id") or result.get("id")
    else:
        result = call_graph("POST", "me/feed", parameters)
        post_id = result.get("id")
    record = {"post_id": post_id, "folder": str(folder), "scheduled": schedule, "time": datetime.datetime.now().replace(microsecond=0).isoformat()}
    (folder / "posted.json").write_text(json.dumps(record, ensure_ascii=False, indent=2))
    write_log("post", post_id=post_id, folder=str(folder), scheduled=schedule, image=bool(image), video=bool(video))
    print(f"{'Đã hẹn giờ ' + schedule if schedule else 'Đã đăng'}: mã bài {post_id}")
    return 0


def command_test_post(arguments):
    schedule = arguments[arguments.index("--schedule") + 1] if "--schedule" in arguments else None
    parameters = {"message": "Bài thử của hệ thống AI quản lý trang (sẽ xoá ngay).", "published": "false"}
    if schedule:
        parameters["scheduled_publish_time"] = str(schedule_timestamp(schedule))
    result = call_graph("POST", "me/feed", parameters)
    write_log("test-post", post_id=result.get("id"), scheduled=schedule)
    print(f"Đã tạo bài thử ẩn{' hẹn giờ ' + schedule if schedule else ''}: mã bài {result.get('id')}")
    return 0


def fetch_new_comments():
    page = page_identity()
    state = read_state()
    since = state.get("comments_checked_until")
    if not since:
        since = int((datetime.datetime.now() - datetime.timedelta(days=7)).timestamp())
    now = int(datetime.datetime.now().timestamp())
    replied = {entry.get("comment_id") for entry in read_log() if entry.get("action") in ("reply", "forward-to-david")}
    posts = call_graph("GET", "me/posts", {"fields": "id,message,permalink_url", "limit": 25, "since": since - 30 * 24 * 3600}).get("data", [])
    pending = []
    for post in posts:
        comments = call_graph("GET", f"{post['id']}/comments", {
            "fields": "id,from,message,created_time,permalink_url,comments.limit(25){from}",
            "filter": "stream", "order": "chronological", "limit": 100}).get("data", [])
        for comment in comments:
            author = comment.get("from") or {}
            if author.get("id") == page["id"] or comment["id"] in replied:
                continue
            page_already_replied = any((child.get("from") or {}).get("id") == page["id"]
                                       for child in comment.get("comments", {}).get("data", []))
            if page_already_replied:
                continue
            pending.append({"comment_id": comment["id"], "author": author.get("name", "(ẩn danh)"),
                            "message": comment.get("message", ""), "created_time": comment.get("created_time"),
                            "post_id": post["id"], "post_excerpt": (post.get("message") or "")[:300],
                            "link": comment.get("permalink_url")})
    state["comments_checked_until"] = now
    write_state(state)
    DATA_DIRECTORY.mkdir(parents=True, exist_ok=True)
    PENDING_COMMENTS_FILE.write_text(json.dumps(pending, ensure_ascii=False, indent=2))
    return pending


def command_comments(arguments):
    pending = fetch_new_comments()
    print(json.dumps(pending, ensure_ascii=False, indent=2))
    return 0


def command_reply(arguments):
    if len(arguments) < 2:
        sys.exit("Cần mã bình luận và câu trả lời.")
    comment_id, text = arguments[0], arguments[1]
    if "--dry-run" in arguments:
        print(f"Chạy thử: sẽ trả lời bình luận {comment_id}: {text}")
        return 0
    result = call_graph("POST", f"{comment_id}/comments", {"message": text})
    write_log("reply", comment_id=comment_id, reply_id=result.get("id"), text=text)
    print(f"Đã trả lời: mã trả lời {result.get('id')}")
    return 0


def command_comment(arguments):
    if len(arguments) < 2:
        sys.exit("Cần mã bài và nội dung.")
    result = call_graph("POST", f"{arguments[0]}/comments", {"message": arguments[1]})
    write_log("page-comment", post_id=arguments[0], comment_id=result.get("id"), text=arguments[1])
    print(f"Đã bình luận: mã bình luận {result.get('id')}")
    return 0


def command_thumbnail(arguments):
    """Đặt ảnh bìa ưu tiên cho video đã đăng. Ảnh bìa video trên Facebook hiện khung dọc, nên dùng ảnh bìa dọc 1080×1920."""
    if len(arguments) < 2:
        sys.exit("Cần mã video và đường dẫn ảnh bìa.")
    video_id, image = arguments[0], pathlib.Path(arguments[1]).expanduser()
    if not image.is_file():
        sys.exit(f"Không thấy ảnh: {image}")
    result = call_graph("POST", f"{video_id}/thumbnails", {"is_preferred": "true"}, files={"source": image})
    write_log("thumbnail", video_id=video_id, image=image.name)
    print(f"Đã đặt ảnh bìa ưu tiên cho video {video_id}: {result}")
    return 0


def command_forward(arguments):
    """Đánh dấu bình luận đã chuyển David quyết, để lần quét sau không chuyển lại."""
    if not arguments:
        sys.exit("Cần mã bình luận.")
    write_log("forward-to-david", comment_id=arguments[0], reason=arguments[1] if len(arguments) > 1 else "")
    print("Đã ghi: bình luận chuyển David quyết.")
    return 0


def command_delete(arguments):
    if not arguments:
        sys.exit("Cần mã cần xoá.")
    target = arguments[0]
    created = set()
    for entry in read_log():
        for key in ("post_id", "reply_id", "comment_id"):
            if entry.get("action") in ("post", "test-post", "reply", "page-comment") and entry.get(key):
                created.add(entry[key])
    if target not in created:
        sys.exit("Chỉ xoá được bài hoặc bình luận chính script đã tạo. Xoá thứ khác thì David tự làm.")
    call_graph("DELETE", target)
    write_log("delete", target=target)
    print(f"Đã xoá {target}")
    return 0


def collect_stats():
    page = call_graph("GET", "me", {"fields": "name,followers_count,fan_count"})
    since = datetime.datetime.now() - datetime.timedelta(hours=24)
    today_log = [entry for entry in read_log() if entry.get("time", "") >= since.replace(microsecond=0).isoformat()]
    return {
        "name": page.get("name"), "followers": page.get("followers_count"), "fans": page.get("fan_count"),
        "posted": sum(1 for entry in today_log if entry["action"] == "post" and not entry.get("scheduled")),
        "scheduled": sum(1 for entry in today_log if entry["action"] == "post" and entry.get("scheduled")),
        "replied": sum(1 for entry in today_log if entry["action"] == "reply"),
        "forwarded": [entry for entry in today_log if entry["action"] == "forward-to-david"],
    }


def command_stats(arguments):
    print(json.dumps(collect_stats(), ensure_ascii=False, indent=2))
    return 0


def command_evening_report(arguments):
    stats = collect_stats()
    lines = [f"📘 Trang {stats['name']} hôm nay: {stats['followers'] or 0} người theo dõi · đăng {stats['posted']} bài · hẹn giờ {stats['scheduled']} bài · AI trả lời {stats['replied']} bình luận."]
    if stats["forwarded"]:
        lines.append(f"Chờ anh quyết {len(stats['forwarded'])} bình luận (đã báo riêng từng cái).")
    message = "\n".join(lines)
    print(message)
    if "--send" in arguments:
        # Báo cáo kết quả cuối ngày của trang (luật báo cáo kết quả hoặc vấn đề, README sổ nhớ).
        subprocess.run(["bash", str(REPOSITORY / "automation/notebook-bot/report.sh"), message], check=False)
        state = read_state()
        state["evening_report_date"] = datetime.date.today().isoformat()
        write_state(state)
    return 0


COMMANDS = {
    "check": command_check, "post": command_post, "test-post": command_test_post, "comments": command_comments,
    "reply": command_reply, "comment": command_comment, "thumbnail": command_thumbnail, "forward": command_forward, "delete": command_delete,
    "stats": command_stats, "evening-report": command_evening_report, "schedule-due": command_schedule_due,
}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        print(__doc__)
        sys.exit(1)
    sys.exit(COMMANDS[sys.argv[1]](sys.argv[2:]))
