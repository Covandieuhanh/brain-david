---
name: message-digest
description: Tổng hợp tin nhắn hằng ngày của David từ Zalo, Messenger, Telegram — đọc tin, không tự gửi tin; tách việc cần làm (vấn đề có kết quả xác nhận được) khỏi cập nhật trao đổi; việc im lặng quá 3 ngày chuyển sang "Có lẽ đã xong" để nhìn lại tuần hỏi lại; tự xử lý việc trong sổ nhớ, soạn sẵn câu trả lời để David tự gửi, không bao giờ gửi tin cho người khác; lưu trong sổ nhớ (~/Documents/2-personal/notebook-bot/messages/, không lên GitHub), tự đánh dấu xong việc cũ khi tin cho thấy rõ đã làm (cả trong task-list.md), tự ghi vào appointments.md hẹn David đã nhận lời trong tin (dời, huỷ cũng tự sửa), tự ghi điều mới của từng người / đối tác vào contacts.md (trùng điều David đã ghi thì chỉ đánh dấu trùng) và để tin sáng của bot Telegram Sổ nhớ đọc (không gửi tin riêng, trừ tin gấp); David trả lời bot để gộp người, đánh dấu xong, bỏ qua. Dùng khi lịch hằng ngày chạy, khi David nói "tổng hợp tin", "tổng hợp tin nhắn", "hôm nay ai nhắn gì", "/message-digest".
---

# Tổng hợp tin nhắn

**Mục tiêu:** mỗi sáng David biết ngay ai đang chờ mình, mình đã hứa gì, có hạn chót nào — không phải mở 3 ứng dụng; danh sách việc chỉ gồm vấn đề thật cần kết quả, việc nào thư ký tự làm được thì đã làm sẵn; và danh bạ từng người / đối tác tự cập nhật từ tin nhắn, David chỉ còn tự ghi điều không có trong tin (David chốt 14/11/2026, xác nhận hai lần cách phân việc và tự xử lý ngày 01/12/2026).

## Luật cứng

- **Thư ký chỉ đọc tin, không bao giờ gửi tin cho người khác. Việc cần trả lời người khác thì thư ký ghi phương án và câu soạn sẵn để David tự gửi.** Việc chỉ liên quan tới David trong sổ nhớ thì thư ký làm luôn (ghi lịch hẹn, bỏ lời mời đã qua ngày, chuẩn bị tài liệu người ta hỏi). Thư ký không gõ vào ô soạn tin, không bấm gửi, không thả cảm xúc, không gọi, không xoá, không rời nhóm.
- Không đăng nhập thay David. Trang đòi đăng nhập → ghi "⚠️ <nền tảng> cần David đăng nhập lại" ở dòng đầu tiên của tin gửi bot rồi làm tiếp nền tảng khác (bảng giải pháp chuẩn bị sẵn trong `automation/schedule/run-schedule-table.md`).
- Không chép số điện thoại, số tài khoản, địa chỉ nhà, mã OTP vào file hay tin Telegram.
- File chỉ ở `~/Documents/2-personal/notebook-bot/messages/` (gọi tắt `TN/`) và `~/Documents/2-personal/notebook-bot/contacts.md` (gọi tắt `DB`); cả hai là sổ nhớ, không lên GitHub, sao lưu Drive. Không đưa nội dung tin vào bộ não, ghi nhớ hay GitHub.
- Mở cuộc trò chuyện làm tin hiện "đã xem" → chỉ mở cuộc **có hoạt động mới kể từ lần trước và có thể có việc**; còn lại đọc dòng xem trước trong danh sách là đủ.

## Nguồn và cách đọc

| Nền tảng | Trình duyệt | Trang |
|---|---|---|
| Zalo | **Claude in Chrome** (Zalo Web không chạy trong trình duyệt Claude: thiếu kho lưu trữ bảo mật, tải lại liên tục) | chat.zalo.me |
| Messenger | **Claude in Chrome** (David đăng nhập trong Chrome 14/11) | www.messenger.com |
| Telegram | **Claude in Chrome** | web.telegram.org/a/ |

