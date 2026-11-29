#!/usr/bin/env python3
"""Bộ nhận tin bot Sổ nhớ (Telegram), chạy bằng script, không cần Claude để NHẬN tin (David duyệt 28/11/2026).

Vì sao: trước đây tin đi thẳng vào một phiên Claude chạy ngầm; phiên hết hạn mức / treo / đang mở lại thì tin mất
(25–27/11 mất 6 tin). Nay:
1. Nhận tin (getUpdates), thả 👀, GHI NGUYÊN VĂN vào inbox/<YYYY-MM>.md ngay (tin thoại nghe bằng voice-messages.sh, ảnh / tệp
   tải về ~/.claude/channels/so-tay/inbox/), xếp vào hàng chờ .status/notebook-queue/, rồi mới lưu offset.
2. Luồng xử lý: hàng chờ có tin thì gọi Claude không giao diện (claude -p, Sonnet, dontAsk) trong thư mục sổ, một đợt
   gom mọi tin đang chờ; trong 10 phút thì nối tiếp phiên trước (--resume) để David nói tiếp được. Claude trả lời David bằng
   reply.py. Xong đợt mới xoá tin khỏi hàng chờ.
3. Hết hạn mức: giữ hàng chờ, báo David một lần "⏳ … đã ghi nguyên văn", chờ tới giờ mở lại rồi tự xử lý tiếp.
Thẻ máy ([TOM-TAT-SANG], [HOI-THOI-QUEN], [NHIN-LAI-TUAN]…) vào cùng hàng chờ: bot-watchdog.sh gọi `receive-messages.py --machine "<chữ>"`.

Chạy: launchd com.david.notebook-receiver (bộ cài install-receiver.sh chưa viết). Token: ~/.claude/channels/so-tay/.env. Chỉ nhận tin của David (allowFrom).
Nhật ký: .status/notebook-received.log; số đo: .status/notebook-message.log (measure-bot.py đọc).
"""
import glob, hashlib, json, os, re, subprocess, sys, threading, time, urllib.parse, urllib.request
from datetime import datetime, timedelta

SO_TAY = os.path.dirname(os.path.abspath(__file__))
NAO = os.path.dirname(os.path.dirname(SO_TAY))
DATA = os.path.expanduser("~/Documents/2-personal/notebook-bot")
TT = os.path.join(DATA, ".status")
KENH = os.path.expanduser("~/.claude/channels/so-tay")
HANG = os.path.join(TT, "notebook-queue")
LOG = os.path.join(TT, "notebook-received.log")
SO_DO = os.path.join(TT, "notebook-message.log")
OFFSET = os.path.join(TT, "notebook-offset")
NHIP = os.path.join(TT, "notebook-heartbeat")
PHIEN = os.path.join(TT, "notebook-session.json")
HAN = os.path.join(TT, "notebook-usage-limit")
DA_TRA = os.path.join(TT, "notebook-replied")
PATH = ":".join([os.path.expanduser("~/.bun/bin"), os.path.expanduser("~/.local/bin"), "/opt/homebrew/bin",
                 "/usr/local/bin", "/usr/bin", "/bin", "/usr/sbin", "/sbin"])
NOI_TIEP = 600          # giây: đợt mới trong 10 phút thì nối tiếp phiên Claude trước
GIOI_HAN_DOT = 900      # giây: một đợt Claude chạy tối đa


def ghi(s):
    os.makedirs(TT, exist_ok=True)
    with open(LOG, "a") as f:
        f.write(time.strftime("%F %T ") + s.replace("\n", " ")[:300] + "\n")


def so_do(s):
    with open(SO_DO, "a") as f:
        f.write(f"{int(time.time())} {s}\n")


def doc_env(p, k):
    try:
        for l in open(p):
            if l.startswith(k + "="):
                return l.split("=", 1)[1].strip().strip("'\"")
    except OSError:
        pass
    return ""


TOKEN = doc_env(os.path.join(KENH, ".env"), "TELEGRAM_BOT_TOKEN")
try:
    CHAT = str(json.load(open(os.path.join(KENH, "access.json")))["allowFrom"][0])
except Exception:
    CHAT = ""


def api(lenh, **ts):
    for k, v in list(ts.items()):
        if isinstance(v, (dict, list)):
            ts[k] = json.dumps(v, ensure_ascii=False)
    du_lieu = urllib.parse.urlencode(ts).encode()
    with urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/{lenh}", data=du_lieu,
                                timeout=int(ts.get("timeout", 0)) + 20) as r:
        return json.load(r)


