import sys
from slide_library import *

OUTPUT_DIRECTORY = sys.argv[1]

# ---------------- Bài 0 · Tổng quan gói ----------------
deck = Deck("Bài 0 · Tổng quan gói")
slide = deck.slide("dark")
eyebrow(slide, "Dựng video bằng AI trên máy tính · Tổng quan gói", 2.2)
text_box(slide, 0.9, 2.7, 11, 1.6, "Từ tư liệu thô đến video hoàn chỉnh", 54, COLORS["paper"], True, HEADING_FONT, spacing=1.0)
text_box(slide, 0.9, 4.75, 10.5, 1.2, "Bạn đưa tư liệu, nói muốn gì, xem và phản hồi. Trợ lý AI trên máy bạn dựng phần còn lại.", 22)
text_box(slide, 0.9, 6.3, 11, 0.4, "Quy trình · Lộ trình 4 buổi · Phiếu khảo sát và nghiệm thu", 14, COLORS["light_grey"])

slide = deck.slide("accent")
eyebrow(slide, "Cam kết của gói")
text_box(slide, 0.9, 1.7, 11.5, 2.4, "Bạn tự dựng 1 video bất kì bằng AI trên máy mình, không cần trainer, và đã dựng xong ≥ 4 video.", 40, COLORS["ink"], True, HEADING_FONT, spacing=1.1)
card(slide, 0.9, 4.6, 5.6, 1.6, "Ra được", "Cắt ghép, phụ đề, chữ, đồ hoạ, nhạc, âm lượng chuẩn, đủ khung cần đăng, clip ngắn, ảnh bìa.", highlighted=True)
card(slide, 6.8, 4.6, 5.6, 1.6, "Chưa đạt thì sao", "Trainer kèm tiếp tới khi đạt cả hai điều kiện.", highlighted=True)
footer(slide, "Tổng quan")

slide = deck.slide()
eyebrow(slide, "Cả khoá trong một hình"); title(slide, "Bạn đưa video, AI dựng, bạn nhận đủ file")
flow = [("Smartphone", "1 · Bạn đưa", "Video quay bằng điện thoại, ghi âm, ảnh. Chưa cần sửa gì."),
        ("Bot", "2 · Trợ lý AI làm", "Đọc sổ tay cách làm (SOP), tự chạy 8 bước ngay trên máy bạn."),
        ("MonitorSmartphone", "3 · Bạn nhận", "Bản ngang cho YouTube, bản dọc cho TikTok, clip ngắn, ảnh bìa.")]
for index, (icon, heading, description) in enumerate(flow):
    tile(slide, 0.9 + index * 4.0, 2.2, 3.55, 2.8, icon, heading, description, dark_tile=(index == 1), heading_size=20, description_size=16)
    if index < 2: icon_picture(slide, "ArrowRight", 4.47 + index * 4.0, 3.3, 0.4, COLORS["orange"])
text_box(slide, 0.9, 5.25, 11.5, 0.4, "VIỆC CỦA BẠN CHỈ CÓ BA", 13, COLORS["rust"], True, HEADING_FONT)
for index, (icon, heading) in enumerate([("MessageCircle", "Nói muốn gì"), ("Eye", "Xem bản AI làm"), ("PencilLine", "Nói chỗ chưa ưng")]):
    icon_picture(slide, icon, 0.9 + index * 4.0, 5.75, 0.45, COLORS["orange"])
    text_box(slide, 1.5 + index * 4.0, 5.8, 3.2, 0.5, heading, 19, COLORS["ink"], True, HEADING_FONT)
footer(slide, "Tổng quan · không cần biết lập trình, không cần biết dựng video")

slide = deck.slide()
eyebrow(slide, "Hiểu bằng chuyện đời thường"); title(slide, "Trợ lý AI giống thợ phụ ngồi tại máy bạn")
analogies = [("House", "Thợ đến tận nhà, tự cầm đồ nghề làm", "Bot", "Trợ lý AI chạy lệnh: tự làm trên máy, xin phép trước"),
       ("BookOpen", "Công thức nấu ăn dán trên tủ lạnh", "FileText", "SOP: sổ tay cách làm, AI đọc mỗi lần dựng"),
       ("Wrench", "Hộp đồ nghề: kéo, băng dính, sổ ghi", "Scissors", "Công cụ miễn phí: ffmpeg cắt ghép, Whisper chép lời"),
       ("NotebookPen", "Khách chê mặn, đầu bếp sửa luôn công thức", "RefreshCw", "Phản hồi: AI sửa video và sửa một câu SOP")]