Cả ba qua Claude in Chrome (lịch mở phiên bằng `claude --chrome`, không cần trình duyệt riêng của app): `tabs_context_mcp`, dùng tab của trang đó nếu có, không có thì tạo tab mới. Zalo báo "đang mở ở tab khác" → bấm đúng nút "Kích hoạt" (không phải gửi tin). Chrome chưa kết nối → chờ 60 giây gọi lại `tabs_context_mcp`, tối đa 5 lần; vẫn chưa thì ghi cảnh báo và dòng `UNREADABLE-CHROME: <nền tảng>` (khác dòng `UNREADABLE: <nền tảng>` chỉ dành cho trang đòi đăng nhập, để máy canh không bảo David đăng nhập khi lỗi là Chrome). Máy canh bot đã chờ Chrome nối trước khi mở phiên lịch, và tự chạy lại khi bản đủ còn dòng đó. Cuối việc đóng các tab mình mở.

**Zalo** — `get_page_text` ra danh sách (tên · thời gian · dòng cuối). Mở cuộc: chụp màn hình nhỏ (`scale 0.5`) rồi `computer left_click` theo **toạ độ** dòng trong danh sách (bấm theo `ref` của `find` có lúc trúng chữ, không mở cuộc; cuộn danh sách bằng `scroll` khi cần) → đọc bằng `javascript_tool`:
`await new Promise(r=>setTimeout(r,2000)); (document.querySelector('article')?.innerText||'NO').replace(/\/-strong\n\/-heart\n:>\n:o\n:-\(\(\n:-h\n/g,'').slice(-1500)` (bỏ hàng nút cảm xúc; kết quả dài bị cắt thì giảm số). Cuộc dài: tìm `lastIndexOf('Hôm qua')` rồi cắt từ đó. Cách mở nhanh hơn, không cần chụp màn hình (đã chạy đạt 06/12/2026): trong `javascript_tool`, tìm phần tử `.conv-item` có chữ bắt đầu bằng tên cuộc (danh sách cuộn ảo: cuộn khung cuộn trong cùng chứa `.conv-item` mỗi lần 450 điểm ảnh tới khi thấy), `scrollIntoView`, rồi phát lần lượt các sự kiện `pointerdown`, `mousedown`, `pointerup`, `mouseup`, `click` vào phần tử ở giữa dòng (`document.elementFromPoint`); chờ 2,5 giây rồi đọc `article`. Kết quả `javascript_tool` dài quá khoảng 1.000 ký tự bị cắt: lưu chữ vào biến `window` rồi in từng đoạn 950 ký tự; đường dẫn có tham số bị chặn thì thay bằng `[link]` trước khi in. Trong khung có trích dẫn, tên đứng trên khối trích là **người bị trích**, lời ngay dưới là của người kia. Zalo Web không phân biệt tin của David trong chữ: đoán theo ngữ cảnh, dòng xem trước có "Bạn:" là của David.

**Messenger** — danh sách: `javascript_tool` → `[...document.querySelectorAll('[role=row]')].map(r=>r.innerText)`; đường dẫn từng cuộc: `[role=row] a[href]`. Mở cuộc: `navigate` tới `https://www.messenger.com` + href → chờ 3 giây → `get_page_text` (có sẵn "Tin nhắn do Bạn/Tên gửi lúc …").

**Telegram** — `get_page_text` ra danh sách; mã từng cuộc: `[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')+' '+a.innerText.split('\n')[0])`. Cuộc mở ra đứng ở chỗ đọc lần trước, danh sách tin cuộn ảo (chỉ ~20 tin trong trang): dùng **một** lệnh JS mở cuộc, cuộn xuống cuối tới khi có nhãn "Today", rồi cuộn ngược gom tin theo ngày tới khi gặp ngày trước mốc:
```js
const id='<mã>'; const a=document.querySelector(`a[href="#${id}"]`); a.dispatchEvent(new MouseEvent('mousedown',{bubbles:true})); a.click(); await new Promise(r=>setTimeout(r,2500));
const L=document.querySelector('.MessageList'); for(let i=0;i<20;i++){L.scrollTop=L.scrollHeight; await new Promise(r=>setTimeout(r,700)); if([...document.querySelectorAll('.MessageList .sticky-date')].some(d=>d.innerText==='Today')) break;}
const seen=new Map(); for(let i=0;i<15;i++){ document.querySelectorAll('.MessageList .message-date-group').forEach(g=>{const d=g.querySelector('.sticky-date')?.innerText; let who='?'; g.querySelectorAll('.Message').forEach(m=>{const n=m.querySelector('.message-title-name, .sender-title')?.innerText; if(n) who=n; const k=m.getAttribute('data-message-id')||m.id; if(!seen.has(k)) seen.set(k,{d,who:m.classList.contains('own')?'David':who,t:(m.querySelector('.text-content')?.innerText||'[ảnh]').replace(/\n/g,' ').slice(0,200)});});}); if([...seen.values()].some(v=>v.d==='<ngày trước mốc, vd Sunday>')) break; L.scrollTop=Math.max(0,L.scrollTop-500); await new Promise(r=>setTimeout(r,900)); }
[...seen.entries()].sort((x,y)=>parseInt(x[0].replace(/\D/g,''))-parseInt(y[0].replace(/\D/g,''))).filter(([k,v])=>v.d==='Yesterday'||v.d==='Today').map(([k,v])=>v.d[0]+' '+v.who+': '+v.t).join('\n')
```
Kết quả bị cắt thì in theo từng đoạn (`.slice(20)`…). `navigate` tới `#id` không mở được cuộc. Bỏ qua: bot của David (Trợ lý David, Sổ nhớ, BotFather, Hermes), Saved Messages, kênh sưu tầm (Tri thức huyền học, Câu chuyện hay, Học về …) trừ khi có người khác nhắn.