def gui(chu):
    for i in range(0, len(chu), 3800):
        try:
            api("sendMessage", chat_id=CHAT, text=chu[i:i + 3800])
        except Exception as e:
            ghi(f"gửi lỗi {e}")


def hop_thu(gio, chu):
    p = os.path.join(DATA, "inbox", gio[:7] + ".md")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p) and os.path.getsize(p):
        with open(p, "rb") as f:
            f.seek(-1, 2)
            dau = f.read(1) != b"\n"
    else:
        dau = False
    with open(p, "a", encoding="utf-8") as f:
        f.write(("\n" if dau else "") + f"- {gio} · {chu}\n")


def vao_hang(ten, du_lieu):
    os.makedirs(HANG, exist_ok=True)
    tam = os.path.join(HANG, "." + ten + ".tam")
    json.dump(du_lieu, open(tam, "w"), ensure_ascii=False)
    os.replace(tam, os.path.join(HANG, ten + ".json"))


def tai(file_id, ten_goc=""):
    f = api("getFile", file_id=file_id)["result"]["file_path"]
    noi = os.path.join(KENH, "inbox", f"{int(time.time() * 1000)}-{ten_goc or os.path.basename(f)}")
    os.makedirs(os.path.dirname(noi), exist_ok=True)
    urllib.request.urlretrieve(f"https://api.telegram.org/file/bot{TOKEN}/{f}", noi)
    return noi


def chay(lenh, gioi_han=300):
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE") and k != "TELEGRAM_STATE_DIR"}
    env["PATH"] = PATH
    try:
        r = subprocess.run(lenh, capture_output=True, text=True, timeout=gioi_han, env=env)
        return r.stdout.strip()
    except Exception as e:
        return f"LOI: {e}"


def nhan(u):
    m = u.get("message") or u.get("edited_message") or {}
    if not m:
        return
    if str(m.get("from", {}).get("id")) != CHAT:
        ghi(f"bỏ qua tin từ người lạ {m.get('from', {}).get('id')}")
        return
    try:
        api("setMessageReaction", chat_id=CHAT, message_id=m["message_id"], reaction=[{"type": "emoji", "emoji": "👀"}])
    except Exception as e:
        ghi(f"thả cảm xúc lỗi {e}")
    gio = datetime.fromtimestamp(m.get("date", time.time())).strftime("%Y-%m-%d %H:%M")
    chu = (m.get("text") or m.get("caption") or "").strip()
    try:
        am = m.get("voice") or m.get("audio")
        if am:
            noi = tai(am["file_id"])
            loi = chay(["bash", os.path.join(SO_TAY, "voice-messages.sh"), noi])
            chu = (f"🎤 {loi}" if loi and not loi.startswith("LOI") else f"[tin thoại chưa nghe được: {noi}]") + (f" · {chu}" if chu else "")
        elif m.get("photo"):
            chu = f"[ảnh {tai(m['photo'][-1]['file_id'], 'image.jpg')}]" + (f" {chu}" if chu else "")
        elif m.get("document"):
            d = m["document"]
            chu = f"[tệp {tai(d['file_id'], d.get('file_name', ''))}]" + (f" {chu}" if chu else "")
        elif m.get("video") or m.get("video_note"):
            v = m.get("video") or m.get("video_note")
            chu = f"[video {tai(v['file_id'], 'video.mp4')}]" + (f" {chu}" if chu else "")
    except Exception as e:
        ghi(f"tải tệp lỗi {e}")
        chu = chu or "[tệp đính kèm chưa tải được]"
    if not chu:
        chu = "[sticker hoặc tin không có chữ]"
    mot_dong = " / ".join(x.strip() for x in chu.splitlines() if x.strip())
    if "edited_message" in u:
        mot_dong = f"(sửa tin lúc {datetime.now().strftime('%H:%M')}) {mot_dong}"
    hop_thu(gio, mot_dong)
    tra = ((m.get("reply_to_message") or {}).get("text") or "")[:200].replace("\n", " / ")
    vao_hang(f"{u['update_id']:012d}", {"loai": "david", "id": m["message_id"], "gio": gio, "luc": m.get("date", time.time()),
                                         "chu": mot_dong, "tra_loi_tin": tra})
    so_do(f"nhan {m['message_id']}")
    ghi(f"nhận tin {m['message_id']}: {mot_dong[:100]}")