text_box(slide, 0.9, 2.05, 5.4, 0.3, "TRONG ĐỜI THƯỜNG", 12, COLORS["light_grey"], True, HEADING_FONT)
text_box(slide, 7.0, 2.05, 5.4, 0.3, "KHI DỰNG VIDEO BẰNG AI", 12, COLORS["light_grey"], True, HEADING_FONT)
for index, (life_icon, life_text, machine_icon, machine_text) in enumerate(analogies):
    y = 2.45 + index * 1.05
    box(slide, 0.9, y, 5.4, 0.88, COLORS["card"], COLORS["line"]); icon_picture(slide, life_icon, 1.1, y + 0.2, 0.48, COLORS["rust"])
    text_box(slide, 1.8, y, 4.35, 0.88, life_text, 16, COLORS["ink"], anchor=MSO_ANCHOR.MIDDLE)
    icon_picture(slide, "ArrowRight", 6.45, y + 0.26, 0.36, COLORS["orange"])
    box(slide, 7.0, y, 5.4, 0.88, COLORS["ink"]); icon_picture(slide, machine_icon, 7.2, y + 0.2, 0.48, COLORS["soft"])
    text_box(slide, 7.9, y, 4.35, 0.88, machine_text, 16, COLORS["paper"], anchor=MSO_ANCHOR.MIDDLE)
footer(slide, "Tổng quan")

slide = deck.slide()
eyebrow(slide, "Kế hoạch · bộ công cụ"); title(slide, "Năm thứ AI dùng để dựng, bốn thứ miễn phí")
items = [("Trợ lý AI chạy lệnh", "Đọc SOP, chạy các công cụ dưới, tự kiểm kết quả. Claude Code, Codex CLI, Gemini CLI: chọn cái đang có."),
         ("ffmpeg", "Cắt, ghép, xoay, đổi khung, gắn phụ đề, lọc tiếng, chuẩn âm lượng, xuất file."),
         ("Whisper", "Chép lời có mốc thời gian để AI “nghe” được video."),
         ("Remotion", "Khi cần đồ hoạ: chữ chuyển động, hình minh hoạ, khung trình bày bằng code."),
         ("SOP", "Quy trình vận hành chuẩn: phong cách, luật, cách làm. AI đọc mỗi lần, sửa dần cho đúng ý.")]
icons = ["Bot", "Scissors", "Mic", "Shapes", "FileText"]
for index, (heading, description) in enumerate(items[:3]): card(slide, 0.9 + index * 3.9, 2.25, 3.65, 2.0, heading, description, highlighted=(index == 0), icon=icons[index])
for index, (heading, description) in enumerate(items[3:]): card(slide, 0.9 + index * 3.9, 4.5, 3.65, 2.0, heading, description, highlighted=(index == 1), icon=icons[3 + index])
footer(slide, "Quy trình")

slide = deck.slide()
eyebrow(slide, "Quy trình · nhìn nhanh"); title(slide, "8 bước dựng một video, AI làm cả 8")
eight_steps = [("FolderInput", "1 · Nạp", "Xếp file, đo video"), ("Ear", "2 · Hiểu", "Chép lời, xem cảnh"),
         ("ListOrdered", "3 · Kế hoạch", "Giữ đoạn nào, thứ tự nào"), ("Scissors", "4 · Dựng thô", "Cắt lặng, bỏ câu vấp"),
         ("Sparkles", "5 · Làm sạch", "Đúng chiều, đủ sáng, bớt ồn"), ("Captions", "6 · Chữ, hình", "Phụ đề, chữ nhấn, minh hoạ"),
         ("Music", "7 · Âm thanh", "Nhạc nền, chuẩn độ to"), ("MonitorSmartphone", "8 · Xuất", "Ngang, dọc, clip, ảnh bìa")]