**Nhóm công ty** (David điều hành đội đối tác công nghệ Veltrix): dòng có đuôi `· công ty` trong mục "Ưu tiên" của `TN/notes.md` (tên nhóm chỉ ghi ở đó, không ghi vào skill hay GitHub). Có tin mới là **luôn mở đọc hết phần mới**, không lọc bằng dòng xem trước. Gom thành mục 🏢 riêng: việc giao (ai · việc · hạn), ai hứa gì, vấn đề / vướng, việc chờ David quyết. Câu nào nhắc David hoặc hỏi thẳng David thì đưa lên 🔴 Cần làm. Mục 🏢 không ghi vào `TN/` mà ghi ở **bộ não công ty**: `~/Documents/brain-veltrix/executive-management/work-log/YYYY-MM-DD.md` (chỉ bản tóm việc theo bảng 1b, không chép tin thô, số điện thoại, số tài khoản), rồi `bash ~/Documents/brain-veltrix/sync.sh`. Người trong nhóm công ty ghi vào `~/Documents/brain-veltrix/people/list.md` (cùng luật ghi danh bạ bước 6), không ghi vào `DB`. Tin gửi bot vẫn gồm dòng 🏢.

**Bỏ qua mọi nơi:** quảng cáo, trang tự trả lời, kênh thông báo, sticker/cuộc gọi không kèm chữ (chỉ ghi "gọi nhỡ" nếu người đó gọi ≥2 lần hoặc kèm lời trách).

## Quy trình

1. Đọc trước:
   - bản tổng hợp gần nhất trong `TN/` → mốc lần trước, việc còn tồn;
   - `TN/notes.md` → việc David đã báo xong/bỏ (không nhắc lại), cuộc bị bỏ qua, người ưu tiên;
   - các dòng `tên trên mạng` trong `~/Documents/2-personal/notebook-bot/contacts.md` → gộp mọi tên trên Zalo/Messenger/Telegram của cùng một người thành **một dòng, ghi tên trong sổ** (ví dụ "Minh Anh (Zalo + Telegram)"). Mục `## <người>` trong `contacts.md` cho thêm bối cảnh để xếp việc đúng; không chép chi tiết riêng tư từ đó vào bản tổng hợp.
