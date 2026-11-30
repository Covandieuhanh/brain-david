---
description: "Bot Sổ nhớ trên Telegram: David nhắn điều cần nhớ, phiên Claude trên Mac ghi vào sổ tay; cài đặt, cách chạy."
---

# Bot Sổ nhớ (Telegram)

Từ 20/11/2026 Sổ nhớ chỉ lo **đời sống**; từ 22/11 là **thư ký tổng hợp** (ghi sổ, lịch, nhắc, theo dõi lời hứa, chuẩn bị trước buổi gặp, tài chính, thói quen, tin nhắn tổng hợp, soạn nháp để David tự gửi), không còn giao việc hay đụng phiên Claude. Điều khiển phiên Claude, duyệt 🔐 ❓, báo cáo phiên, cảnh báo máy: bot **Điều hành** ([../operations-bot/](../archive/operations-bot/README.md)).

David nhắn Telegram những gì nhớ, biết, cần làm. Phiên Claude Code trên Mac (gói của tài khoản đang đăng nhập) phân loại và ghi vào file mãi mãi, trả lời một dòng, 7h sáng gửi tóm tắt. Không dùng API key, không chạy trên cloud.

| Thứ | Ở đâu |
|---|---|
| Luật bot lõi (chép thành `CLAUDE.md` của thư mục dữ liệu) | [bot-rules.md](bot-rules.md) |
| Hướng dẫn chi tiết, bot chỉ đọc khi gặp việc (nhắc, thói quen ăn uống, tin nhắn tổng hợp) | [bot-rules/](bot-rules/) |
| Nối dòng vào sổ không cần đọc file | [add-row.sh](add-row.sh) |
| Dò tin David nhắn lúc Claude hết hạn mức / lỗi mà bot chưa xử lý, để bot-watchdog gõ lại khối `[TIN-SOT]` | [missed-messages.py](missed-messages.py) (`liet-ke`, `khoi`) |
| Đóng phiên tự động đã xong (phiên lịch, phiên việc Telegram) để danh sách app Claude không dày lên | [close-session.py](close-session.py) (`--dry-run` chỉ in) |
| Cộng tiền sổ Tài chính bằng máy (tồn theo sổ, tổng một khoảng ngày) | [expense-calculator.py](expense-calculator.py) |
| Đo chất lượng bot 7 ngày (số tin, tin lỗi / sót, ghi bị từ chối, độ trễ, việc quá hạn) | [measure-bot.py](measure-bot.py) |
| Quyền + tắt mod cho phiên bot | [settings.json](settings.json) |
| Canh bot (giữ thức, tự mở lại, làm mới 4h, tóm tắt 7h, sao lưu 3h) | [bot-watchdog.sh](bot-watchdog.sh) |
| Báo cáo lên Telegram (mọi phiên Claude, cuối việc): mặc định qua bot Điều hành, `--notebook` qua Sổ nhớ | [report.sh](report.sh) |
| Giao việc cho phiên Claude nền / làm tiếp / dừng | [assign-task.sh](archive/assign-task.sh) (`"<yêu cầu>"`, `--continue N "<trả lời>"`, `--stop N`) |
| Liệt kê việc đang có trên Mac | [running-tasks.sh](archive/running-tasks.sh): tiến trình Claude đang sống → biến `CLAUDE_CODE_HOST_SESSION_ID` → dữ liệu phiên của app (`~/Library/Application Support/Claude/claude-code-sessions/*/*/local_*.json`: tên, `postTurnSummary`) + tiến trình con (ffmpeg, render, python) + đoạn Claude viết cuối trong transcript. Không dùng mod Sổ việc để biết "đang chạy": lệnh dài (render) không có lượt nói nên mod ghi là nghỉ |
| Cài đặt (tạo thư mục, đăng ký launchd `com.david.notebook-bot`) | [install.sh](install.sh) |
| Dữ liệu (không lên GitHub) | `~/Documents/2-personal/notebook-bot/`, sao lưu Drive `mac-backup/notebook-bot/` |
| Token + danh sách người được nhắn (không lên GitHub) | `~/.claude/channels/so-tay/` |

