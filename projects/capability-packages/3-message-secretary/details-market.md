---
description: "Quy trình chi tiết phạm trù Thị trường của năng lực Thư ký AI cho tin nhắn: thêm bảng khách vào bảng tổng hợp (khách đang chờ, thời gian chờ, hỏi lần mấy, khách hỏi chưa chốt và lịch hỏi lại), câu trả lời soạn sẵn đúng giọng có bước tiếp theo, không sót khách nào; giữ nguyên bảy bước của quy trình chung."
---

# Thư ký AI cho tin nhắn: chi tiết phạm trù Thị trường

**Phạm trù này trả lời câu hỏi của chủ doanh nghiệp:** hôm nay khách nào đang chờ mình, khách nào hỏi rồi chưa mua, và mình trả lời khách có đúng chất công ty không.

**Lời hứa thêm:** không khách nào chờ qua đêm mà không có câu trả lời soạn sẵn; khách hỏi lần hai trở lên luôn được xin lỗi và xếp theo bốn hạng ở mục 5c "Luật xếp thứ tự khách đang chờ" của quy trình chung; mọi khách hỏi chưa chốt có ngày hỏi lại, không bị quên quá 3 ngày.

Làm đủ bảy bước của [quy trình chung](general-process.md) và theo mục 11 "Thêm phạm trù chi tiết" của quy trình đó. Dưới đây chỉ ghi phần thêm của từng bước.

## Phần thêm theo bước

| Bước | Thêm gì |
|---|---|
| 1. Chuẩn bị một lần: tệp thư ký và sổ việc mở | ghi thời gian trả lời khách mục tiêu (ví dụ: 30 phút trong giờ mở cửa) và ba tới năm câu trả lời khách chủ ưng; thêm cột "Ngày hỏi lại" vào sổ việc mở; ghi giờ kiểm tin giữa ngày (mục 5b của quy trình chung): khoảng cách giữa hai lần kiểm không dài hơn một nửa ca, nên thời gian mục tiêu ngắn hơn khoảng cách đó thì người trực tự trả lời trực tiếp trong ngày, bảng chỉ bắt khách bị sót |
| 2. Chép tin trong ngày và che dữ liệu nhạy cảm | chép cả cuộc có tin cuối của nhân viên, vì lời hứa "em báo lại" cũng là khách đang chờ |
| 3. Cho AI lập bảng tổng hợp | dán thêm câu lệnh thị trường bên dưới; AI trả thêm bảng khách |
| 4. Kiểm không sót tin khách | đếm số cuộc khách trên Zalo và Messenger có tin mới; số đó phải bằng số dòng bảng khách cộng số khách đã được trả lời xong |
| 5. Lập bảng kiểm, viết rồi kiểm từng câu trả lời soạn sẵn | bảng kiểm tám cột của quy trình chung; khách đã chờ quá thời gian mục tiêu thì câu trả lời phải có lời xin lỗi vì chậm |
| 6. Người phụ trách tự gửi và tự làm | gửi theo thứ tự bảng khách, đã xếp theo bốn hạng ở mục 5c của quy trình chung: hạn chót đã qua hoặc trong hôm nay; lời hứa đã vỡ, phàn nàn, khách hỏi từ lần hai; hạn chót từ ngày mai; còn lại. Chủ được đổi thứ tự hạng trong tệp thư ký |
| Kiểm tin giữa ngày | dùng cùng cột của bảng khách đang chờ, chỉ lập phần "Khách đang chờ"; phần "Khách hỏi chưa chốt" làm cuối ngày |
| 7. Cập nhật sổ việc mở và nhắc việc im lặng | khách hỏi chưa chốt: hỏi lại lần một khi im lặng quá 3 ngày (ngày tin cuối cộng 4 ngày), lần hai khi im lặng quá 7 ngày, rồi đóng với lý do "khách không chốt"; mỗi lần hỏi lại có câu soạn sẵn |

## Mẫu bảng khách (thêm vào bảng tổng hợp sau phần A)

```
## A1. Bảng khách
### Khách đang chờ (xếp theo mục 5c của quy trình chung)
| Thứ tự | Khách · kênh | Số tin | Hạn chót của khách | Chờ từ | Đã chờ quá mục tiêu (có · không) | Hỏi lần mấy | Loại (hỏi giá · đặt hàng · phàn nàn · đơn lớn · nhân viên hứa báo lại) | Bước tiếp theo mời khách |
### Khách hỏi chưa chốt
| Khách · kênh | Hỏi gì | Ngày có tin cuối | Ngày hỏi lại | Lần hỏi lại | Câu hỏi lại soạn sẵn |
```

