// TOKEN NHẬN DIỆN DAVID — một nguồn cho mọi khung dựng (1 video, podcast, ghép, highlight). theme.js (remotion) và brand.js (ghép)
// đọc lại từ đây. Đổi màu/font của kênh → sửa ở đây (khối 10).
import {Easing, interpolate} from 'remotion';
// MỘT BỘ NHẬN DIỆN CHO CẢ KHO: mọi hiệu ứng, cảnh vẽ và thành phần cố định vẽ theo bộ nhận diện lấy từ hình mẫu Sang Huỳnh
// (shared-identity.md mục 0; số đo ở layout-design/reference-sources/sang-huynh-claude-graphics-2026-11-07.md mục "Giao diện đo").
// Học từ hình mẫu khác chỉ lấy bố cục, thứ tự hiện, chuyển động, nhịp; màu, font, nét, bo góc, bóng, nền luôn lấy ở đây.
// Ba biến thể của cùng một bộ (Sang Huỳnh dùng cả ba): `kenh` tối (thẻ đè lên video, màn chương, cảnh toàn màn hình tối) ·
// `sang-huynh-sang` giấy sáng (màn đồ hoạ toàn màn hình) · `sang-huynh-the` thẻ trắng đè lên video.
// *Rgb: bộ ba số để ghép độ trong `rgba(${C.xRgb}, a)` — accentRgb màu nhấn · sangRgb mặt / viền mờ (trắng trên nền tối, nâu đen trên nền sáng)
// · bongRgb bóng đổ · theRgb nền thẻ đặt đè lên video. tot / xau: màu nghĩa "nên" / "tránh" (dấu tích, dấu gạch, phụ đề + / -).
export const C = {
  bg: '#111111', card: '#30302D', nen: '#1A1A18', line: 'rgba(255,255,255,0.08)', text: '#F4F2EE', muted: '#B0B0AB', dim: '#55534F',
  accent: '#E79377', accentSoft: 'rgba(231,147,119,0.16)', accentRgb: '231,147,119', accentSau: '#B5604A', sangRgb: '255,255,255', bongRgb: '0,0,0',
  theRgb: '46,46,43', trenNhan: '#120C09', khungNguoi: '#F4F2EE', tot: '#6FBF8E', xau: '#E5675A', chip: '#201D1A', giay: false, bongDo: 0.45,
  head: '"Barlow Condensed", sans-serif', body: '"Be Vietnam Pro", sans-serif', hoa: 'uppercase',
};
// head / body / hoa: font chữ to (cô đặc đậm), font chữ thường, kiểu chữ hoa. bongDo: độ đậm bóng thẻ.
// giay: true = nền giấy Sang Huỳnh (sáng giữa, tối dần ra mép, lưới chấm rất mờ). accentSau: màu nhấn đậm cho dải chuyển màu.
export const GIAO_DIEN = {
  kenh: {...C},
  'sang-huynh-sang': {   // màn đồ hoạ: nền giấy #EEEBE8 → #E5E1DB, thẻ trắng bóng mềm, chữ đen than, chip đen, dấu tích xanh
    bg: '#ECE9E5', card: '#FFFFFF', nen: '#E5E1DB', line: 'rgba(30,24,20,0.10)', text: '#1C1B1A', muted: '#6E6A66', dim: '#BDB7B0',
    accent: '#B5604A', accentSoft: 'rgba(181,96,74,0.13)', accentRgb: '181,96,74', accentSau: '#8E4634', sangRgb: '30,24,20', bongRgb: '70,50,35',
    theRgb: '255,255,255', trenNhan: '#FFFFFF', khungNguoi: '#FFFFFF', tot: '#49725D', xau: '#B5483A', giay: true, bongDo: 0.16},
  'sang-huynh-the': {   // thẻ trắng đè lên video: thẻ #FFFFFF bóng mềm, chữ đen than, nhãn nhỏ in hoa màu nhấn, viên thuốc trắng chấm nhấn
    bg: '#ECE9E5', card: '#FFFFFF', nen: '#F3F1EE', line: 'rgba(30,24,20,0.10)', text: '#1C1B1A', muted: '#6E6A66', dim: '#BDB7B0',
    accent: '#B5604A', accentSoft: 'rgba(181,96,74,0.12)', accentRgb: '181,96,74', accentSau: '#8E4634', sangRgb: '30,24,20', bongRgb: '40,28,18',
    theRgb: '255,255,255', trenNhan: '#FFFFFF', khungNguoi: '#FFFFFF', tot: '#49725D', xau: '#B5483A', bongDo: 0.22},
};
// Biến thể của từng loại cảnh (loại · kiểu → biến thể). Loại không có trong bảng dùng `kenh`. `props.giao_dien` chỉ nhận ba tên ở trên.
export const MAU_CUA = {'bocuc:person-box': 'sang-huynh-sang', 'bocuc:side-card': 'sang-huynh-the', 'bocuc:contents': 'sang-huynh-sang',
  'bocuc:progress': 'sang-huynh-sang', 'phong:hat': 'sang-huynh-sang'};
// HEAD / BODY là liên kết sống: apDungGiaoDien (theme.js) gọi datChu khi đổi giao diện, mọi thành phần import HEAD đọc đúng font của cảnh.
export let HEAD = C.head;
export let BODY = C.body;
export const datChu = (t) => { HEAD = t.head; BODY = t.body; };
export const ease = (f, a, b, o0 = 0, o1 = 1, e = Easing.out(Easing.cubic)) =>
  interpolate(f, [a, b], [o0, o1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