**Bot chính:** bot Sổ nhớ (David chốt tối 12/11/2026, bỏ Hermes Agent; ngày 29/11/2026 gỡ hết mã và tài liệu Hermes khỏi repo, bản cũ còn trong lịch sử git).

**Tiết kiệm token bot Sổ nhớ** (22/11/2026, việc #40, David: "bot này chỉ là thư ký tổng hợp, tối ưu token mà vẫn giữ đủ vai trò thư ký"). Đo 3 ngày 19–22/11 (173 tin): mỗi lần mở lại phiên nạp sẵn 75–88 nghìn token (68 lần mở lại vì dọn sau 30 phút nghỉ); mỗi lượt gọi trung bình 93 nghìn token; bot Read cả hộp thư tháng (75KB) 21 lần chỉ để nối một dòng. Sửa:
- `add-row.sh`: nối dòng không cần đọc file. Sửa dòng có sẵn: Grep rồi Edit (đã thử: Edit chạy được sau Grep, không cần Read cả file).
- Luật lõi `bot-rules.md` từ 18KB xuống khoảng 8KB; phần ít dùng sang `bot-rules/`, chỉ đọc khi gặp việc.
- Lệnh mở bot (`bot-watchdog.sh`): `--model sonnet`, `--tools Read,Edit,Write,Grep,Glob,Bash` (bỏ công cụ và danh sách skill không dùng: phần nạp sẵn 38 nghìn còn 15 nghìn, trước khi rút luật); `settings.json` có `claudeMdExcludes` bỏ `~/.claude/CLAUDE.md` và `david.md` (bot không cần hồ sơ nghề); không gõ `[KHOI-DONG]` lúc mở phiên (tốn một lượt).
- Bỏ phần giao việc, duyệt, xem phiên khỏi bot (bot Điều hành lo): bớt luật và quyền.
- Đo sau (thử 23/11 00:00): mỗi lượt gọi 13–15 nghìn token, một tin ba việc (ghi hộp thư, đếm việc, tra danh bạ) tổng khoảng 54 nghìn token, trước đó khoảng 280 nghìn.
- Đo lại: tổng `usage` trong `~/.claude/projects/<đường dẫn sổ nhớ, ký tự lạ thành "-">/*.jsonl` (cache_read, cache_creation) chia số lượt.

**Điều khiển từ xa** (từ 20/11 chuyển sang bot Điều hành; Sổ nhớ chỉ còn giao việc mới khi David nhờ ở đây, phần dưới là lịch sử):** bot là trạm điều khiển (Opus từ 11/11, vì Haiku giao nhầm đường; thiếu quyền thì luôn tự giao việc, không bảo David bật quyền). Ghi nhớ, câu hỏi nhanh thì tự làm; việc liên quan tới file thì chạy `assign-task.sh`: mở phiên Claude Code thật (Opus, chế độ auto, thư mục bộ não) ở chế độ **Remote Control** (`--remote-control="Telegram #N · …"`) trong screen `viec-N`, nên phiên hiện trong app Claude (Mac, điện thoại) và claude.ai/code, David xem và gõ tiếp được. **Đổi tài khoản Claude trên app thì phải đăng nhập lại cả Claude trong Terminal** (`claude auth logout` rồi `claude auth login`, David tự làm): app và Terminal giữ đăng nhập riêng; thiếu bước này phiên vẫn chạy nhưng app báo "Không tìm thấy phiên này" (gặp 14/11/2026). `bot-watchdog.sh` tự nhận ra khi app đổi tài khoản (thư mục phiên app ghi gần nhất đổi), mở sẵn Terminal chạy `claude auth logout; claude auth login` và nhắn David bấm cho phép; mốc ở `.status/app-account`. Ghi `assigned-tasks.md`. Phiên báo `report.sh "#N ✅/❓ …"` (tự ghi trạng thái vào `assigned-tasks.md`); David nhắn qua bot → `--continue N` gõ thẳng vào phiên (không bấm Esc vì Esc ngắt việc; phiên bận thì Claude xếp hàng tin), phiên đã đóng thì mở lại bằng `--resume`. Xong hoàn chỉnh thì tin ✅ hỏi "Đóng phiên #N nhé?", David trả lời "đóng" → bot chạy `--stop N`. Phiên nghỉ quá 12 giờ thì bot-watchdog đóng cho giải phóng dung lượng máy. Mọi phiên Claude Code mở trên Mac (cả phiên David tự mở ở terminal) cũng tự bật Remote Control nhờ `remoteControlAtStartup: true` trong `~/.claude/settings.json` (`install-hooks.py` ghi). Phiên việc bỏ mọi biến `CLAUDE*` và `TELEGRAM_STATE_DIR`. Thử 11/11: giao, gõ tiếp, mở lại phiên đã đóng đều đạt. (Đường `claude://code/new` của app chỉ mở khung trống chờ bấm gửi, không tự chạy được.)

**Cài trên máy mới:** cài Bun (`curl -fsSL https://bun.sh/install | bash`), `claude plugin install telegram@claude-plugins-official --scope user`, David tự ghi `TELEGRAM_BOT_TOKEN=...` vào `~/.claude/channels/so-tay/.env` (chmod 600), cấp **Toàn quyền truy cập ổ đĩa** cho `/usr/bin/screen`, rồi `bash automation/notebook-bot/install.sh`. Nhắn bot lấy mã ghép cặp, thêm vào `allowFrom` trong `access.json`, đặt `dmPolicy` = `allowlist`.

**Nâng bot theo hình mẫu thư ký** (28/11/2026, David duyệt; hình mẫu: `knowledge-base/role-models/8-brain-and-automation.md` mục 8.4). Thêm: gõ lệnh Bash đúng dạng được phép (15 lần bị từ chối trong 7 ngày); mọi con số tiền lấy từ `expense-calculator.py`; tài liệu sở thích `so-thich.md` trong thư mục sổ; tin có việc cần quyết thì dòng đầu "Anh cần quyết:"; thẻ `[NHIN-LAI-TUAN]` (chủ nhật 19:30, buổi tối là giờ ra quyết định; dòng trong `task-reminder.md`): việc cũ hỏi giữ / dời / bỏ, lời hứa còn mở, tiền tuần, hẹn 7 ngày tới, năm số đo của `measure-bot.py`; thẻ `[CHUAN-BI-HEN]` (20:00 hằng ngày): bot-watchdog chỉ gõ vào bot khi `appointments.md` có hẹn ngày mai, bot gửi phiếu chuẩn bị từng hẹn. Thử 28/11 17:31: tin nhìn lại tuần đúng mẫu (lần 16:5x gặp giới hạn 5 giờ của gói).

**Tự đóng phiên tự động đã xong** (28/11/2026, David: "các thao tác tự động sau khi làm xong thì tự đóng và xoá các phiên đi"). Phiên Remote Control biến khỏi danh sách app Claude khi tiến trình Claude tắt (thử 28/11: thoát bằng /exit hay tắt screen đều mất). Lỗi cũ: phiên lịch chỉ bị đóng khi cùng việc chạy lần sau (việc tuần mở cả tuần); quy tắc "phiên việc nghỉ 12 giờ" đo bằng giờ sửa file lịch sử mà Remote Control ghi lại file đó liên tục, nên không bao giờ chạy (có phiên mở 8 ngày). Sửa: `close-session.py` (bot-watchdog gọi mỗi phút) đo rảnh bằng `~/.claude/sessions/<pid>.json` (`status` idle, `statusUpdatedAt`): phiên lịch rảnh 20 phút, David chưa nhắn vào và không còn chờ kiểm kết quả thì đóng; phiên việc Telegram đã xong rảnh 20 phút thì đóng; mọi phiên tự động rảnh quá 12 giờ thì đóng. Không đụng bot Sổ nhớ, canh bot, phiên David tự mở. Lịch sử vẫn còn trong `~/.claude/projects/`. Lần chạy đầu 28/11 14:33 đóng 12 phiên cũ.

**Tin nhắn lúc hết hạn mức không bị mất** (28/11/2026, David báo: 25–27/11 hết hạn mức tuần, 6 tin tài chính, thói quen, yêu cầu viết quy trình nhắn bot không được xử lý). Nguyên nhân: plugin Telegram vẫn nhận tin và đưa vào phiên, Claude trả lỗi "You've hit your weekly limit"; sau 10 phút nghỉ bot-watchdog `/clear` nên tin không bao giờ được làm lại (lời báo cũ "tin nhắn vẫn được giữ" là sai). Sửa: `missed-messages.py` đọc lịch sử phiên bot, tin nào lượt sau là lỗi API (`isApiErrorMessage`) hoặc phiên tắt trước khi trả lời thì tính là sót; bot-watchdog (bước 6b) mỗi 30 phút gõ lại một khối `[TIN-SOT]` vào bot khi bot rảnh; còn hết hạn mức thì khối đó cũng lỗi và vẫn tính là sót, lần sau gõ lại. Bot ghi theo giờ gốc, Grep hộp thư trước để không ghi trùng, trả lời một tin gộp "📥 Đã xử lý bù n tin". Thử 28/11 14:20: dò ra đúng 6 tin, bot ghi đủ vào hộp thư, Tài chính, nhật ký, Việc cần làm. Chỉ dò 3 ngày gần nhất.

**Vì sao làm vậy (bài học 11/11/2026):**
- Token để ở `channels/so-tay/` (đặt `TELEGRAM_STATE_DIR`), không ở `channels/telegram/`: plugin cho phiên mở sau tắt bot của phiên trước, nên mọi phiên Claude khác không được thấy token.
- launchd chạy qua `screen` vì macOS chặn tiến trình nền đọc Documents; chỉ cấp quyền cho `screen`.
- Mod giao diện đã gỡ hết 13/11/2026; `settings.json` của bot vẫn tắt chúng phòng khi có máy còn cài.
- Kết nối Telegram đôi khi hỏng lúc mở phiên mà không báo (`/mcp` ghi failed, không có tiến trình `bun server.ts`): bot-watchdog.sh thấy vậy sau 2 phút thì mở lại phiên.
- `MCP_TIMEOUT=120000`: lần đầu Bun cài thư viện lâu hơn 30 giây.
- `ProcessType` = `Interactive` trong plist: không có thì launchd hạ ưu tiên tiến trình nền, mỗi lần đọc/sửa file chậm 6–18 giây, một tin mất ~2 phút. `ENABLE_TOOL_SEARCH=false` nạp sẵn công cụ, bớt một vòng. `ackReaction` 👀 báo đã nhận tin ngay.
- Chế độ `dontAsk`: không có ai bấm duyệt, việc ngoài quyền tự bị từ chối thay vì treo. Model Sonnet (Haiku 11/11 phân loại nhầm, Opus 11/11–22/11 quá tốn; xem mục Tiết kiệm token), tắt kết nối claude.ai và bộ nhớ tự động trong phiên bot. Bash chỉ cho ba lệnh: `add-row.sh`, `voice-messages.sh`, `find-session.py`, lấy giờ từ `ts` của tin; nhắc đúng giờ và nhắc lặp ("- mỗi ngày / mỗi thứ 2, thứ 5 / mỗi ngày 15 HH:MM · …", tính bằng `repeat-reminder.py`; dòng kết bằng `+ việc chưa xong` thì tin kèm danh sách việc `[ ]` của `task-list.md`; nội dung bắt đầu bằng thẻ máy như `[HOI-THOI-QUEN]` thì gõ vào phiên bot để bot đọc nhật ký hôm nay, chỉ hỏi thói quen chưa báo, khung 20:30 kèm lời khuyên cafe/thuốc lá; máy dán tin qua bộ đệm screen (lệnh `stuff` bỏ im lặng tin dài hơn ~1024 byte), chỉ tính đã gửi khi tin hiện trong lịch sử phiên bot, chưa thấy thì 5 phút gõ lại, tối đa 3 lần; bot đang mở lại thì chờ; quá 3 lần hoặc trễ 30 phút thì gửi thẳng chữ cố định) do bot-watchdog.sh đọc `task-reminder.md`, không dùng CronCreate (mất khi phiên mở lại).

**Chế độ Auto + cổng duyệt** (David chốt 11/11/2026 "tôi chỉ quan tâm kết quả"; 14/11 đổi từ toàn quyền Bypass sang Auto theo bài học "16 bài học sau 1000 giờ dùng Claude"): phiên việc giao qua Telegram chạy `--permission-mode auto` (Claude tự làm, bộ phân loại an toàn của Claude tự chặn việc trông nguy hiểm) với `TELEGRAM_VIEC=1`. Hook `PreToolUse` [approval-gate.py](archive/approval-gate.py) chỉ bật khi có biến đó, hai mức: **tự chạy + ghi sổ** `~/Documents/2-personal/notebook-bot/.status/self-approve.log` (xoá file, cài/gỡ phần mềm, sửa cấu hình máy hoặc Claude, sudo, thao tác GitHub thường), phiên kể lại trong tin báo cáo cuối; **vẫn hỏi** David qua Telegram (dùng chung `hoi_david` trong remote-approval.py) chỉ khi đăng/gửi ra ngoài, bấm/điền trên web (luật không tự động vào mạng xã hội và quyền riêng tư), tốn tiền, đẩy đè GitHub hoặc xoá repo (luật một GitHub công khai giữ toàn bộ bộ não), xoá ổ đĩa: "đồng ý" thì chạy, "không" hoặc 30 phút thì chặn. Mẫu có dấu `!` trong lý do là mức hỏi. Thử 11/11: chặn `rm`, hỏi, "đồng ý" tới lúc xoá 10 giây. Thư mục bộ não mới (lần đầu, hoặc sau khi đổi tên / chuyển chỗ) thì phiên việc dừng ở hộp "Yes, I trust this folder": David tự bấm (`screen -r viec-N`, chọn Yes, Enter, rồi Ctrl-A D để thoát), Claude không tự bấm vì là quyết định bảo mật. Phiên mới trong app tự bật Remote Control (cài đặt app `connect_new_sessions_to_remote_control`).

**Hộp thư phiên** ([session-inbox.py](archive/session-inbox.py), hook `PostToolUse` + `Stop` cho mọi phiên, cài bằng `automation/install-hooks.py`): lời David qua Telegram cho một phiên **anh tự mở** (app Claude, terminal). Bot chạy `session-inbox.py gui "<từ khoá phiên>" "<lời>"`: tìm phiên đang mở theo tên (tiến trình Claude → `CLAUDE_CODE_HOST_SESSION_ID` → dữ liệu phiên của app → `cliSessionId`), bỏ thư vào `.status/session-inbox/<mã phiên>/`. Hook của phiên đó: sau mỗi bước (PostToolUse) thêm lời vào ngữ cảnh; khi xong lượt (Stop) chặn dừng để làm tiếp theo lời. Phiên đang nghỉ hẳn thì chưa nhận: bot báo David mở phiên trên app/điện thoại. Báo David "📨 Phiên Claude đã nhận lời anh". Thử 11/11 trên phiên CLI: đạt. Lý do: không có đường chính thức để chương trình ngoài gõ vào phiên của app Claude.

**Duyệt từ xa** ([remote-approval.py](archive/remote-approval.py), hook `PermissionRequest` cho mọi phiên, cài bằng `automation/install-hooks.py`): David vắng (Mac không có thao tác ≥2 phút, hoặc nhắn bot "tôi đi vắng") thì yêu cầu duyệt và câu hỏi lên Telegram **bằng tiếng Việt dễ hiểu**: xin phép thì Haiku (`claude -p`, bỏ biến môi trường `CLAUDE*` để không bị coi là phiên lồng) viết 3 dòng Việc muốn làm · Để làm gì · Rủi ro từ lời Claude vừa nói trong phiên; câu hỏi thì hiện đủ câu, lựa chọn và mô tả. David trả lời tự nhiên ("đồng ý", "không vì…", "2"), mã chỉ cần khi nhiều yêu cầu cùng lúc. Hook gõ `[CHO-DUYET]` vào phiên bot để bot biết; bot ghi `.status/approvals/MÃ.tra`, hook trả quyết định cho phiên. 30 phút không trả lời → hộp thoại về màn hình Mac. Thử 11/11 bằng phiên CLI: duyệt Bash, trả lời câu hỏi, duyệt Write đạt; "đồng ý" tới lúc lệnh chạy 8 giây.

**Canh 24/7** (`bot-watchdog.sh`, mỗi phút; thử 11/11: tắt máy chủ Telegram → Claude tự bật lại tức thì; tắt phiên → mở lại sau 50 giây):

| Hỏng | Tự sửa |
|---|---|
| Phiên bot chết, thừa phiên | Mở lại đúng một phiên |
| Máy chủ Telegram chết / Claude bỏ qua bước bật lúc mở phiên / bị giành (409) | Không thấy `bun server.ts` sau 40 giây → gõ `/mcp reconnect plugin:telegram:telegram` (tối đa 3 lần), không được thì mở lại phiên |
| Còn máy chủ nhưng không giữ kết nối Telegram (sau khi Mac thức dậy, đổi Wi-Fi) | Có mạng mà mất kết nối >3 phút → mở lại; không có mạng >30 phút → báo David |
| Phiên treo (đang làm >10 phút) / hộp thoại chặn | Bấm Esc; >15 phút → mở lại |
| Hết hạn mức gói, chưa đăng nhập / hết hạn đăng nhập | Báo David (3 giờ / 6 giờ một lần); mất đăng nhập Terminal thì tự mở Terminal chạy `claude auth login` một lần, David chỉ bấm cho phép trên trình duyệt |
| Mở lại >4 lần trong 30 phút | Báo David cần xem |
| Đổi tài khoản Claude, ngữ cảnh đầy | Mở lại khi đổi; làm mới 4h sáng |

- Tin David gửi lúc bot hỏng **không mất**: Telegram giữ tới 24 giờ, bot nối lại thì nhận.
- Nhắc đúng giờ và cảnh báo gửi thẳng qua Telegram (`report.sh --send-only`), không cần Claude chạy. Tóm tắt sáng chỉ đánh dấu khi gửi được, thử lại tới 12h.
- Nhắc chỉ gửi mục tới giờ trong 60 phút qua, mỗi giờ hẹn một lần (bot sửa chữ dòng cũ không gửi lại), bỏ dòng `· (đã …)`. Giờ theo múi của Mac, bot-watchdog ghi `.status/timezone.md` (CLAUDE.md của bot nhập file này); đổi múi thì mở lại bot.
- Gọi phiên bot bằng mã đủ (`12345.notebook-bot`): tên `notebook-bot` là đầu của `notebook-bot-watchdog` nên `screen -S notebook-bot` bị nhầm.
- Nhận máy chủ Telegram bằng `pgrep -fx ".*/bun server\.ts"` (khớp trọn): `pgrep -f` khớp cả lệnh khác có chữ đó và báo nhầm.
- PATH có `/usr/sbin` (lsof, taskpolicy). Không chạy `claude mcp list` với `TELEGRAM_STATE_DIR` của bot: nó giành kết nối.
- Mac gập máy hoặc rút điện (ngủ), mất mạng: không giữ Mac thức (David chốt 16/11), máy **chạy bù khi thức lại** (gặp 15–16/11: gập máy chạy pin ngủ 15 giờ, lịch 7h bị bỏ). Vòng kiểm cách vòng trước > 3 phút hoặc không có mạng = gián đoạn: không mở, không làm mới phiên nào (lúc DarkWake phiên mở ra sẽ đông cứng). Có mạng và hai vòng liền nhau = thức hẳn: chạy bù lịch lỡ (đuôi `· bù Nh` ở `schedule/run-schedule-table.md`, phiên bù nhận giờ gốc), nhắc giờ lỡ dưới 12 giờ (ghi "trễ"), gửi lại tin trong `.status/send-queue/` (`report.sh` thử 3 lần, hỏng thì cất vào đó), gõ `[SAU-MAT-MANG]` vào bot, và nếu gián đoạn ≥ 10 phút thì nhắn David một tin 📶 (việc đã bù, số tin gửi lại). Làm mới phiên bot hằng ngày chỉ khi bot nghỉ ≥ 5 phút (đang xử lý tin dồn thì không tắt). Không tự sửa được: Mac khởi động lại mà chưa đăng nhập macOS.
- Sức khoẻ: `bash automation/notebook-bot/running-tasks.sh` (mục "Sức khoẻ bot"), hoặc hỏi bot "bot có ổn không".

Xem phiên bot: `screen -r notebook-bot` (thoát: Ctrl-A rồi D). Nhật ký canh: `~/Documents/2-personal/notebook-bot/.status/bot-watchdog.log`.

**Học từ Hermes** (12/11): tin thoại → `voice-messages.sh` (ffmpeg + whisper-cli, mô hình `~/whisper-models/ggml-large-v3-turbo.bin`, ~5 giây, 0 token) · bot nghỉ 10 phút thì bot-watchdog gõ `/clear` (30 phút tới 22/11) (mục 7, nhớ dấu ở `.status/cleaned`) · `automation/find-session.py` tìm lại cuộc trò chuyện cũ · Tự học sáng thứ 6: từ 22/11 là lịch tự chạy `weekly-self-learning` (`../schedule/run-schedule-table.md`), không qua bot.

**Không gắn tài khoản** (14/11): mọi lịch tự chạy (tổng hợp tin 7:00, gom 23:00, đóng gói thứ 6 06:30) ở `automation/schedule/run-schedule-table.md`; tới giờ bot-watchdog chạy `schedule/run-schedule.sh` mở phiên "Lịch · <tên> · dd/mm" hiện trong app (Remote Control + Claude in Chrome), tài khoản nào đăng nhập cũng chạy. Không dùng Scheduled tasks của app. Nhắc có thẻ máy chạy một lần: `- chỉ ngày YYYY-MM-DD HH:MM · [THẺ] …`. Kiểm tra sau khi đổi tài khoản: `bash automation/check-accounts.sh`.

## Mã đăng nhập dài hạn

Bot chạy bằng Claude trong Terminal, đăng nhập riêng với app Claude. Đăng nhập thường có lúc mất khi Mac ngủ và mất mạng lâu (gặp 17/11 19:44, bot tắt tới khi David đăng nhập lại). Cách gỡ gốc: bot dùng mã dài hạn (~1 năm). David tự làm một lần, AI không chạm vào mã:

1. Terminal: `claude setup-token`, bấm cho phép trên trình duyệt, Terminal in ra mã.
2. `pbpaste > ~/.claude/channels/so-tay/claude-token && chmod 600 ~/.claude/channels/so-tay/claude-token` (chép mã trước). File này không lên GitHub.
3. Máy canh tự nhận trong 1 phút, mở lại bot bằng mã. Kiểm: `bash automation/check-accounts.sh`.

Mã chỉ dùng cho bot. Phiên lịch và phiên việc hiện trong app (Remote Control) vẫn cần đăng nhập thường; mất thì máy tự mở Terminal đăng nhập và nhắn David. Mã hết hạn (~1 năm) thì làm lại 3 bước trên.