2. Đọc danh sách 3 nền tảng, lọc cuộc có tin mới sau mốc đó (lần đầu: 24 giờ qua).
3. Mở các cuộc đã lọc, đọc phần mới.
4. **Dò việc cũ đã xong** — đối chiếu tin mới (bước 3) với hai nguồn việc đang mở: việc tồn của bản tổng hợp gần nhất, và các dòng `- [ ]` trong `~/Documents/2-personal/notebook-bot/task-list.md` (gọi tắt `DSV`) có nhắc người, nhóm hay khoản đang thấy trong tin (không chỉ dòng ghi "tin Zalo/Telegram/Messenger"). Xếp mỗi việc vào một mức:
   - **Rõ đã xong** — tin cho thấy chính việc đó đã làm: David đã trả lời / đã gửi đúng thứ được hỏi, buổi hẹn đã diễn ra, người kia xác nhận đã nhận tiền / đã nhận đồ, người kia báo việc đã xong. Việc ở `DSV` → đổi `[ ]` thành `[x]`, thêm cuối dòng `· xong <ngày tin> (máy thấy trong tin <nền tảng>: <bằng chứng ≤ 10 chữ>)`; mọi việc rõ xong → thêm dòng `- <ngày> · <việc> · xong (máy tự đánh dấu, từ tin <nền tảng>)` vào `notes.md` mục "Việc đã xử lý"; đưa vào mục "✅ Máy tự đánh dấu xong" của bản đủ và tin bot.
   - **Có dấu hiệu nhưng chưa chắc** — có tin liên quan nhưng không chứng minh xong (David hứa sẽ làm, chuyển khoản / gọi điện / gặp ngoài tin nhắn, chỉ xong một phần): không đổi `DSV`; thêm cuối dòng `· <ngày>: <diễn biến ≤ 1 câu> (tin <nền tảng>)` nếu có diễn biến mới; đưa vào mục "❓ Xong chưa?" kèm số để David trả lời bot.
   - **Không thấy gì / tin cho thấy chưa xong** — giữ nguyên; có diễn biến mới (dời hạn, người kia nhắc lại) thì thêm cuối dòng như mức trên.
   - **Im lặng:** việc quá 3 ngày không có tin mới và David không nhắc tới thì chuyển sang mục "Có lẽ đã xong", thôi nhắc hằng ngày. Việc liên quan tới tiền, nợ hoặc có hạn chót thì giữ ở việc cần làm tới khi có xác nhận. Việc trong "Có lẽ đã xong" chép sang bản sau cho tới khi David trả lời ở nhìn lại tuần; có tin mới về việc đó thì đưa lại vào việc cần làm.
   Không bao giờ đánh dấu `[-]` (bỏ) thay David, không xoá dòng. Việc ngoài tin nhắn (thói quen, mua đồ, quay video) không dò.
   **Lịch hẹn** (`~/Documents/2-personal/notebook-bot/appointments.md`, gọi tắt `LH`): chỉ ghi hẹn **David đã nhận lời trong tin** (David trả lời đồng ý, hai bên chốt ngày; giờ chưa chốt thì ghi "(chưa chốt giờ)"). Dòng `- YYYY-MM-DD HH:MM · việc · với ai / ở đâu · (từ tin <nền tảng>, máy ghi <ngày>)`, nối bằng `bash automation/notebook-bot/add-row.sh appointments.md "<dòng>"`. Grep `LH` theo ngày và tên người trước: đã có thì không ghi lại. Hẹn đã có mà tin cho thấy dời hay huỷ → sửa đúng dòng đó: thêm "(đã dời sang …)" hoặc "(đã huỷ)" ngay sau "· ", rồi ghi dòng mới nếu dời. **Lời mời David chưa trả lời** thì không ghi lịch, chỉ đưa vào "Việc David cần làm" (trả lời lời mời). Hẹn ghi mới / dời / huỷ đưa vào mục "📅 Lịch hẹn" của bản đủ và tin bot.
5. **Phân việc và tự xử lý:**
   - Việc cần làm là một vấn đề cần có kết quả xác nhận được; mỗi việc ghi kèm "Kết quả xác nhận việc đã hoàn thành: <kết quả>" (ví dụ: việc đóng hụi có kết quả xác nhận là người nhận báo đã nhận tiền). Tin không có kết quả để xác nhận (lời dặn, lời hỏi thăm, tin báo, câu hỏi xã giao) thì xếp vào mục "Cập nhật trao đổi", không tính là việc.
   - Mỗi việc cần làm ghi thêm một dòng: "Thư ký đã làm: <việc>" (đã ghi lịch, đã bỏ lời mời quá ngày, đã chuẩn bị tài liệu ở `TN/prepared/`) hoặc "Phương án cho anh: <việc>" kèm câu trả lời soạn sẵn, ngắn, theo giọng David, để David tự gửi. Việc không cần câu soạn sẵn (trả tiền, gặp) thì không ghi dòng này.
   - Lời mời đã qua ngày, David chưa trả lời: tự bỏ, chỉ nêu trong "Cập nhật trao đổi".
   - Báo lại các bên (hình mẫu Văn phòng Thư ký Nhà Trắng: quyết xong thì báo lại mọi bên): đọc `TN/notes.md` mục "Việc đã xử lý" và quyết định David ghi qua bot từ lần tổng hợp trước; quyết định nào có người đang chờ câu trả lời mà David chưa nhắn lại người đó (tin bước 3 không thấy) thì thêm một việc "Báo lại <người> về <quyết định>" kèm dòng "Phương án cho anh:" và câu báo lại soạn sẵn để David tự gửi.
   - Việc thư ký tự làm và việc David quyết theo bảng giao quyền `automation/notebook-bot/bot-rules/delegated-authority.md` (hình mẫu Tim Ferriss).
   Viết `TN/digest-YYYY-MM-DD.md` theo mẫu dưới. Việc tồn hôm trước chưa xong (không rõ xong ở bước 4 và không có trong `notes.md`) thì chép sang, ghi "(từ dd/mm)". Hai tên giống nhau rõ ràng mà chưa gộp (Hùng (2)54 / Hùng (2)) thì gộp và thêm dòng "❓ Gộp: … — sai thì nhắn bot" cuối tin.
