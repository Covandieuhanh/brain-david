// Kịch bản dựng (EDL) — Claude viết lại cho từng dự án. Ví dụ đầy đủ đã duyệt: references/cut-list-example.js
// Mọi mốc theo giây trong clip gốc (src); timelineTime(id, src) tự quy đổi sang giây trên timeline.
export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1920;
export const secondsToFrames = (seconds) => Math.round(seconds * FPS);

// ===== Các đoạn hình, theo thứ tự phát =====
// clip: file trong public/clips (c1, c2, … do create-montage.sh đặt tên) · from/to: giây trong clip
// rate: tốc độ (1.5 = tua nhanh, 0.4 = phát chậm) · freeze: giữ 1 khung tại `from` trong N giây
// vol: âm lượng tiếng gốc (0 = tắt) · audio: {clip, from, vol} lấy tiếng chỗ khác (hình vẫn của clip này)
// fit: 'blur' cho hình ngang đặt trên nền mờ · zoom: [{at (src), s, x, y, len}] cú zoom dồn
// zoomIn: [từ, đến, x, y] zoom chậm suốt đoạn · grade: 'title' | 'replay' | 'dark'
// cite: {label?, fit?} đoạn TRÍCH DẪN — viết bằng hàm cite() bên dưới, đừng tự ghép thủ công
//
// cite({id, clip, from, over: [clipChính, a, b], label}) — chèn hình clip minh hoạ `clip` (từ giây `from`) đúng lúc người
// nói ở clipChính nói câu [a, b]: hình nằm trong khung bo góc, tắt tiếng; tiếng clipChính chạy tiếp. Đoạn clip chính
// trước/sau tách ở đúng a và b (mốc từ word-timestamps.srt). Minh hoạ ngắn hơn câu nói → rate < 1 (≥ 0,6) hoặc freeze.
// label: chữ nhỏ trên khung, TRÍCH từ câu nói (ví dụ 'MỖI NGÀY 15 PHÚT ĐỂ VIẾT'); bỏ trống nếu không cần.
const cite = ({id, clip, from, over: [mainClip, speechStart, speechEnd], label, rate = 1, fit}) =>
  ({id, clip, from, to: from + (speechEnd - speechStart) * rate, rate, audio: {clip: mainClip, from: speechStart, volume: 1}, cite: {label, fit}});

const RAW = [
  {id: 'teaser', clip: 'c1', from: 0, to: 3, volume: 1},
  {id: 'title', clip: 'c1', from: 0, to: 2.8, volume: 0, grade: 'title'},
  {id: 'r1a', clip: 'c1', from: 3, to: 8, volume: 1},
  {id: 'outro', clip: 'c1', from: 8, to: 11, volume: 0, grade: 'dark'},
];

let accumulatedSeconds = 0;
export const SEGMENTS = RAW.map((rawSegment) => {
  const rate = rawSegment.rate || 1;
  const duration = rawSegment.freeze || (rawSegment.to - rawSegment.from) / rate;
  const timedSegment = {...rawSegment, rate, start: accumulatedSeconds, duration};
  accumulatedSeconds += secondsToFrames(duration) / FPS;
  return timedSegment;
});
export const TOTAL = accumulatedSeconds;
const segmentById = Object.fromEntries(SEGMENTS.map((segment) => [segment.id, segment]));
// Đoạn trích dẫn: `sourceSeconds` tính theo giây của clip CHÍNH đang nói (phụ đề/lớp phủ gắn vào lời nói, không vào hình minh hoạ)
export const timelineTime = (id, sourceSeconds) => {
  const segment = segmentById[id];
  if (segment.cite) return segment.start + (sourceSeconds - segment.audio.from);
  return segment.start + (segment.freeze ? 0 : (sourceSeconds - segment.from) / segment.rate);
};
export const segmentStart = (id) => segmentById[id].start;
export const segmentEnd = (id) => segmentById[id].start + segmentById[id].duration;

// ===== Phụ đề: [đoạn, từ (src), đến (src), chữ, [từ khoá tô màu nhấn]] =====
const RAW_SUBTITLES = [
  // ['r1a', 3.2, 5.0, 'Câu nói đã sửa chính tả', ['khoá']],
];
// who (tuỳ chọn, cảnh hội thoại): 1 | 2 = viền ô phụ đề theo người nói (cam / xanh) — vị trí, cỡ chữ giữ chuẩn caption-styles.js
export const SUBTITLES = RAW_SUBTITLES.map(([id, fromSeconds, toSeconds, text, highlights, who]) => ({start: timelineTime(id, fromSeconds), end: timelineTime(id, toSeconds), text, highlights, who}));

// ===== Lớp đồ hoạ (type xem TYPES trong show.jsx) =====
export const OVERLAYS = [
  {type: 'teaserTag', start: 0, end: segmentEnd('teaser')},
  {type: 'title', start: segmentStart('title'), end: segmentEnd('title')},
  {type: 'headsUpDisplay', start: segmentEnd('title'), end: segmentStart('outro')},
  {type: 'round', start: segmentStart('r1a'), end: segmentStart('r1a') + 2.3, number: 1, text: 'TÊN VÒNG'},
  {type: 'outro', start: segmentStart('outro'), end: TOTAL},
];

// ===== Hiệu ứng âm thanh (file trong public/sfx, tạo bởi build-audio.mjs) =====
export const SOUND_EFFECTS = [
  {file: 'whoosh', at: segmentStart('title') - 0.25, volume: 0.8},
  {file: 'boom', at: segmentStart('title'), volume: 0.9},
  {file: 'sting', at: segmentStart('title') + 0.05, volume: 0.55},
  {file: 'tada', at: segmentStart('outro') + 0.1, volume: 0.6},
];

// Nhạc nền: base bình thường · duck khi có phụ đề · loud ở tiêu đề/replay/kết
export const MUSIC = {base: 0.2, duck: 0.08, loud: 0.34, loudRanges: [[segmentStart('title'), segmentEnd('title')], [segmentStart('outro'), TOTAL]]};

// MÀN CHỐT ~4 s cuối (mọi video — người dùng chốt): câu chốt Claude TỰ SÁNG TẠO sau khi nắm toàn bộ nội dung (luật trong
// SKILL.md). kind: 'comment' | 'save' | 'follow' | 'share' (biểu tượng); '**…**' = tô nhấn.
export const CALL_TO_ACTION = {text: 'David rất mong có được sự góp ý của bạn **tại phần bình luận**!', kind: 'comment'};

// HIGHLIGHT (skill cut-highlights — scripts/highlight-cut-list.py viết sẵn cả file): vlog thường để null / [].
// HIGHLIGHTS = {sourceDuration}: bật thanh của CẢ tập gốc ở đáy + chip tua ở đoạn `jump` ({id, clip, from, freeze: 0.4, volume: 0, jump: {from, to}}).
// TONE = [[từ, đến, 'calm' | 'lively']] giây timeline. MUSIC.tracks = [{file, start, end, gain}] — file là tệp public/sound-effects/<file>.mp3.
export const HIGHLIGHTS = null;
export const TONE = [];
// Thẻ cuối dẫn về bản đầy đủ (highlight): {title: '<tên tập gốc>', speaker: '<tên người nói gốc>', clip: 'c1', at: <giây>, durationSeconds: 1.8} — null = không có
export const END_CARD = null;
