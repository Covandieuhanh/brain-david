// CHUYỂN ĐỘNG DÙNG CHUNG (khối 07): mọi thành phần lấy easing, kiểu vào, kiểu ra và chữ hiện ở đây, để mọi loại video cùng một tay nghề.
// Không đổi màu, font, bố cục, chỉ cách VÀO, ĐỨNG, RA. Bộ quy tắc chuyển động viết lại ngày 06/12/2026 từ số đo bảy hình mẫu có kết quả
// (Mrwhosetheboss, Mark Tilbury, Cleo Abram, Jeff Su, Humphrey Yang, Duy Thẩm, trang Mỗi ngày một AI; số đo ở
// ../layout-design/reference-sources/motion-measurements-2026-12-06.md). David duyệt kế hoạch ngày 06/12/2026: không mờ dần, không mờ nhoè.
//
// Luật (giá trị mặc định; cảnh nào cố ý làm khác thì ghi lý do trong scene-plan.md):
// 1. Hiện đặc, không mờ dần: khối mới rõ hẳn trong 2 khung hình (Mrwhosetheboss, Cleo Abram, Jeff Su hiện đặc trong 1–3 khung), rồi tới chỗ
//    bằng trượt, phóng hoặc nét vẽ. Không dùng mờ nhoè, không dùng tan dần chậm (Mark Tilbury tan 0,6–0,87 giây là điều cần tránh).
// 2. Trượt ngắn, đuôi dài: quãng trượt khoảng 2–4 % cạnh ngắn của khung trong 8 khung hình, easing đuôi dài, không nảy (Mrwhosetheboss 5–10 khung,
//    Humphrey Yang 22 khung cho thẻ lớn từ mép gần nhất). Thẻ lớn được vào từ mép gần nhất trong tối đa 14 khung.
// 3. Nảy chỉ cho vật nhỏ (chip, số, chấm, dấu tích): phóng từ 0,85, vượt 6 % rồi đứng trong 4 khung (Jeff Su vượt 5–12 %, Duy Thẩm 13 %,
//    Mỗi ngày một AI 4–8 %). Thẻ lớn, chữ dài không nảy.
// 4. Khớp lời: hình chạm đích trong khoảng 0,1 giây quanh từ khoá (Humphrey Yang khoảng 0 giây, Mỗi ngày một AI 0,03–0,22 giây). Vì vậy khối bắt
//    đầu vào trước từ khoá 2 khung (LEAD_FRAMES) để rõ hẳn đúng lúc từ được nói.
// 5. Nét trước, số sau: đường nối, mũi tên, ngoặc vẽ xong trong khoảng 12 khung rồi nhãn hay con số mới hiện (Cleo Abram, Mỗi ngày một AI).
//    Số chạy dùng đuôi dài trong khoảng 12–15 khung, không chạy lâu hơn lời nói.
// 6. So le 4 khung giữa các mục của một danh sách (Mrwhosetheboss); chữ hiện từng từ cách nhau 2 khung.
// 7. Ra nhanh hơn vào: ra trong 4–6 khung, trượt ngắn về mép hoặc tắt tại chỗ (Humphrey Yang tắt tại chỗ 4 khung); không mờ nhoè khi ra.
// 8. Chữ đã vào là ĐỨNG YÊN; chuyển động dời sang phần tử kế tiếp. Không thở, trôi, nhấp nháy lặp.
// 9. Giữ đủ đọc: 0,5 giây cộng 0,3 giây mỗi từ; câu cuối video ít nhất 2 giây.
// 10. Hình học đi cùng chuyển động: thẻ bo góc khoảng 3 % cạnh ngắn (CARD_RADIUS_RATIO; Humphrey Yang 2,5–3,75 %), bóng mềm lệch xuống, không phát
//    sáng, không nền loang mờ dần (cardShadow). Nền cảnh toàn màn hình là màu đặc.
import {Easing, interpolate} from 'remotion';

export const EASE = {
  enter: Easing.out(Easing.exp),            // đến nơi: đuôi dài
  enterSoft: Easing.out(Easing.poly(4)),     // đến nơi, êm hơn (quart)
  camera: Easing.inOut(Easing.quad),      // zoom/đẩy khung, đổi màu nền
  exit: Easing.in(Easing.cubic),            // rời đi / zoom xuyên: tăng tốc
};

// giây → khung
export const toFrames = (seconds, fps) => Math.round(seconds * fps);

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
export const progress = (frame, startFrame, duration, easing = EASE.enter) => interpolate(frame, [startFrame, startFrame + Math.max(1, duration)], [0, 1], {...clamp, easing});

// Lò xo theo ζ (độ tắt dần) thay vì số damping trần: springConfig(0.8) → {damping, stiffness, mass} cho spring() của Remotion.
export const springConfig = (zeta = 0.8, stiffness = 140, mass = 0.7) => ({damping: 2 * zeta * Math.sqrt(stiffness * mass), stiffness, mass});

export const LEAD_FRAMES = 2;          // khối bắt đầu vào trước từ khoá 2 khung để rõ hẳn đúng lúc từ được nói (luật 4)
export const STAGGER_FRAMES = 4;       // so le giữa các mục của một danh sách (luật 6)
export const CARD_RADIUS_RATIO = 0.03; // bo góc thẻ theo cạnh ngắn của khung (luật 10)

