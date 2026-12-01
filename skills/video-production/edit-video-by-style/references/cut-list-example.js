// Kịch bản dựng "NGÀY NHẬN XE" — mọi mốc theo giây trong clip gốc (src), tự quy đổi sang giây trên timeline.
export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1920;
export const secondsToFrames = (seconds) => Math.round(seconds * FPS);

// ===== Các đoạn hình, theo thứ tự phát =====
// clip: file trong public/clips · from/to: giây trong clip · rate: tốc độ · freeze: giữ 1 khung (giây)
// vol: âm lượng tiếng gốc · audio: lấy tiếng từ chỗ khác · fit 'blur': hình ngang đặt trên nền mờ
// zoom: [{at (src), s, x, y}] cú zoom dồn · grade: 'replay' | 'dark' | 'title'
const RAW = [
  {id: 'teaser', clip: 'c2497', from: 4.9, to: 8.7, volume: 1, zoom: [{at: 5.35, scale: 1.18, x: 0.47, y: 0.43, durationSeconds: 1.0}]},
  {id: 'title', clip: 'c2496', from: 0, to: 2.8, volume: 0, grade: 'title'},
  {id: 'r1a', clip: 'c2495', from: 0.4, to: 3.0, rate: 1.7, volume: 0.5},
  {id: 'r1b', clip: 'c2495', from: 3.0, to: 7.6, rate: 1.5, volume: 0.5},
  {id: 'r1c', clip: 'c2495', from: 7.6, to: 10.3, volume: 0.8, zoom: [{at: 8.05, scale: 1.22, x: 0.6, y: 0.28, durationSeconds: 1.6}]},
  {id: 'r2a', clip: 'c2496', from: 0, to: 4.1, volume: 0.6},
  {id: 'r2b', clip: 'c2497', from: 0, to: 6.45, volume: 1, zoom: [{at: 5.15, scale: 1.15, x: 0.47, y: 0.43, durationSeconds: 1.3}]},
  {id: 'freeze', clip: 'c2497', from: 5.9, to: 5.9, freeze: 2.0, zoomIn: [1.06, 1.14, 0.47, 0.43]},
  {id: 'r2c', clip: 'c2497', from: 6.45, to: 8.6, volume: 1},
  {id: 'r2d', clip: 'c2497', from: 8.6, to: 14.3, volume: 1, zoom: [{at: 13.4, scale: 1.16, x: 0.3, y: 0.4, durationSeconds: 0.9}]},
  {id: 'r2e', clip: 'c2497', from: 14.3, to: 17.9, rate: 1.8, volume: 0},
  {id: 'r3a', clip: 'c2497', from: 17.9, to: 24.4, volume: 1},
  {id: 'replay', clip: 'c2497', from: 4.9, to: 6.3, rate: 0.4, volume: 0, grade: 'replay'},
  {id: 'r3c', clip: 'c2497', from: 24.4, to: 29.6, volume: 1},
  {id: 'outro', clip: 'c2497', from: 29.6, to: 33.0, rate: 0.85, volume: 0, grade: 'dark'},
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
// Giây trong clip của đoạn `id` → giây trên timeline
export const timelineTime = (id, sourceSeconds) => {
  const segment = segmentById[id];
  return segment.start + (segment.freeze ? 0 : (sourceSeconds - segment.from) / segment.rate);
};
export const segmentStart = (id) => segmentById[id].start;
export const segmentEnd = (id) => segmentById[id].start + segmentById[id].duration;

// ===== Phụ đề (chữ trắng viền đen, từ khoá vàng) =====
// Viết lại gọn và đúng chính tả từ transcript Whisper
const RAW_SUBTITLES = [
  ['teaser', 5.25, 6.45, 'Đã mua được', []],
  ['teaser', 6.45, 8.4, 'con VF3 này, quá đẹp!', ['VF3', 'quá', 'đẹp!']],
  ['r2b', 0.15, 2.7, 'Chị mình là…', []],
  ['r2b', 2.7, 5.25, 'sau khoảng thời gian rất cố gắng', ['rất', 'cố', 'gắng']],
  ['r2b', 5.25, 6.45, 'đã mua được', []],
  ['r2c', 6.45, 8.5, 'con VF3 này, quá đẹp!', ['VF3', 'quá', 'đẹp!']],
  ['r2d', 8.6, 10.5, 'Em quay lại làm kỷ niệm đây', ['kỷ', 'niệm']],
  ['r2d', 10.5, 11.25, 'sau này còn có…', []],
  ['r3a', 18.2, 20.1, 'Nhìn tổng quan con này', []],
  ['r3a', 20.1, 21.7, 'nó cứ đẹp hơn', ['đẹp', 'hơn']],
  ['r3a', 21.7, 24.4, 'con VF3 bình thường nhỉ?', ['VF3']],
  ['r3c', 24.5, 26.6, 'Thật không biết', []],
  ['r3c', 26.6, 29.6, 'tả như thế nào luôn!', ['tả']],
];
export const SUBTITLES = RAW_SUBTITLES.map(([id, fromSeconds, toSeconds, text, highlights]) => ({start: timelineTime(id, fromSeconds), end: timelineTime(id, toSeconds), text, highlights}));

// ===== Lớp đồ hoạ =====
export const OVERLAYS = [
  {type: 'teaserTag', start: 0, end: timelineTime('teaser', 7.5)},
  {type: 'pow', start: timelineTime('teaser', 7.5), end: segmentEnd('teaser'), text: 'QUÁ ĐẸP.', y: 300},
  {type: 'title', start: segmentStart('title'), end: segmentEnd('title')},
  {type: 'headsUpDisplay', start: segmentEnd('title'), end: segmentStart('replay')},
  {type: 'headsUpDisplay', start: segmentEnd('replay'), end: segmentStart('outro')},
  {type: 'round', start: segmentStart('r1a'), end: segmentStart('r1a') + 2.3, number: 1, text: 'ĐƯỜNG TỚI SHOWROOM'},
  {type: 'pow', start: timelineTime('r1c', 8.15), end: segmentEnd('r1c'), text: 'PHẤN KHÍCH.', y: 1060},
  {type: 'round', start: segmentStart('r2a'), end: segmentStart('r2a') + 2.3, number: 2, text: 'GẶP CHỦ XE'},
  {type: 'pointer', start: segmentStart('r2a') + 1.6, end: segmentEnd('r2a'), text: 'XE ĐÂY RỒI!', x: 860, y: 900, side: 'left'},
  {type: 'nameCard', start: segmentStart('freeze'), end: segmentEnd('freeze'), tag: 'NHÂN VẬT CHÍNH', name: 'CHỊ GÁI', subtext: 'Chủ nhân VF3 mới tinh'},
  {type: 'pointer', start: timelineTime('r2c', 7.45), end: segmentEnd('r2c'), text: 'VF3', x: 740, y: 900, side: 'left'},
  {type: 'chips', start: timelineTime('r2d', 11.25), end: timelineTime('r2d', 13.35), items: [['1 NĂM SAU', timelineTime('r2d', 11.33)], ['2 NĂM SAU', timelineTime('r2d', 11.93)], ['3 NĂM SAU', timelineTime('r2d', 12.53)]]},
  {type: 'pow', start: timelineTime('r2d', 13.35), end: segmentEnd('r2d'), text: 'CÒN LÊN ĐỜI NỮA.', y: 960},
  {type: 'round', start: segmentStart('r3a'), end: segmentStart('r3a') + 2.3, number: 3, text: 'SOI XE'},
  {type: 'callout', start: timelineTime('r3a', 19.2), end: timelineTime('r3a', 21.3), text: 'NƠ SIÊU TO', offsetX: -250, offsetY: -270,
    track: [[19.2, 615, 1005], [19.8, 660, 960], [20.4, 480, 990], [21.0, 480, 960]].map(([seconds, x, y]) => [timelineTime('r3a', seconds), x, y])},
  {type: 'callout', start: timelineTime('r3a', 19.6), end: timelineTime('r3a', 21.3), text: 'BIỂN SỐ MỚI', offsetX: 250, offsetY: -40,
    track: [[19.2, 465, 1230], [19.8, 525, 1185], [20.4, 345, 1230], [21.0, 315, 1195]].map(([seconds, x, y]) => [timelineTime('r3a', seconds), x, y])},
  {type: 'replay', start: segmentStart('replay'), end: segmentEnd('replay'), text: 'Nụ cười của chủ xe mới'},
  {type: 'pow', start: timelineTime('r3c', 26.7), end: segmentEnd('r3c'), text: 'ĐẸP KHÔNG TẢ NỔI.', y: 300},
  {type: 'outro', start: segmentStart('outro'), end: TOTAL},
];

// ===== Hiệu ứng âm thanh =====
export const SOUND_EFFECTS = [
  {file: 'pop', at: 0.05, volume: 0.5},
  {file: 'ding2', at: timelineTime('teaser', 7.5), volume: 0.6},
  {file: 'whoosh', at: segmentStart('title') - 0.25, volume: 0.8},
  {file: 'boom', at: segmentStart('title'), volume: 0.9},
  {file: 'sting', at: segmentStart('title') + 0.05, volume: 0.55},
  {file: 'whoosh', at: segmentStart('r1a') - 0.2, volume: 0.7},
  {file: 'pop', at: segmentStart('r1a') + 0.15, volume: 0.5},
  {file: 'pop', at: timelineTime('r1c', 8.15), volume: 0.6},
  {file: 'ding1', at: timelineTime('r1c', 8.2), volume: 0.45},
  {file: 'whoosh', at: segmentStart('r2a') - 0.2, volume: 0.7},
  {file: 'pop', at: segmentStart('r2a') + 0.15, volume: 0.5},
  {file: 'pop', at: segmentStart('r2a') + 1.6, volume: 0.45},
  {file: 'shutter', at: segmentStart('freeze'), volume: 0.8},
  {file: 'ding4', at: segmentStart('freeze') + 0.35, volume: 0.45},
  {file: 'pop', at: timelineTime('r2c', 7.45), volume: 0.45},
  {file: 'ding1', at: timelineTime('r2d', 11.33), volume: 0.55},
  {file: 'ding2', at: timelineTime('r2d', 11.93), volume: 0.55},
  {file: 'ding3', at: timelineTime('r2d', 12.53), volume: 0.55},
  {file: 'boom', at: timelineTime('r2d', 13.35), volume: 0.75},
  {file: 'whoosh', at: segmentStart('r2e'), volume: 0.6},
  {file: 'whoosh', at: segmentStart('r3a') - 0.15, volume: 0.6},
  {file: 'pop', at: segmentStart('r3a') + 0.15, volume: 0.5},
  {file: 'pop', at: timelineTime('r3a', 19.2), volume: 0.4},
  {file: 'pop', at: timelineTime('r3a', 19.6), volume: 0.4},
  {file: 'rewind', at: segmentStart('replay') - 0.1, volume: 0.6},
  {file: 'pop', at: timelineTime('r3c', 26.7), volume: 0.55},
  {file: 'ding2', at: timelineTime('r3c', 26.75), volume: 0.45},
  {file: 'whoosh', at: segmentStart('outro') - 0.2, volume: 0.6},
  {file: 'tada', at: segmentStart('outro') + 0.1, volume: 0.6},
];

// Nhạc nền: âm lượng theo đoạn, tự hạ khi có lời nói
export const MUSIC = {base: 0.2, duck: 0.08, loud: 0.34, loudRanges: [[segmentStart('title'), segmentEnd('title')], [segmentStart('replay'), segmentEnd('replay')], [segmentStart('outro'), TOTAL]]};
