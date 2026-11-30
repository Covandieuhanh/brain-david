// CHUYỂN ĐỘNG DÙNG CHUNG (khối 07 · học 09/11/2026 từ luật chuyển động của HyperFrames `references/motion.md` — học ý, tự viết lại,
// không cài HyperFrames: ghi nhớ video-app-kit). Mọi thành phần lấy easing / kiểu chữ hiện / thoát ở đây, để cả
// 4 loại video cùng một "tay nghề". Không đổi màu, font, bố cục — chỉ cách VÀO, ĐỨNG, RA.
//
// Luật (giá trị mặc định; cảnh nào cố ý làm khác thì ghi lý do trong scene-plan.md):
// 1. Easing theo VAI, không một kiểu cho mọi thứ: vào = đuôi dài (exp/quart out) · camera, đổi nền = inOut · ra / zoom xuyên = tăng tốc (in).
// 2. Vào chậm, ra gọn: ra ngắn hơn vào 40–50 %, một chuyển động liền (không trượt–dừng–đi).
// 3. Nối gối: phần sau bắt đầu khi phần trước xong 30–50 %. So le: chữ cái 1 khung · từ 60–120 ms · mục danh sách 40–80 ms.
// 4. Chữ đã vào là ĐỨNG YÊN (khối 07); chuyển động dời sang phần tử kế tiếp. Đổi kiểu vào trong một video, không phải lúc nào cũng mờ + trượt lên.
// 5. Giữ đủ đọc: 0,5 s + 0,3 s mỗi từ; câu cuối video ≥ 2 s. Thoát bằng mờ nhoè + tan 0,13–0,25 s.
// 6. Lò xo theo độ tắt dần ζ: 1 không nảy · 0,7–0,85 sang · 0,4–0,6 vui · < 0,3 hoạt hình. Vị trí/cỡ được nảy; độ mờ, màu thì không.
// 7. Dấu hiệu "máy làm" — tránh: thở/trôi/nhấp nháy lặp thay cho chuyển động; chữ còn trượt/phóng sau khi đã vào; mọi cảnh vào
//    giống nhau; mọi phần tử mờ dần + trượt lên.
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

// VÀO + RA của một khối: trả {opacity, filter, scale} cho style. hai khoá enter, exit tính bằng khung hình. variant: 'blur' (mờ nhoè → nét) · 'zoom' (hơi to → vừa).
export const enterExit = (frame, totalFrames, {enter = 9, exit = 5, blurAmount = 10, variant = 'blur'} = {}) => {
  const enterProgress = progress(frame, 0, enter), exitProgress = 1 - progress(frame, totalFrames - exit, exit, EASE.exit);
  const blur = blurAmount * (1 - enterProgress) + blurAmount * 0.8 * (1 - exitProgress);
  return {opacity: Math.min(enterProgress, exitProgress), filter: blur > 0.05 ? `blur(${blur.toFixed(2)}px)` : undefined,
    scale: variant === 'zoom' ? 1.04 - 0.04 * enterProgress : 1};
};

// CHỮ HIỆN TỪNG TỪ — ba kiểu, đổi kiểu giữa các cảnh để không lặp:
//  'blur'   từng từ: mờ 6 px → nét, trong suốt → rõ, 0,13 s, cách nhau ~0,067 s, không dịch chỗ
//  'ink'  từng từ: xám nhạt → màu chữ, cách nhau 0,07–0,1 s, không dịch chỗ
//  'line' cả dòng: mờ 8 px → nét trong 0,13–0,2 s
// wordStyle(frame, startFrame, i, fps, variant) → style cho từ thứ i (startFrame = khung hình bắt đầu của cả dòng).
export const wordStyle = (frame, startFrame, i, fps, variant = 'blur') => {
  if (variant === 'line') {
    const wordProgress = progress(frame, startFrame, toFrames(0.18, fps));
    return {opacity: wordProgress, filter: wordProgress < 1 ? `blur(${(8 * (1 - wordProgress)).toFixed(2)}px)` : undefined};
  }
  if (variant === 'ink') {
    const wordProgress = progress(frame, startFrame + i * toFrames(0.085, fps), toFrames(0.2, fps), EASE.enterSoft);
    return {opacity: 0.22 + 0.78 * wordProgress};
  }
  const wordProgress = progress(frame, startFrame + i * Math.max(1, toFrames(0.067, fps)), Math.max(2, toFrames(0.13, fps)));
  return {opacity: wordProgress, filter: wordProgress < 1 ? `blur(${(6 * (1 - wordProgress)).toFixed(2)}px)` : undefined};
};

// Chọn kiểu chữ hiện theo cảnh (cố định theo id → render lại vẫn ra một kiểu, nhưng các cảnh khác nhau thì khác kiểu).
const WORD_STYLES = ['blur', 'ink', 'line'];
export const pickWordStyle = (id = '', preferred) => preferred || WORD_STYLES[[...String(id)].reduce((hash, character) => (hash * 31 + character.charCodeAt(0)) >>> 0, 7) % WORD_STYLES.length];

// Thời gian đọc tối thiểu (giây) của một dòng chữ.
export const readingTime = (text = '') => 0.5 + 0.3 * String(text).trim().split(/\s+/).filter(Boolean).length;