# ---------------- Luồng xử lý bằng Claude ----------------

def doc_han():
    try:
        return float(open(HAN).read().strip())
    except (OSError, ValueError):
        return 0


def gio_mo_lai(chu):
    """Đoán giờ hạn mức mở lại từ câu "resets 5:30pm" / "resets Nov 27 at 1pm"; không đoán được thì 30 phút."""
    bay = datetime.now()
    m = re.search(r"resets\s+(?:([A-Z][a-z]{2})\s+(\d{1,2})\s+at\s+)?(\d{1,2})(?::(\d{2}))?\s*(am|pm)", chu or "", re.I)
    if not m:
        return time.time() + 1800
    thang, ngay, h, ph, ap = m.groups()
    h = int(h) % 12 + (12 if ap.lower() == "pm" else 0)
    dich = bay.replace(hour=h, minute=int(ph or 0), second=0, microsecond=0)
    if thang:
        try:
            dich = dich.replace(month=datetime.strptime(thang, "%b").month, day=int(ngay))
        except ValueError:
            pass
    if dich <= bay:
        dich += timedelta(days=1)
    return dich.timestamp() + 60


def mot_dot():
    tep = sorted(glob.glob(os.path.join(HANG, "*.json")))
    if not tep:
        return
    tin = []
    for t in tep:
        try:
            tin.append((t, json.load(open(t))))
        except (OSError, ValueError):
            os.remove(t)
    if not tin:
        return
    dong = []
    for _, d in tin:
        if d.get("loai") == "may":
            dong.append(d["chu"])
        else:
            dong.append(f"- #{d['id']} · {d['gio']} · {d['chu']}" + (f" · (trả lời tin: {d['tra_loi_tin']})" if d.get("tra_loi_tin") else ""))
    co_david = any(d.get("loai") != "may" for _, d in tin)
    loi_giao = ("Tin mới cho thư ký. Tin của David (dòng bắt đầu bằng #) máy đã ghi nguyên văn vào hộp thư, không ghi lại hộp thư.\n"
                + "\n".join(dong) +
                "\n\nXử lý theo CLAUDE.md. Trả lời David bằng reply.py (một tin gộp cho các tin trên; thẻ máy làm theo bảng \"Tin máy gửi\").")
    lenh = ["claude", "-p", loi_giao, "--output-format", "json", "--model", "sonnet", "--permission-mode", "dontAsk",
            "--tools", "Read,Edit,Write,Grep,Glob,Bash", "--settings", os.path.join(SO_TAY, "settings-processing.json")]
    try:
        p = json.load(open(PHIEN))
        if time.time() - p.get("luc", 0) < NOI_TIEP and p.get("sid"):
            lenh += ["--resume", p["sid"]]
    except (OSError, ValueError):
        pass
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE") and k != "TELEGRAM_STATE_DIR"}
    env.update(PATH=PATH, SO_NHO_BOT="1", ENABLE_CLAUDEAI_MCP_SERVERS="false", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1",
               ENABLE_TOOL_SEARCH="false", LANG="en_US.UTF-8")
    ma = os.path.join(KENH, "claude-token")
    if os.path.exists(ma) and os.path.getsize(ma):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(ma).read().strip()
    if os.path.exists(DA_TRA):
        os.remove(DA_TRA)
    bat_dau = time.time()
    try:
        r = subprocess.run(lenh, capture_output=True, text=True, timeout=GIOI_HAN_DOT, cwd=DATA, env=env)
        ra, loi_ra, ma_thoat = r.stdout, r.stderr, r.returncode
    except subprocess.TimeoutExpired:
        ra, loi_ra, ma_thoat = "", "quá thời gian", -1
    kq = {}
    try:
        kq = json.loads(ra.strip().splitlines()[-1]) if ra.strip() else {}
    except ValueError:
        pass
    chu_kq = str(kq.get("result", "")) + " " + loi_ra
    if "--resume" in lenh and (ma_thoat != 0 or kq.get("is_error")) and re.search(r"No conversation|not found|resume", chu_kq, re.I):
        os.remove(PHIEN)  # phiên cũ không mở lại được: lần sau mở phiên mới
        return
    het_han = re.search(r"hit your .{0,20}limit|usage limit|limit reached|out of (extra )?usage|rate.?limit", chu_kq, re.I)
    if het_han:
        mo = gio_mo_lai(chu_kq)
        open(HAN, "w").write(str(mo))
        so_do("usage-limit-reached " + " ".join(str(d.get("id", "may")) for _, d in tin))
        ghi(f"hết hạn mức, chờ tới {datetime.fromtimestamp(mo):%H:%M %d/%m}")
        bao = os.path.join(TT, "notebook-limit-alert")
        if co_david and (not os.path.exists(bao) or open(bao).read().strip() != str(int(mo))):
            gui(f"⏳ Claude đang hết hạn mức, khoảng {datetime.fromtimestamp(mo):%H:%M} ngày {datetime.fromtimestamp(mo):%d/%m} mới có lại. "
                "Tin của anh đã ghi nguyên văn vào hộp thư; có hạn mức lại em phân loại và trả lời ngay, anh cứ nhắn bình thường.")
            open(bao, "w").write(str(int(mo)))
        return
    if ma_thoat != 0 or kq.get("is_error"):
        lan = int(open(os.path.join(TT, "notebook-consecutive-errors")).read() or 0) + 1 if os.path.exists(os.path.join(TT, "notebook-consecutive-errors")) else 1
        open(os.path.join(TT, "notebook-consecutive-errors"), "w").write(str(lan))
        so_do("error " + " ".join(str(d.get("id", "may")) for _, d in tin))
        ghi(f"đợt lỗi lần {lan}: thoát {ma_thoat} {chu_kq[:200]}")
        if lan == 3 and co_david:
            gui("⚠ Thư ký đang gặp lỗi khi xử lý tin (đã thử 3 lần). Tin của anh vẫn được giữ trong hộp thư và hàng chờ; máy tự thử lại.")
        open(HAN, "w").write(str(time.time() + min(120 * lan, 1800)))
        return
    for t, _ in tin:
        try:
            os.remove(t)
        except OSError:
            pass
    if os.path.exists(os.path.join(TT, "notebook-consecutive-errors")):
        os.remove(os.path.join(TT, "notebook-consecutive-errors"))
    if kq.get("session_id"):
        json.dump({"sid": kq["session_id"], "luc": time.time()}, open(PHIEN, "w"))
    tre = int(time.time() - min(d.get("luc", bat_dau) for _, d in tin))
    so_do(f"done {tre} " + " ".join(str(d.get("id", "may")) for _, d in tin))
    ghi(f"xong đợt {len(tin)} tin, {int(time.time() - bat_dau)}s")
    if co_david and not os.path.exists(DA_TRA):
        gui("Đã ghi vào hộp thư.")
        ghi("Claude không trả lời, gửi câu mặc định")