// Độ rõ của khối hiện đặc: 0 trước khung bắt đầu, rõ hẳn sau 2 khung (luật 1).
export const solid = (frame, startFrame) => interpolate(frame, [startFrame - 1, startFrame + 1], [0, 1], clamp);

// VÀO của một khối: trả {opacity, transform}. kind: 'slide' (trượt ngắn theo hướng) · 'pop' (vật nhỏ, vượt 6 % rồi đứng) · 'grow' (phóng từ 0,94, không nảy).
// distance: quãng trượt tính bằng điểm ảnh; direction: 'up' | 'down' | 'left' | 'right' (hướng khối đi tới).
export const reveal = (frame, startFrame, {kind = 'slide', distance = 24, direction = 'up', duration = 8} = {}) => {
  const opacity = solid(frame, startFrame);
  if (kind === 'pop') {
    const grow = interpolate(frame, [startFrame, startFrame + 5], [0.85, 1.06], {...clamp, easing: EASE.enter});
    const settle = interpolate(frame, [startFrame + 5, startFrame + 9], [0, 1], {...clamp, easing: EASE.enterSoft});
    return {opacity, transform: `scale(${(grow + (1 - grow) * settle).toFixed(4)})`};
  }
  const travel = progress(frame, startFrame, duration);
  if (kind === 'grow') return {opacity, transform: `scale(${(0.94 + 0.06 * travel).toFixed(4)})`};
  const offset = (1 - travel) * distance, sign = direction === 'up' || direction === 'left' ? 1 : -1;
  return {opacity, transform: direction === 'left' || direction === 'right' ? `translateX(${(sign * offset).toFixed(2)}px)` : `translateY(${(sign * offset).toFixed(2)}px)`};
};

// RA của một khối: 1 trước lúc ra, về 0 trong exit khung, tăng tốc (luật 7). Nhân vào opacity của khối.
export const leave = (frame, totalFrames, exit = 5) => 1 - progress(frame, totalFrames - exit, exit, EASE.exit);

// Bóng mềm lệch xuống của thẻ, không phát sáng (luật 10). strength: hệ số độ đậm (độ đậm gốc ở khoá shadowOpacity của biến thể).
export const cardShadow = (shortSide, shadowRgb = '0,0,0', strength = 0.45) =>
  `0 ${Math.round(shortSide * 0.012)}px ${Math.round(shortSide * 0.035)}px rgba(${shadowRgb},${strength})`;

// VÀO + RA của cả một cảnh: trả {opacity, filter, scale}. Vào: hiện đặc trong 2 khung, khung hình lùi nhẹ từ 1,03 về 1 (variant 'zoom')
// hoặc đứng yên ('solid'); ra: tắt trong exit khung, không mờ nhoè. Khoá blurAmount giữ để mã cũ gọi không lỗi, không còn tác dụng.
export const enterExit = (frame, totalFrames, {exit = 5, variant = 'solid'} = {}) => ({
  opacity: Math.min(solid(frame, 0), leave(frame, totalFrames, exit)), filter: undefined,
  scale: variant === 'zoom' ? 1.03 - 0.03 * progress(frame, 0, 12, EASE.camera) : 1,
});

// CHỮ HIỆN TỪNG TỪ — ba kiểu, đổi kiểu giữa các cảnh để không lặp; cả ba đều hiện đặc, không mờ nhoè:
//  'rise' từng từ: rõ hẳn trong 2 khung, trượt lên 0,25 em trong 6 khung, cách nhau 2 khung (tên cũ 'blur' vẫn nhận, chạy như 'rise')
//  'ink'  từng từ: xám nhạt → màu chữ trong 0,15 giây, cách nhau 0,07 giây, không dịch chỗ (chữ đã nằm sẵn, chỉ đổi độ đậm)
//  'line' cả dòng: rõ hẳn trong 2 khung, trượt lên 0,3 em trong 6 khung
// wordStyle(frame, startFrame, i, fps, variant) → style cho từ thứ i (startFrame = khung hình bắt đầu của cả dòng).
export const wordStyle = (frame, startFrame, i, fps, variant = 'rise') => {
  if (variant === 'line') {
    const travel = progress(frame, startFrame, 6);
    return {opacity: solid(frame, startFrame), transform: `translateY(${(0.3 * (1 - travel)).toFixed(3)}em)`};
  }
  if (variant === 'ink') {
    const wordProgress = progress(frame, startFrame + i * Math.max(1, toFrames(0.07, fps)), Math.max(2, toFrames(0.15, fps)), EASE.enterSoft);
    return {opacity: 0.22 + 0.78 * wordProgress};
  }
  const wordStart = startFrame + i * 2, travel = progress(frame, wordStart, 6);
  return {opacity: solid(frame, wordStart), transform: `translateY(${(0.25 * (1 - travel)).toFixed(3)}em)`};
};

// Chọn kiểu chữ hiện theo cảnh (cố định theo id → render lại vẫn ra một kiểu, nhưng các cảnh khác nhau thì khác kiểu).
const WORD_STYLES = ['rise', 'ink', 'line'];
export const pickWordStyle = (id = '', preferred) => preferred || WORD_STYLES[[...String(id)].reduce((hash, character) => (hash * 31 + character.charCodeAt(0)) >>> 0, 7) % WORD_STYLES.length];

// Thời gian đọc tối thiểu (giây) của một dòng chữ.
export const readingTime = (text = '') => 0.5 + 0.3 * String(text).trim().split(/\s+/).filter(Boolean).length;