for index, (icon, heading, description) in enumerate(eight_steps):
    tile(slide, 0.9 + (index % 4) * 2.92, 2.2 + (index // 4) * 2.25, 2.7, 2.05, icon, heading, description, dark_tile=(index == 7), heading_size=17, description_size=14)
footer(slide, "Quy trình · chi tiết từng bước ở hai slide sau")

for step_range, rows in [("1–4", [["#", "Bước", "AI làm", "Đạt khi"],
        ["1", "Nạp tư liệu", "Xếp file vào thư mục tập, đo độ dài, khung, chất lượng", "Biết có gì trong tay"],
        ["2", "Hiểu tư liệu", "Chép lời, chụp khung hình rải đều để “xem” cảnh", "Có lời chép + danh sách cảnh"],
        ["3", "Kế hoạch sản xuất", "Dòng thời gian: đoạn giữ, thứ tự cảnh, chỗ chữ, hình, nhạc", "Duyệt được trong 2 phút"],
        ["4", "Dựng thô", "Cắt, ghép theo kế hoạch; bỏ lặng, câu hỏng", "Mạch xem trơn"]]),
        ("5–8", [["#", "Bước", "AI làm", "Đạt khi"],
        ["5", "Làm sạch", "Xoay, cắt khung, chỉnh sáng màu nhẹ, giảm ồn", "Hình rõ, tiếng rõ"],
        ["6", "Phụ đề, chữ, đồ hoạ", "Phụ đề 5–8 chữ mỗi lần; chữ nhấn, hình không che chủ thể", "Đọc kịp, không rối"],
        ["7", "Nhạc, âm thanh", "Nhạc thấp dưới giọng, tiếng nhẹ, chuẩn âm khoảng −14 LUFS", "Nghe dễ chịu, đều tiếng"],
        ["8", "Xuất + tự kiểm", "Ngang, dọc, vuông, clip ngắn, ảnh bìa; chụp khung kiểm lỗi", "Đúng khung, không lỗi"]])]:
    slide = deck.slide()
    eyebrow(slide, f"Quy trình · bước {step_range}"); title(slide, "8 bước dựng một video")
    data_table(slide, 0.9, 2.2, 11.5, rows, [0.5, 2.4, 5.6, 3.0], size=15, row_height=0.8)
    footer(slide, "Quy trình")

slide = deck.slide("dark")
eyebrow(slide, "Phản hồi và luật dựng"); title(slide, "Mỗi phản hồi: sửa video, sửa một câu SOP")
text_box(slide, 0.9, 2.2, 11.5, 0.9, "Phản hồi ở bất kì bước nào → AI sửa video, rồi sửa đúng một câu trong SOP để lần sau tự đúng.", 20)
card(slide, 0.9, 3.6, 3.65, 2.4, "Lời thật", "Chữ trên video lấy đúng lời trong video. AI không bịa lời.", icon="Quote")
card(slide, 4.8, 3.6, 3.65, 2.4, "Dễ hiểu hơn cầu kì", "Mỗi video ít kiểu hiệu ứng.", icon="Eye")
card(slide, 8.7, 3.6, 3.65, 2.4, "An toàn", "Không sửa, không xoá file gốc. AI hỏi trước khi xoá hay tốn tiền. Không đưa mật khẩu cho AI.", icon="ShieldCheck")
footer(slide, "Quy trình")

slide = deck.slide()
eyebrow(slide, "Đòi hỏi máy"); title(slide, "Kiểm máy trước khi nhận học viên")
for index, (heading, description) in enumerate([("Hệ điều hành", "Mac hoặc Windows"), ("RAM", "≥ 16 GB"), ("Ổ trống", "≥ 50 GB"), ("AI", "Tài khoản có trợ lý chạy lệnh")]):
    box(slide, 0.9 + index * 2.92, 2.3, 2.7, 2.1, COLORS["card"], COLORS["line"])
    text_box(slide, 1.1 + index * 2.92, 2.5, 2.3, 0.4, heading.upper(), 13, COLORS["rust"], True, HEADING_FONT)
    text_box(slide, 1.1 + index * 2.92, 3.0, 2.3, 1.3, description, 26 if len(description) < 12 else 18, COLORS["ink"], True, HEADING_FONT)
text_box(slide, 0.9, 4.9, 11.5, 1.2, "Remotion miễn phí cho cá nhân và công ty ≤ 3 người, lớn hơn cần giấy phép (kiểm lại điều khoản lúc dạy). Máy không đủ thì nói thẳng, không nhận.", 17)
footer(slide, "Quy trình")

slide = deck.slide()
eyebrow(slide, "Lộ trình"); title(slide, "4 buổi 1:1 online, 90 phút, khoảng 4 tuần")
data_table(slide, 0.9, 2.2, 11.5, [["Buổi", "Bài", "Kết quả"],
    ["1", "1, 2", "Máy cài xong, AI dựng được video thử 30 giây"],
    ["2", "3, 4", "Video đầu tiên của học viên: dựng thô, sạch hình tiếng"],
    ["3", "5, 6", "Video đầu tiên có phụ đề, chữ, đồ hoạ, nhạc"],
    ["4", "7, 8 + nghiệm thu", "Xuất đủ khung; học viên tự dựng 1 video trước mặt trainer"],
    ["Kèm tới khi đạt", "nhắn tin", "Đủ 4 video"]], [1.8, 2.4, 7.3], size=16, row_height=0.62)
text_box(slide, 0.9, 6.1, 11.5, 0.6, "Giữa hai buổi: học viên dựng tư liệu thật của mình, gửi kết quả; trainer phản hồi trong 24 giờ.", 16)
footer(slide, "Lộ trình")

slide = deck.slide()
eyebrow(slide, "Quy trình một học viên"); title(slide, "Năm bước từ kiểm máy tới lời chứng")
numbered_steps(slide, 0.9, 2.3, 11.5, [("Kiểm máy", "15 phút: máy, RAM, ổ trống, AI đang dùng."),
    ("Phiếu khảo sát đầu vào", "Phần A của phiếu."),
    ("4 buổi theo giáo trình", "Mỗi buổi ghi: đã làm gì · kết quả · vấn đề · bài tập."),
    ("Nghiệm thu", "Học viên tự dựng 1 video, trainer chỉ xem."),
    ("Sau gói", "Lời chứng + số trước/sau.")], size=18, gap=0.82)
footer(slide, "Lộ trình")

slide = deck.slide()
eyebrow(slide, "Phiếu · A. Khảo sát đầu vào"); title(slide, "Bốn câu hỏi trước buổi 1")
survey_questions = [("Máy", "Mac / Windows · RAM · ổ trống"), ("AI", "Đang dùng AI nào, bản trả phí có trợ lý chạy lệnh chưa?"),
      ("Video hay làm", "Nói trước camera · vlog · sản phẩm · sự kiện · quay màn hình · ghi âm · khác"),
      ("Hiện dựng bằng gì", "App nào, mất bao lâu một video?")]
for index, (heading, description) in enumerate(survey_questions):
    card(slide, 0.9 + (index % 2) * 5.85, 2.25 + (index // 2) * 2.2, 5.6, 1.95, f"{index + 1} · {heading}", description, description_size=17)
footer(slide, "Phiếu khảo sát và nghiệm thu")

slide = deck.slide()
eyebrow(slide, "Phiếu · B. Trước / sau"); title(slide, "Điền cột Trước ở buổi 1, cột Sau khi nghiệm thu")
data_table(slide, 0.9, 2.4, 11.5, [["Chỉ số", "Trước", "Sau"],
    ["Thời gian công cho 1 video (giờ)", "", ""],
    ["Số video dựng được / tháng", "", ""],
    ["Tự tin tự dựng (1–10)", "", ""]], [6.5, 2.5, 2.5], size=18, row_height=0.9)
footer(slide, "Phiếu khảo sát và nghiệm thu")

slide = deck.slide("dark")
eyebrow(slide, "Phiếu · C. Nghiệm thu"); title(slide, "Đủ cả 3 mới xong gói")
checklist(slide, 0.9, 2.5, 11.5, ["Tự dựng 1 video từ tư liệu mới, trainer chỉ ngồi xem",
    "≥ 4 video đã dựng xong bằng cách này", "Lời chứng (ẩn danh nếu muốn) + số trước/sau"], size=24, gap=0.95)
footer(slide, "Phiếu khảo sát và nghiệm thu")

slide = deck.slide()
eyebrow(slide, "Từ điển nhỏ của cả khoá"); title(slide, "Gặp những từ này, hiểu đơn giản là")
glossary(slide, 0.9, 2.15, [("SquareTerminal", "Cửa sổ lệnh", "Ô để gõ chữ ra lệnh cho máy. Mac: Terminal, Windows: PowerShell."),
    ("Bot", "Trợ lý AI chạy lệnh", "Claude Code, Codex, Gemini CLI. Nghe bạn nói, tự làm trên máy."),
    ("FileText", "SOP", "Sổ tay cách làm. AI đọc nó trước mỗi lần dựng."),
    ("FolderOpen", "Thư mục tập", "Mỗi video một thư mục, ba ngăn: gốc · đang làm · thành phẩm."),
    ("Captions", "Phụ đề · chữ nhấn", "Chữ chạy theo lời nói · vài chữ lớn ở chỗ quan trọng."),
    ("Volume2", "LUFS", "Đơn vị đo độ to. Video trên mạng to khoảng −14."),
    ("RectangleVertical", "Ngang 16:9 · dọc 9:16", "Khung nằm cho YouTube · khung đứng cho TikTok, Reels."),
    ("ImagePlay", "Ảnh bìa (thumbnail)", "Ảnh hiện trước khi người xem bấm vào video.")], row_height=1.08)
footer(slide, "Tổng quan · không cần thuộc, AI lo phần kỹ thuật")

slide = deck.slide()
eyebrow(slide, "Việc trainer chuẩn bị"); title(slide, "Trước khách đầu tiên")
items = ["Bộ biểu mẫu: thiết lập hệ thống, SOP, hướng dẫn công việc, danh sách kiểm soát chất lượng",
         "Thử hướng dẫn thiết lập + SOP trên một máy Mac sạch và một máy Windows",
         "Bộ tư liệu thử (vài clip ngắn: nói, vlog, quay màn hình) cho buổi 1",
         "Kết quả mẫu để demo: video trainer đã dựng ở từng bước",
         "Chốt giá + kèm tiếp tối đa bao lâu",
         "Học viên thử đầu tiên"]
checklist(slide, 0.9, 2.2, 11.5, items, size=18, gap=0.68, done=[True, False, False, False, False, False])
footer(slide, "Lộ trình")
deck.save(f"{OUTPUT_DIRECTORY}/lesson-0-package-overview.pptx")

# ---------------- Bộ biểu mẫu ----------------
deck = Deck("Bộ biểu mẫu cho học viên")
slide = deck.slide("dark")
eyebrow(slide, "Dựng video bằng AI trên máy tính · Bộ biểu mẫu", 1.0)
text_box(slide, 0.9, 1.45, 11, 1.0, "Bốn biểu mẫu học viên dùng khi làm", 44, COLORS["paper"], True, HEADING_FONT)
form_rows = [("01 · Hướng dẫn thiết lập hệ thống", "Bài 1", "Cài trợ lý AI và công cụ dựng trên Mac / Windows"),
        ("02 · Quy trình vận hành chuẩn (SOP)", "Bài 2, 8", "AI dựng trọn 8 bước bằng một câu"),
        ("03 · Hướng dẫn công việc", "Bài 3–7", "Câu giao việc khi làm hoặc sửa từng bước"),
        ("04 · Danh sách kiểm soát chất lượng", "Bài 8", "Kiểm bản AI bàn giao trước khi dùng")]
for index, (heading, lessons, description) in enumerate(form_rows):
    card(slide, 0.9 + (index % 2) * 5.85, 2.75 + (index // 2) * 1.95, 5.6, 1.75, f"{heading} · {lessons}", description, description_size=17,
         icon=["Wrench", "FileText", "MessageSquareText", "ListChecks"][index])
footer(slide, "Bộ biểu mẫu")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 01 · Hướng dẫn thiết lập hệ thống"); title(slide, "Cần những gì, để làm gì")
data_table(slide, 0.9, 2.1, 11.5, [["Công cụ", "Việc", "Giá"],
    ["Trợ lý AI chạy lệnh (chọn 1)", "Đọc SOP, chạy công cụ, làm trọn 8 bước", "Theo gói AI đang trả"],
    ["ffmpeg", "Cắt, ghép, đổi khung, gắn phụ đề, chuẩn âm lượng", "Miễn phí"],
    ["Whisper", "Chép lời có mốc thời gian (chạy trên máy)", "Miễn phí"],
    ["Node.js", "Chạy trợ lý AI và Remotion", "Miễn phí"],
    ["Python", "Các bước tự động nhỏ", "Miễn phí"],
    ["Remotion", "Dựng chữ, hình minh hoạ bằng code", "Miễn phí cá nhân, công ty ≤ 3 người"]], [3.2, 5.0, 3.3], size=14, row_height=0.6)
text_box(slide, 0.9, 6.45, 11.5, 0.35, "Lệnh và tên gói đổi theo thời gian: trainer kiểm lại trang chính thức trước mỗi khoá.", 13, COLORS["rust"], True)
footer(slide, "Biểu mẫu 01")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 01 · Cách 1 (khuyên dùng)"); title(slide, "Để AI tự cài, bạn đọc và đồng ý từng lệnh")
numbered_steps(slide, 0.9, 2.2, 5.2, [("Cài Node.js", "từ nodejs.org, bản LTS."),
    ("Cài trợ lý AI", "theo trang chính thức; tự gõ mật khẩu, không đưa ai."),
    ("Tạo thư mục talking-video", "mở trợ lý AI trong đó, dán câu bên phải.")], size=16, gap=1.2)
code_block(slide, 6.5, 2.2, 5.9, 3.6, "Kiểm tra máy tôi đã có ffmpeg, Python,\nWhisper chưa. Thiếu cái nào thì cài,\nGIẢI THÍCH từng lệnh trước khi chạy\nvà hỏi tôi đồng ý. Xong thì chạy thử:\nchép lời một file mẫu 10 giây\nvà báo kết quả.", 15, "Câu dán cho trợ lý AI")
footer(slide, "Biểu mẫu 01")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 01 · Cách 2"); title(slide, "Tự cài bằng lệnh")
code_block(slide, 0.9, 2.1, 5.6, 2.6, "/bin/bash -c \"$(curl -fsSL https://raw.\n  githubusercontent.com/Homebrew/install/\n  HEAD/install.sh)\"\nbrew install ffmpeg node python pipx\npipx install openai-whisper", 12, "Mac · Terminal")
code_block(slide, 6.8, 2.1, 5.6, 2.6, "winget install Gyan.FFmpeg\nwinget install OpenJS.NodeJS.LTS\nwinget install Python.Python.3.12\npip install -U openai-whisper", 12, "Windows · PowerShell")
code_block(slide, 0.9, 4.95, 11.5, 1.65, "npm install -g @anthropic-ai/claude-code\nnpm install -g @openai/codex\nnpm install -g @google/gemini-cli", 12, "Trợ lý AI · chọn 1, kiểm lại lệnh trên trang chính thức")
footer(slide, "Biểu mẫu 01")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 01 · Kiểm tra và lỗi hay gặp"); title(slide, "In ra chữ, không báo lỗi là đạt")
code_block(slide, 0.9, 2.1, 5.2, 2.3, "ffmpeg -version\nwhisper --help\n\n# bản whisper.cpp:\nwhisper-cli --help", 14, "Kiểm tra cài xong")
text_box(slide, 0.9, 4.65, 5.2, 1.2, "Đạt rồi thì chép biểu mẫu 02 vào thư mục talking-video (Bài 2).", 16)
card(slide, 6.5, 2.1, 5.9, 1.3, "“command not found”", "Đóng mở lại Terminal / PowerShell; vẫn lỗi thì nhờ AI sửa đường dẫn.")
card(slide, 6.5, 3.6, 5.9, 1.3, "Whisper chậm", "Dùng --model small khi thử, medium khi làm thật.")
card(slide, 6.5, 5.1, 5.9, 1.3, "Hết ổ đĩa", "Mỗi tập xong chỉ giữ bản gốc + bản cuối.")
footer(slide, "Biểu mẫu 01")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 02 · Quy trình vận hành chuẩn (SOP)"); title(slide, "Lưu đúng tên để AI tự đọc, rồi điền phong cách")
for index, (assistant_name, file_name) in enumerate([("Claude Code", "CLAUDE.md"), ("Codex", "AGENTS.md"), ("Gemini CLI", "GEMINI.md")]):
    card(slide, 0.9, 2.15 + index * 1.15, 3.8, 1.0, assistant_name, file_name, description_size=16)
text_box(slide, 0.9, 5.7, 3.8, 1.0, "Giao việc chỉ cần nói: “Dựng episode-video-name”.", 15, COLORS["ink"], True)
box(slide, 5.0, 2.15, 7.4, 4.45, COLORS["card"], COLORS["line"])
text_box(slide, 5.25, 2.35, 7.0, 0.4, "1. PHONG CÁCH (HỌC VIÊN ĐIỀN, SỬA DẦN)", 13, COLORS["rust"], True, HEADING_FONT)
text_box(slide, 5.25, 2.85, 7.0, 3.7, ["Màu chính: …… · màu phụ: ……", "Kiểu chữ: tiêu đề …… · phụ đề ……",
    "Phụ đề: có / không · vị trí: dưới / giữa · cỡ: ……", "Dấu góc (tên / logo nhỏ): ……",
    "Nhạc: vui / lắng / không nhạc", "Khung xuất mặc định: ngang 16:9 · dọc 9:16 · vuông",
    "Video nói: giữ nguyên mạch / cắt gọn câu hỏng và khoảng lặng"], 16, COLORS["ink"], spacing=1.45)
footer(slide, "Biểu mẫu 02")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 02 · 2. Thư mục"); title(slide, "Mỗi video một thư mục tập, ba ngăn")
code_block(slide, 0.9, 2.1, 7.0, 4.4, "talking-video/\n├── AGENTS.md        SOP này\n├── music/            nhạc miễn phí bản quyền\n└── episode-<name>/\n    ├── 1-source/       tư liệu gốc\n    ├── 2-work/       transcript.srt, scenes.md,\n    │                plan.md, file tạm\n    └── 3-export/      horizontal-version.mp4, vertical-version.mp4,\n                     clip-1.mp4…, cover-image.jpg", 14)
card(slide, 8.2, 2.1, 4.2, 1.35, "1-source", "Không sửa, không xoá.", highlighted=True)
card(slide, 8.2, 3.6, 4.2, 1.35, "2-work", "Chỗ AI làm việc. Xong tập thì xoá file tạm.")
card(slide, 8.2, 5.1, 4.2, 1.35, "3-export", "Bản cuối để đăng.")
footer(slide, "Biểu mẫu 02")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 02 · 3. Khi tôi nói “Dựng episode-…”"); title(slide, "Làm một mạch 8 bước")
left_steps = [("Nạp", "đo độ dài, khung, chất lượng file trong 1-source/."),
     ("Hiểu", "chép lời → transcript.srt; chụp khung, mô tả cảnh → scenes.md."),
     ("Kế hoạch", "→ plan.md. Video > 5 phút hoặc nhiều cảnh: cho xem trước."),
     ("Dựng thô", "bằng ffmpeg, theo kế hoạch.")]
right_steps = [("Làm sạch", "xoay, cắt khung, sáng màu nhẹ, giảm ồn."),
     ("Phụ đề, chữ, đồ hoạ", "5–8 chữ mỗi lần; chữ nhấn đúng lời; không che."),
     ("Nhạc, âm thanh", "thấp dưới giọng; loudnorm khoảng −14 LUFS."),
     ("Xuất + tự kiểm", "các khung → 3-export/; chụp 6 khung kiểm lỗi; tự sửa.")]
numbered_steps(slide, 0.9, 2.15, 5.7, left_steps, size=14, gap=1.0)
numbered_steps(slide, 6.8, 2.15, 5.7, right_steps, size=14, gap=1.0, start=5)
text_box(slide, 0.9, 6.3, 11.5, 0.4, "Xong báo ngắn: file ở đâu, đã chọn gì vì sao, chỗ cần tôi xác nhận.", 14, COLORS["rust"], True)
footer(slide, "Biểu mẫu 02")

slide = deck.slide("dark")
eyebrow(slide, "Biểu mẫu 02 · 4. Luật"); title(slide, "Bốn luật AI giữ mỗi lần dựng")
for index, (heading, description) in enumerate([("Lời thật", "Chữ trên video lấy đúng lời trong video; không bịa lời."),
        ("Ít kiểu", "Dễ hiểu hơn cầu kì: mỗi video ít kiểu hiệu ứng."),
        ("An toàn", "Không sửa, không xoá 1-source/. Hỏi trước khi xoá file khác hay tốn tiền. Không hỏi, không lưu mật khẩu."),
        ("Tự sửa SOP", "Phản hồi → sửa video, rồi sửa đúng một câu trong SOP, báo câu đã sửa.")]):
    card(slide, 0.9 + (index % 2) * 5.85, 2.2 + (index // 2) * 2.2, 5.6, 1.95, heading, description, description_size=16)
footer(slide, "Biểu mẫu 02")

blocks = [
  ("Nạp và hiểu tư liệu", "Đo độ dài, khung, chất lượng các file trong\n[episode-…/1-source]. Chép lời (tiếng Việt) có mốc\nthời gian, liệt kê chữ không chắc. Chụp khung\nhình mỗi [10] giây, mô tả từng cảnh một dòng."),
  ("Kế hoạch sản xuất", "Tôi muốn ra: [video gì, dài bao nhiêu, khung\nnào, không khí gì]. Viết kế hoạch dạng bảng:\ngiây bắt đầu – kết thúc – cảnh / lời – chữ –\nhình – nhạc. Chưa dựng, cho tôi xem trước."),
  ("Dựng thô", "Dựng thô theo kế hoạch. Cắt khoảng lặng\n> [1] giây và câu nói hỏng rồi nói lại.\nChuyển cảnh: cắt thẳng, chỉ dùng mờ dần\nkhi đổi chủ đề."),
  ("Làm sạch", "Kiểm và sửa: chiều xoay, khung lệch, chỗ tối\nhay cháy sáng, tiếng ồn nền, tiếng to nhỏ\nkhông đều. Sửa nhẹ, giữ màu tự nhiên.\nBáo đã sửa gì."),
  ("Phụ đề và chữ", "Thêm phụ đề 5–8 chữ mỗi lần, [vị trí], không\nche mặt / sản phẩm. Thêm chữ nhấn ở [3] chỗ\nquan trọng nhất, lấy ĐÚNG lời trong video,\n≤ 6 chữ."),
  ("Đồ hoạ, hình minh hoạ, nhạc", "Đề xuất 2–3 chỗ cần hình minh hoạ, tôi chọn\nrồi mới làm. Nhạc nền từ thư mục music/ hợp\nkhông khí [vui / lắng], thấp dưới giọng,\nchuẩn âm khoảng −14 LUFS."),
  ("Xuất nhiều khung", "Xuất: [ngang 16:9 / dọc 9:16 bám chủ thể /\nvuông]. Cắt [1–3] clip ngắn 30–90 giây, mỗi\nclip một ý trọn. Ảnh bìa: khung rõ mặt / rõ\nsản phẩm nhất, ≤ 5 chữ. Chụp khung kiểm lỗi."),
  ("Sửa theo phản hồi", "Phản hồi của tôi: [phản hồi]. Sửa video,\nrồi sửa đúng một câu trong SOP để lần sau\ntự đúng. Cho tôi xem câu đã sửa.")]
for block_start in range(0, 8, 2):
    slide = deck.slide()
    eyebrow(slide, f"Biểu mẫu 03 · Hướng dẫn công việc ({block_start // 2 + 1}/4)")
    title(slide, "Câu giao việc từng bước: thay phần trong [ ]")
    for column_index in range(2):
        heading, assignment_text = blocks[block_start + column_index]
        code_block(slide, 0.9 + column_index * 5.85, 2.2, 5.6, 3.7, assignment_text.replace("\n", " "), 15, heading.upper())
    footer(slide, "Biểu mẫu 03")

slide = deck.slide()
eyebrow(slide, "Biểu mẫu 04 · Danh sách kiểm soát chất lượng"); title(slide, "Kiểm một video trước khi dùng")
checklist_columns = [("Trước khi giao AI", ["Tư liệu ở episode-<name>/1-source/, tên tiếng Anh viết đủ chữ", "Biết muốn ra gì: loại · dài · khung · không khí", "SOP đã có phong cách"]),
        ("Xem bản AI giao", ["Mạch trơn, không mất đoạn chính", "Hình đúng chiều, đủ sáng, không lệch", "Tiếng rõ, nhạc không lấn giọng", "Phụ đề đúng, đọc kịp, không che", "Chữ nhấn, đồ hoạ đúng lúc", "Bản dọc vẫn rõ chủ thể", "Clip ngắn đứng riêng vẫn hiểu", "Ảnh bìa rõ khi nhỏ"]),
        ("Sau khi xong", ["Phản hồi đã sửa vào SOP, không chỉ sửa video", "Giữ gốc + bản cuối, xoá file tạm trong 2-work/"])]
column_positions = [(0.9, 3.5), (4.6, 4.3), (9.1, 3.3)]
for (x, width), (heading, column_items) in zip(column_positions, checklist_columns):
    box(slide, x, 2.1, width, 4.55, COLORS["card"], COLORS["line"])
    text_box(slide, x + 0.2, 2.25, width - 0.4, 0.4, heading.upper(), 13, COLORS["rust"], True, HEADING_FONT)
    checklist(slide, x + 0.2, 2.75, width - 0.4, column_items, size=13, gap=0.47 if len(column_items) > 4 else 0.85)
footer(slide, "Biểu mẫu 04")
deck.save(f"{OUTPUT_DIRECTORY}/form-set.pptx")
print("ok")