6. **Ghi danh bạ** (`DB`) — mỗi người / đối tác có điều mới đáng nhớ (việc, hẹn, thoả thuận, con số đã chốt, hoàn cảnh, mong muốn, thay đổi công việc):
   - Ghi dưới `## <tên trong sổ>` (đã gộp ở bước 1), cuối mục, dạng `- YYYY-MM-DD · điều cần nhớ · (từ tin Zalo/Messenger/Telegram)`; ngày là ngày của tin. Một điều một dòng, ≤ 1 câu, nói rõ ai làm gì.
   - Người chưa có mục → tạo `## <tên hiển thị>` cuối file kèm dòng `- tên trên mạng · <Nền tảng>: <tên> · (máy ghi <ngày>, chờ David xác nhận)`. Tin trong nhóm → ghi cho người nói, không tạo mục cho nhóm.
   - **Chống trùng:** trước khi ghi, đọc mọi dòng của người đó. Cùng ý với dòng David tự ghi (dòng không có `(từ tin …)`) → **không ghi**, đưa vào mục "Trùng" của bản tổng hợp kèm ngày dòng cũ. Cùng ý với dòng máy đã ghi hôm trước → bỏ qua, không báo. Chỉ ghi điều mới hoặc đổi (hẹn dời, giá đổi → ghi dòng mới nói rõ "dời từ …").
   - Không ghi: lời chào, sticker, chuyện vặt, quảng cáo, cuộc trong mục "Bỏ qua" của `notes.md`, số điện thoại / số tài khoản / địa chỉ nhà / OTP / mật khẩu.
   - Chỉ thêm dòng; không sửa, không xoá dòng có sẵn.
7. **Không gửi tin riêng** (luật báo cáo kết quả hoặc vấn đề ở `automation/notebook-bot/README.md`): David đã đọc tin trong ứng dụng, nên thư ký không kể lại. Việc David phải tự làm (người chờ trả lời, tiền cần trả, quyết định cần đưa) ghi ở mục "Việc cần làm" của bản tổng hợp kèm dòng "Phương án cho anh:"; tin sáng của thư ký đọc mục đó. Việc thư ký tự làm xong chỉ ghi dòng "Thư ký đã làm:", không báo. Riêng tin gấp cần David làm ngay trong buổi sáng (hạn trong vài giờ) thì gửi một tin ngắn bằng `bash automation/notebook-bot/report.sh --send-only "<tin>"`.
8. Báo cuối phiên một dòng: số cuộc đã đọc, số việc, số việc máy tự đánh dấu xong / số việc hỏi, số dòng ghi danh bạ / số trùng, có tin gấp đã gửi hay không.

## Tiêu chí nghiệm thu

- Có `TN/digest-YYYY-MM-DD.md` của hôm nay theo đúng mẫu dưới, không còn dòng `UNREADABLE` (máy canh bot kiểm 90 phút sau khi mở phiên).
- Việc rõ đã xong được đánh dấu ở `task-list.md` và `notes.md` kèm bằng chứng; hẹn đã nhận lời có trong `appointments.md`; danh bạ chỉ thêm dòng mới, không trùng.
- Mỗi việc cần làm có dòng "Kết quả xác nhận việc đã hoàn thành"; tin không có kết quả xác nhận nằm ở "Cập nhật trao đổi"; việc im lặng quá 3 ngày (trừ tiền, nợ, hạn chót) nằm ở "Có lẽ đã xong"; việc cần trả lời người khác có câu soạn sẵn để David tự gửi, thư ký không gửi tin nào.
- Không gửi tin tổng hợp riêng; việc David phải tự làm có ở mục "Việc cần làm" kèm "Phương án cho anh:" để tin sáng đọc; dòng báo cuối phiên ghi đủ số liệu ở bước 8.

## Mẫu file

