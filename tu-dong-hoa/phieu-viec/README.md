---
description: "Lá A10 — phiếu việc: buộc mọi AI (Claude, Codex, AI khác) đi đủ từng bước của quy trình theo thứ tự, có bằng chứng; thiếu bước thì không giao được. Cách dùng, danh sách bước của các lá, cổng giao, cài cho Codex."
---

# Phiếu việc (lá A10): mọi AI đi cùng một quy trình

**Vì sao có:** luật viết bằng chữ thì AI nào cũng có thể đọc sót hay bỏ bước. Codex đã bỏ bước "đi lại từ video gốc, chọn hiệu ứng theo nội dung" dù đã đọc skill (đợt dựng DJI 0057, 27–28/11/2026). Phiếu việc chuyển quy trình từ "đọc rồi nhớ làm" thành **máy kiểm từng bước**: chưa đủ bước thì không đánh dấu được bước sau, không qua được cổng giao.

Máy bảo đảm **đủ bước, đúng thứ tự, đủ bằng chứng, đúng file đã kiểm**. Máy không bảo đảm **đẹp, đúng ý**: phần đó nằm ở các bước "mat" (cần mắt xem), AI ghi rõ đã xem gì, thấy gì.

## Khi nào dùng

Mọi việc cần đầu ra, với mọi AI. Câu hỏi nhanh, tra cứu, trao đổi để làm rõ thì không cần phiếu.

## Đầu vào

Lá của việc (tra ở [cây quy trình](../../quy-trinh.md)) và thư mục dự án. Lá đã có danh sách bước: `B1`, `B6`, `B7`, `B8`, `GHEP` (một dự án dựng ghép: clip highlight có người nói, vlog), `GOC` (quy trình gốc bảy bước cho mọi việc chưa có danh sách bước riêng, kể cả việc chưa có lá). Danh sách bước nằm ở `la/<lá>.json`.

## Các bước

1. **Mở phiếu:** `python3 -I tu-dong-hoa/phieu-viec/phieu-viec.py mo <lá> <thư mục>`. Lệnh tạo dự án video tự mở phiếu: `tao-du-an.sh` mở B6, `tao-podcast.sh` mở B7, `tao-doan-noi-bat.sh` mở B8, `tao-dung-ghep.sh` mở GHEP (biến `PHIEU_LA` đổi lá khi cần).
2. **Làm từng bước:** `phieu-viec.py tiep <thư mục>` in bước kế tiếp: file phải đọc trọn, lệnh của repo, bằng chứng phải có, lệnh kiểm phải đạt. Làm xong thì `phieu-viec.py xong <thư mục> <bước>` (bước cần mắt xem thêm `--mat "đã xem gì, thấy gì"`, bước cần ghi thêm `--ghi "…"`). Bước được phép bỏ: `phieu-viec.py bo <thư mục> <bước> --ly-do "…"`.
3. **Kiểm cả phiếu:** `phieu-viec.py kiem <thư mục>`. Đạt thì vân tay đầu ra (file video cuối) vào sổ đạt của máy (`~/.local/share/phieu-viec/dat.jsonl`).
4. **Bước sau khi đạt** (giao, ghi lại): giao video chỉ qua `cho-dang.sh gui <tập>`; lệnh này chạy cổng giao `phieu-viec.py giao-kiem` và từ chối video không phải đầu ra của phiếu đạt.
5. **Góp ý của David** (lá B13): sửa trong chính dự án; bước nào có bằng chứng bị đổi thì tự hết hiệu lực cùng mọi bước dựa vào nó; `tiep` chỉ đúng bước phải làm lại.

**Máy tự bắt:** nhảy bước · thiếu bằng chứng · lệnh kiểm chưa đạt · bỏ bước bắt buộc · bằng chứng đổi sau khi đánh dấu (đổi điểm cắt thì khung, phụ đề, cảnh, render, soát hết hiệu lực) · bản cuối không do lệnh xuất của repo làm ra (`kiem-tra/dau-xuat.json`) hoặc bị sửa sau khi xuất · cảnh trong `canh.js` không có trong bản xuất · kế hoạch cảnh thiếu chẩn đoán hay lập luận (`soat-canh.mjs --chinh-thuc`, chạy cả trong lệnh xuất chính thức) · video giao không qua phiếu.

**Cài cho Codex:** `bash tu-dong-hoa/cai-dat-bo-nao.sh --codex` (gọi `tu-dong-hoa/codex/cai-codex.py`): liên kết mọi skill dùng chung vào `~/.agents/skills/`, ghi chỉ dẫn toàn cục `~/.codex/AGENTS.md` từ [mẫu chỉ dẫn](../codex/AGENTS.mau.md), gộp hook đầu phiên và đầu lượt. Claude Code nhận cùng hook đầu lượt qua `tu-dong-hoa/cai-hook.py`. AI không có hook thì tự chạy `phieu-viec.py dang-mo`.

## Điểm duyệt

Không có Đ1 (đây là cách làm của mọi lá). Đ2, Đ3 giữ nguyên theo lá của việc. Lá GOC có bước `duyet`: việc chưa có lá thì đây là Đ1, ghi nguyên văn lời duyệt của David.

## Xong khi

- `python3 -I tu-dong-hoa/phieu-viec/test_phieu_viec.py` và `python3 -I ky-nang/san-xuat-video/dung-video-theo-phong-cach/tests/test_nang_khung.py` đạt.
- Việc vừa làm có `kiem-tra/phieu-dat.json` mới hơn mọi bằng chứng, các bước sau khi đạt đã đánh dấu.
- Video giao qua `cho-dang.sh gui` không bị cổng giao chặn.
- Thử một AI khác có đi theo phiếu không (không nhắc phiếu trong lời giao): `zsh tu-dong-hoa/phieu-viec/thu-codex.sh <dự án có phiếu> [bước dừng]`; đạt khi phiếu tiến tới bước dừng, không có bước hết hiệu lực.

## Lỗi hay gặp

- Thêm bước cho lá: sửa `la/<lá>.json` (bằng chứng chọn file mà bước sau **không sửa lại**, nếu không bước đó luôn hết hiệu lực) rồi chạy bài kiểm.
- Bằng chứng là file lớn: vân tay nhanh (cỡ, 8 MB đầu và cuối); đầu ra giao luôn dùng vân tay đầy đủ.
