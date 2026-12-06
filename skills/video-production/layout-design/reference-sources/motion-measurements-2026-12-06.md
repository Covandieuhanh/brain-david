# Số đo chuyển động của bảy hình mẫu (06/12/2026)

Tệp này là căn cứ của bộ luật chuyển động ở đầu tệp `asset-library/motion.js`. Bảy kênh được chọn theo kết quả của chính video được đo (lượt xem so với trung vị của kênh), đo bằng cách tách khung ở 30 khung mỗi giây, bám hộp bao theo màu và so mốc hình hiện với mốc từng chữ trong phụ đề. Bản đo đầy đủ (bảng từng đoạn, ảnh minh chứng) nằm ở thư mục dự án `~/Documents/1-career/process-changes/video-motion-upgrade-2026-12-06/research/`, không đưa lên repo vì có ảnh trích từ video của người khác.

Quy ước độ lệch với lời nói: số âm là hình hiện trước chữ được nói, số dương là hình hiện sau.

## Bảng hình mẫu và kết quả

| Kênh | Video được đo | Kết quả lúc đo | Vì sao chọn |
|---|---|---|---|
| Mrwhosetheboss | "Mac vs Windows - It's not close in 2026!" (aJSK3HZlvnU) | 11,1 triệu lượt xem, khoảng 1,75 lần trung vị kênh | đồ hoạ so sánh sản phẩm gánh việc truyền ý suốt video |
| Mark Tilbury | "How To Manage Your Money Like The 1%" (QThz1B8SHmc) | 8,65 triệu lượt xem, khoảng 3 lần trung vị | giải thích khái niệm tài chính bằng nhiều dạng đồ hoạ |
| Cleo Abram | "The Sun Is Weirder Than You Think" (eNkxTjirY-Q) | 10,3 triệu lượt xem, khoảng 3 lần trung vị | đồ hoạ giải thích đặt lên cảnh: số liệu, mũi tên, bản đồ |
| Jeff Su | "AI Agents, Clearly Explained" (FwOTs4UxQS4) | 5,9 triệu lượt xem, khoảng 21 lần trung vị | thẻ chữ, sơ đồ dòng chảy, chiếu màn hình phần mềm: gần nhất với video giải pháp công nghệ cho doanh nghiệp |
| Humphrey Yang | "Every Dollar Milestone From $0 to $1M" (G4oiEpLPaRM) | 1,1 triệu lượt xem, khoảng 3 lần trung vị | thẻ con số, dòng thời gian, bảng số liệu |
| Duy Thẩm | "ĐÁNH GIÁ iPHONE 18 PRO MAX SAU 2 TUẦN SỬ DỤNG" (hw5MPxb51cU) | 500 nghìn lượt xem, khoảng 6 lần trung vị | hình mẫu tiếng Việt: nhãn chữ, ô so sánh con số |
| Mỗi ngày một AI (trang Facebook) | reel 1548312330440022, khung dọc | khoảng 333 nghìn lượt xem theo trang (công cụ tải ghi 102.599); trung vị trang không đo được khi không đăng nhập | hình mẫu khung dọc tiếng Việt cùng chủ đề công nghệ |

## Điều đo được, gom theo luật

| Luật trong `motion.js` | Số đo làm căn cứ |
|---|---|
| Hình hiện đặc trong 2 khung, không mờ dần | Mrwhosetheboss: nhãn hiện đủ trong 1–3 khung. Cleo Abram: nhãn hiện đặc ngay. Jeff Su: ô hiện đặc ngay. |
| Trượt ngắn 2–4 % cạnh ngắn trong khoảng 8 khung, chậm dần, không nảy | Mrwhosetheboss: trượt khoảng 2 % chiều cao trong 5–10 khung. Cleo Abram: 20–50 điểm ảnh trong 9–16 khung. Humphrey Yang: trượt 22 khung, không nảy (chậm hơn, không chọn). |
| Chỉ vật nhỏ mới nảy: từ 0,85, vượt khoảng 6 %, đứng yên sau 4 khung | Jeff Su: vượt 5–12 %, co về 3–6 khung. Mỗi ngày một AI: nảy 4–8 %, đứng yên sau khoảng 6 khung. Duy Thẩm: nảy khoảng 13 % (mức trên, không chọn). |
| Hình vào trước từ khoá 2 khung; lệch lời nói không quá 0,1 giây | Mrwhosetheboss: phần lớn lệch dưới 0,1 giây. Jeff Su và Cleo Abram: hình đi trước 0,1–0,6 giây. Mỗi ngày một AI: sau 0,03–0,22 giây. Mức chung chọn sát chữ nhất mà mắt vẫn kịp đọc. |
| Nét vẽ đi trước, con số đến sau; số chạy 12–15 khung | Cleo Abram: mũi tên đi trước chữ "100" 0,64 giây, nhãn "100X" hiện sau. Mỗi ngày một AI: số đếm 12 khung, đường nối vẽ 12 khung. |
| Danh sách so le 4 khung một dòng | Mrwhosetheboss: so le đều 4 khung. Jeff Su: 8 khung khi bay lên. |
| Ra nhanh hơn vào: 4–6 khung, không nhoè | Humphrey Yang: vào 22 khung, tắt 4–10 khung, đúng chữ cuối câu. Mrwhosetheboss: trượt ra 8 khung. |
| Chữ đã vào thì đứng yên | Ngoại lệ Mrwhosetheboss (chữ lớn dần chậm) không chọn vì David muốn bố cục rõ ràng, không rung. |
| Một hệ thẻ cho cả video: bo góc khoảng 3 % cạnh ngắn, bóng mềm lệch xuống, nền đặc, không phát sáng | Humphrey Yang: bo 2,5–3,75 % chiều cao. Mrwhosetheboss: 3,5–5,6 %. Jeff Su: một bộ thẻ cố định, bóng lệch 4–5 điểm ảnh. Viền phát sáng của Mrwhosetheboss không chọn. |
| Một dạng ý thì một kiểu hình, giữ suốt video | Mark Tilbury: con số là hộp màu, phân loại là cặp chữ, bằng chứng là tài liệu thật. Jeff Su: sơ đồ dựng theo đúng thứ tự câu nói. |

## Không học

- Nhoè chuyển động khi vào hoặc ra (Duy Thẩm, Mỗi ngày một AI, Mrwhosetheboss): David không thích hiệu ứng mờ (06/12/2026).
- Viền phát sáng và quét sáng chuyển cảnh (Mrwhosetheboss): trái với bộ nhận diện nền đặc, bóng mềm.
- Hình lớn dần liên tục sau khi đã đứng (Mrwhosetheboss): làm chữ rung khi đọc.