```
# Tổng hợp tin nhắn — dd/mm/yyyy
Nguồn · mốc từ … tới … · chỉ đọc.

## 1. Việc David cần làm
| # | Người | Nền tảng | Việc | Kết quả xác nhận việc đã hoàn thành | Gấp (Cao/Vừa/Thấp/Chờ) | Thư ký |
(cột Thư ký: "đã làm: …" hoặc "phương án cho anh: …" kèm câu soạn sẵn để David tự gửi; trống khi không cần)

## 1b. Công ty → ghi ở `brain-veltrix/executive-management/work-log/YYYY-MM-DD.md`, ở đây chỉ một dòng trỏ

## 1c. Việc cũ
### ✅ Máy tự đánh dấu xong
- <việc> — <bằng chứng> (<nền tảng>, dd/mm) · đã sửa task-list.md / notes.md
### ❓ Xong chưa?
- <số>. <việc> — <dấu hiệu>
### 💤 Có lẽ đã xong (im lặng quá 3 ngày, chờ nhìn lại tuần hỏi)
- <việc> — tin cuối dd/mm

## 1d. Lịch hẹn (ghi / dời / huỷ trong appointments.md)

## 2. Quyết định / thoả thuận mới
## 2b. Cập nhật trao đổi (biết là đủ, không phải việc)
## 3. Gia đình, đời thường
## 4. Bỏ qua được
## 5. Đã ghi danh bạ
- <Người>: <điều> (Zalo)
### Trùng với điều David đã ghi (không ghi lại)
- <Người>: <điều> — đã có dòng dd/mm
## Cảnh báo (đăng nhập hết hạn, không đọc được…)
UNREADABLE: <nền tảng>   ← chỉ khi trang đòi đăng nhập lại; máy canh bot thấy dòng này thì báo David đăng nhập lại ngay, một giờ sau tự chạy lại một lần
UNREADABLE-CHROME: <nền tảng>   ← chỉ khi Chrome chưa kết nối sau 5 lần thử; máy canh bot tự chạy lại một lần, không bảo David đăng nhập
```

Xếp "Gấp": có hạn chót gần hoặc người nhắn lại nhiều lần = Cao · đang chờ David trả lời = Vừa · David đang chờ người khác = Chờ.

## Mẫu phần tóm tắt trong bản tổng hợp

Phần này đứng đầu bản tổng hợp; tin sáng của thư ký đọc phần này rồi gửi David theo luật báo cáo kết quả hoặc vấn đề (bước "Không gửi tin riêng" ở trên), thư ký không gửi riêng.

```
📬 Tin nhắn dd/mm (Zalo · Messenger · Telegram)

🔴 Cần làm
1. <Người> (<nền tảng>): <việc, ≤1 dòng> · kết quả xác nhận việc đã hoàn thành: <kết quả>
   Thư ký đã làm: <việc> · hoặc · Phương án cho anh: <việc> — câu soạn sẵn để anh tự gửi: "<câu trả lời>"
…
⏳ Đang chờ người khác: <Người>: <việc>; …
✅ Máy tự đánh dấu xong: <số>. <việc> (<bằng chứng>); … — nhầm thì nhắn "<số> chưa xong"
❓ Xong chưa: <số>. <việc>; …
🏢 Công ty: Giao: <ai · việc · hạn>; … · Hứa: … · Vướng: … · Chờ anh quyết: <số>. <việc>
📅 Lịch hẹn: ghi mới <ngày giờ · với ai>; dời / huỷ …
🤝 Thoả thuận mới: …
💬 Cập nhật trao đổi: <Người>: <tin, ≤1 dòng>; …
💤 Có lẽ đã xong: <n> việc im lặng quá 3 ngày, nhìn lại tuần sẽ hỏi anh
🏠 Đời thường: …
📇 Danh bạ: ghi <n> điều cho <Người A>, <Người B>… · trùng điều anh đã ghi: <Người>: <điều> (dd/mm); …
⚠️ <cảnh báo nếu có>

Bản đủ: messages/digest-YYYY-MM-DD.md
Trả lời bot: "1 xong" · "2, 4, 9 xong" · "3 chưa xong" · "A và B là một người" · "bỏ qua X" · "thêm 2 vào việc cần làm" · "danh bạ A ghi sai: …"
```

Số thứ tự đánh liên tục trong cả tin (Cần làm 1–n, Đang chờ tiếp n+1…, rồi ✅ và ❓) để David trả lời theo số.

Không có gì mới → bản tổng hợp ghi một dòng "📬 dd/mm: không có tin mới cần xử lý."