def luong_xu_ly():
    while True:
        try:
            if time.time() >= doc_han():
                mot_dot()
        except Exception as e:
            ghi(f"luồng xử lý lỗi {e}")
            time.sleep(30)
        time.sleep(2)


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--machine":
        chu = " ".join(sys.argv[2:]).strip()
        ten = "machine-" + hashlib.md5(chu.encode()).hexdigest()[:16]   # cùng một chữ thì cùng tên: bot-watchdog gọi lại không bị trùng
        vao_hang(ten, {"loai": "may", "chu": chu, "luc": time.time()})
        print(f"Đã xếp vào hàng chờ: {chu[:60]}")
        return
    if len(sys.argv) >= 3 and sys.argv[1] == "--is-queued":
        chu = " ".join(sys.argv[2:]).strip()
        sys.exit(0 if os.path.exists(os.path.join(HANG, "machine-" + hashlib.md5(chu.encode()).hexdigest()[:16] + ".json")) else 1)
    if not TOKEN or not CHAT:
        ghi("chưa có token hoặc chat David"); time.sleep(300); return
    ghi("bộ nhận tin Sổ nhớ bắt đầu")
    threading.Thread(target=luong_xu_ly, daemon=True).start()
    off = int(open(OFFSET).read().strip() or 0) if os.path.exists(OFFSET) else 0
    while True:
        open(NHIP, "w").write(str(int(time.time())))
        try:
            kq = api("getUpdates", offset=off, timeout=50, allowed_updates=["message", "edited_message"])
        except Exception as e:
            ghi(f"getUpdates lỗi {e}"); time.sleep(10); continue
        for u in kq.get("result", []):
            try:
                nhan(u)
            except Exception as e:
                ghi(f"nhận lỗi {e}")
            off = u["update_id"] + 1
            open(OFFSET, "w").write(str(off))   # lưu sau khi đã ghi hộp thư và hàng chờ: tắt giữa chừng thì nhận lại, không mất


if __name__ == "__main__":
    main()
