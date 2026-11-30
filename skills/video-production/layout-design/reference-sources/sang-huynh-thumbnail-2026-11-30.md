---
description: "Phiếu học ảnh bìa video ngắn và thumbnail video dài của kênh Sang Huỳnh (30/11/2026): hình thật sạch, một hộp tối bo góc gồm dòng dẫn nhỏ chữ thường và dòng chính chữ hẹp đậm in hoa màu nhấn, không viền chữ đen dày."
---

# Phiếu học thumbnail của Sang Huỳnh (30/11/2026)

> Yêu cầu của David 30/11/2026: *"học phong cách thumnail của các video short của sang huỳnh đi nhé, tôi thấy phong cách đó khá đẹp … chứ thumnail cũ tôi thấy quá xấu, nên bỏ đi"*.
> Trạng thái: **đã thành quy trình** sau khi David xác nhận hai lần (30/11/2026): khối 14 (`../../modules/14-thumbnail/README.md`) và tiêu chuẩn đóng gói (`../../modules/15-publishing/packaging-standard.md`).

## 1. Nguồn

- Kênh "Dân Code Dùng AI" của Sang Huỳnh (`@sanghuynh_ai`). Đo ngày 30/11/2026 bằng yt-dlp.
- 19 ảnh bìa video ngắn (1080×1920). Video ngắn có lượt xem cao nhất: `vHxfkxVieuE` và `xa6sMktmNuc` khoảng 1.100 lượt, `gXu8ZHZqaAU` khoảng 1.000 lượt.
- 8 thumbnail video dài (1280×720). Cao nhất: `iaiodptz0cY` khoảng 51 nghìn lượt, `e5zQ6mvGQoE` khoảng 23 nghìn lượt, `zmnjXAlCPEU` khoảng 13 nghìn lượt.
- Ảnh tải về chỉ để xem, đã nằm ở thư mục tạm của phiên, không đưa lên repo.

## 2. Ảnh bìa video ngắn: điều David thích

Ba kiểu lặp lại, cùng một ngôn ngữ:

| Kiểu | Bố cục | Chữ |
|---|---|---|
| Hộp tiêu đề trên đầu | mặt người to, ánh sáng tự nhiên, hộp tối bo góc nằm phía trên đầu | dòng dẫn nhỏ chữ thường màu trắng ("vì sao lại chọn") → dòng chính chữ hẹp đậm in hoa có màu ("CAPCUT?", "LÀM LẠI CẢ VIDEO") |
| Màn tối có nhãn | nền tối gần đen, hình minh hoạ nhỏ phía trên, chữ ở khoảng 60–65 % chiều cao | nhãn rất nhỏ in hoa giãn chữ màu nhấn ("SKILL =") → chữ hẹp đậm in hoa màu trắng ("BỘ HƯỚNG DẪN") → phụ đề có một từ màu nhấn |
| Nhãn vàng nghiêng | mặt người ở giữa, câu hỏi nhỏ trên, nhãn vàng chữ đỏ nghiêng ("4 MẸO NÀY") | kiểu này ồn hơn, ít dùng |

Điểm chung làm nên vẻ đẹp:
1. **Hình thật sạch:** không viền chữ đen dày, không bóng gắt, không làm bão hoà màu quá tay; mặt người giữ ánh sáng thật.
2. **Một hộp chữ duy nhất:** hộp tối hơi trong, bo góc mềm, viền mảnh rất mờ; chữ nằm gọn trong hộp nên đọc được trên mọi nền.
3. **Hai tầng chữ khác hẳn nhau:** dòng dẫn nhỏ chữ thường (font chữ thường) dẫn vào dòng chính to chữ hẹp đậm in hoa; chỉ dòng chính có màu.
4. **Ít chữ:** dòng chính hai đến bốn chữ; dòng dẫn là nửa câu mở vòng tò mò.
5. **Không logo nền tảng, không mũi tên, không biểu tượng thừa** ở kiểu hộp tiêu đề.

## 3. Thumbnail video dài (tư liệu, David không yêu cầu học)

Mặt người cắt nền có viền sáng, chữ rất to trắng và cam có viền, logo ứng dụng, mũi tên, chỉ tay, nền tối có ánh cam. Kiểu này gần với thumbnail cũ của kho (David chê) nên **không lấy**.

## 4. Viết lại theo bộ nhận diện chung cho khung ngang 1280×720

Bộ nhận diện chung ở `../../asset-library/shared-identity.md` mục 0 (màu, font lấy từ Sang Huỳnh), nên kiểu hộp tiêu đề khớp sẵn:

| Thành phần | Giá trị |
|---|---|
| Hình | khung của chính video, mặt có cảm xúc; phóng khoảng 1,2 lần lấy gốc ở mép trái để mặt dồn sang phải, chừa nửa trái cho hộp |
| Lớp tối | dải tối nhẹ từ mép có chữ (độ đậm khoảng 0,55 ở mép, hết ở khoảng 60 % bề ngang) |
| Hộp | nền `COLORS.background` #111111 độ đục 0,86, viền 2 px `COLORS.line`, bo góc 22 px, bóng mềm, cách mép 40 px, nằm trong một phần ba phía trên (bài kiểm năm mươi phần trăm, học từ Aprilynne Alter) |
| Dòng dẫn | Be Vietnam Pro 600, khoảng 38 px, màu chữ chính, chữ thường, nửa câu mở vòng tò mò (phần đóng gói, chỉ nói điều có trong video) |
| Dòng chính | Barlow Condensed 800, khoảng 116 px, in hoa, màu nhấn `C.accent`, một dòng, tối đa năm chữ, phần đóng gói chỉ nói điều có trong video |
| Không có | viền chữ đen, dấu "DAVID" góc trên, gạch cam, logo |

Mẫu thử đầu tiên: video HDBank "Tập đoàn lớn tập trung vào AI" (30/11/2026), ba phương án khác ý tưởng ("tập trung rất mạnh vào / CÔNG NGHỆ AI", "vừa đam mê mà lại / VỪA ĐANG LÀM", "ngay cả những cái / TẬP ĐOÀN LỚN"); ảnh so sánh nằm trong thư mục kiểm của dự án đó, không lên repo. Sau luật thumbnail sáng tạo (David xác nhận hai lần 30/11/2026), kiểu hộp tối chỉ là một lựa chọn bố cục; video HDBank được làm lại thành "HỌ ĐÃ CHỌN AI" và "CÒN MÌNH THÌ SAO?" (khối 14).

## 5. Nguyên tắc đi kèm

Kiến thức về tâm lý nhấp, số chữ, một nhân vật chính và cách đi cùng tiêu đề học từ lời giảng của kênh Aprilynne Alter: `aprilynne-alter-youtube-lessons-2026-11-30.md`.