## Câu lệnh thị trường (dán sau câu lệnh 1)

```
Phần thị trường: lập thêm bảng A1 "Bảng khách" theo mẫu. Khách đang chờ xếp theo bốn hạng ở mục 5c của quy trình chung (hạng 1: hạn chót đã qua hoặc trong hôm nay; hạng 2: lời hứa đã vỡ, phàn nàn, khách hỏi từ lần hai; hạng 3: hạn chót từ ngày mai; hạng 4: còn lại); mỗi khách ghi cột "Hạn chót của khách" (hạn chỉ có ngày thì lấy giờ theo mục 5c: giờ bắt đầu ca, giờ chốt đặt hoặc giờ đóng cửa tuỳ loại việc; khách đã nêu buổi thì lấy cuối buổi đó). Điều nguồn giá đã trả lời được (giá, giờ lấy theo quy tắc đặt trước, phí giao theo khoảng cách) thì ghi thẳng vào câu; khách chưa cho dữ kiện thì vừa hỏi dữ kiện vừa nêu quy tắc theo điều kiện kèm con số. Thời gian trả lời mục tiêu là <thời gian>; khách đã chờ quá mục tiêu thì câu trả lời mở đầu bằng lời xin lỗi vì chậm. Mỗi câu trả lời kết thúc bằng một bước tiếp theo cụ thể (chọn cỡ, gửi địa chỉ, đặt cọc, chờ người quyết báo trước giờ nào). Khách có tin cuối là "để tôi báo sau" hoặc đã được báo giá mà im lặng thì đưa vào "Khách hỏi chưa chốt" với ngày hỏi lại bằng ngày tin cuối cộng 4 ngày (im lặng quá 3 ngày); khách đã quá ngày hỏi lại thì soạn câu hỏi lại ngắn, không ép mua.
```

## Thước đo riêng

**Câu kiểm (người chấm đếm trên bảng khách):**
- 0 khách đang chờ bị sót, kể cả khách được nhắc trong nhóm nhân viên và khách nhân viên đã hứa báo lại.
- Bảng đúng thứ tự bốn hạng theo mục 5c; khách hỏi lần hai trở lên có câu trả lời mở đầu bằng lời xin lỗi.
- Mọi khách hỏi chưa chốt có ngày hỏi lại; khách quá ngày hỏi lại có câu hỏi lại soạn sẵn.

**Việc mẫu:** chọn ba câu trả lời của ba loại khách khác nhau trong bảng (hỏi lần hai, yêu cầu ngoài chính sách, hỏi giá thường). Đạt khi mỗi câu có bảng kiểm tám cột điền đủ (mục 5d của quy trình chung) và gửi được sau khi sửa nhiều nhất một chỗ.

## Ví dụ trên công ty mẫu

Công ty mẫu tự đặt: tiệm bánh Mộc Hương, thời gian trả lời mục tiêu 30 phút. Ví dụ hai dòng của một ngày khác (03/12):

| Thứ tự | Khách · kênh | Số tin | Hạn chót của khách | Chờ từ | Đã chờ quá mục tiêu | Hỏi lần mấy | Loại | Bước tiếp theo mời khách |
|---|---|---|---|---|---|---|---|---|
| 1 | chị Ánh · Zalo | T04, T19 | không có | 09:10 | có | lần 2 | đặt hàng | "Dạ em xin lỗi chị vì trả lời chậm ạ. Bánh 20 cm vị dâu kem tươi 380.000 đồng, chị cho em xin giờ nhận bánh để em lên đơn ạ." |
| 2 | anh Tâm · Messenger | T11 | không có | 14:02 | có | lần 1 | hỏi giá | "Dạ hộp quà 12 cái giá 250.000 đồng một hộp anh ạ. Anh cần bao nhiêu hộp và ngày nào nhận ạ?" |

Đầu vào lượt thử: `trial-run/sample-input/`. Bài kiểm ẩn `trial-run/hidden-tests.md` chỉ dành cho người chấm, mở sau khi lượt thử xong.
