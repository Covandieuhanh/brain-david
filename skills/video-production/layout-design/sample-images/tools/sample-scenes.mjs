// Dùng bởi capture-sample-images.sh: sinh scenes.js cho mẫu thử danh mục, mỗi kiểu một khe 6 giây.
const SAMPLES = [
 ['illustration-single', 'illustration', {mode: 'single', items: [{icon: 'bulb', at: 0.3}], label: 'Ý TƯỞNG'}],
 ['illustration-flow', 'illustration', {mode: 'flow', items: [{icon: 'write', at: 0.3, label: 'GHI'}, {icon: 'chart', at: 1, label: 'ĐO'}, {icon: 'target', at: 1.7, label: 'SỬA'}]}],
 ['illustration-versus', 'illustration', {mode: 'versus', items: [{icon: 'phone', at: 0.3, label: 'LƯỚT', good: false}, {icon: 'book', at: 1, label: 'ĐỌC', good: true}]}],
 ['illustration-count', 'illustration', {mode: 'count', items: [{icon: 'clock', at: 0.3}], counter: {to: 15, at: 0.5, unit: 'PHÚT'}, label: 'MỖI NGÀY'}],
 ['illustration-list', 'illustration', {mode: 'list', items: [{icon: 'heart', at: 0.3, label: 'SỨC KHOẺ'}, {icon: 'money', at: 0.9, label: 'TIỀN'}, {icon: 'people', at: 1.5, label: 'CON NGƯỜI'}]}],
 ['diagram-layers', 'diagram', {mode: 'layers', items: [{at: 0.3, label: 'LÃNH ĐẠO'}, {at: 0.8, label: 'QUẢN LÝ'}, {at: 1.3, label: 'NHÂN VIÊN'}]}],
 ['diagram-build-layers', 'diagram', {mode: 'build-layers', items: [{at: 0.3, label: 'BẢN THÂN'}, {at: 1, label: 'CÔNG VIỆC'}, {at: 1.7, label: 'MỐI QUAN HỆ'}]}],
 ['diagram-cycle', 'diagram', {mode: 'rings', items: [{at: 0.3, label: 'BÊN TRONG'}, {at: 0.9, label: 'GIA ĐÌNH'}, {at: 1.5, label: 'XÃ HỘI'}]}],
 ['diagram-milestones', 'diagram', {mode: 'timeline', items: [{at: 0.3, value: '2016', label: 'BẮT ĐẦU'}, {at: 0.9, value: '2020', label: 'ĐỔI NGHỀ'}, {at: 1.5, value: '2026', label: 'TRAINER'}]}],
 ['diagram-columns', 'diagram', {mode: 'columns', items: [{at: 0.3, value: 10, label: 'THÁNG 1'}, {at: 0.8, value: 40, label: 'THÁNG 3'}, {at: 1.3, value: 120, label: 'THÁNG 6'}]}],
 ['diagram-grid', 'diagram', {mode: 'grid', total: 80, items: [{at: 0.3, fillTo: 30, label: '30 NĂM'}]}],
 ['diagram-from-to', 'diagram', {mode: 'from-to', items: [{at: 0.3, label: 'LÀM GIỎI'}, {at: 1, label: 'DẪN ĐỘI'}]}],
 ['diagram-state-change', 'diagram', {mode: 'state-change', items: [{at: 0.3, label: 'RỐI', icon: 'chat'}, {at: 1.2, label: 'RÕ'}]}],
 ['diagram-handoff', 'diagram', {mode: 'handoff', items: [{at: 0.3, label: 'CHỦ', icon: 'person'}, {at: 0.9, label: 'BÁO CÁO', icon: 'write'}, {at: 1.5, label: 'ĐỘI', icon: 'people'}]}],
 ['diagram-chain', 'diagram', {mode: 'chain', items: [{at: 0.3, label: 'CÂU LỆNH'}, {at: 0.9, label: 'VIẾT CODE'}, {at: 1.5, label: 'CHỤP KHUNG'}, {at: 2.1, label: 'GHÉP VIDEO'}]}],
 ['card-steps', 'card', {variant: 'steps', eyebrow: 'BA VIỆC MỖI TUẦN', steps: [{text: 'nhìn lại tuần', at: 0.3}, {text: 'chia việc', at: 0.9}, {text: 'đo kết quả', at: 1.5}]}],
 ['card-versus', 'card', {variant: 'versus', eyebrow: 'TRƯỚC VÀ SAU', rows: [{tag: 'TRƯỚC', title: 'GIAO MIỆNG', note: 'rồi quên', at: 0.3}, {tag: 'SAU', title: 'BẢNG VIỆC', note: 'ai cũng thấy', at: 1.1, highlighted: true}]}],
 ['layout-person-box', 'layout', {variant: 'person-box', content: {type: 'card', props: {title: 'Ba việc', lines: [{text: 'nhìn lại tuần', at: 0.4}, {text: 'chia việc', at: 1, large: true}]}}}],
 ['layout-person-box-bottom', 'layout', {variant: 'person-box', personAtBottom: true, content: {type: 'diagram', props: {mode: 'chain', items: [{at: 0.3, label: 'GHI'}, {at: 0.9, label: 'ĐO'}, {at: 1.5, label: 'SỬA'}]}}}],
 ['layout-side-card', 'layout', {variant: 'side-card', title: 'Không cần', lines: [{text: 'biết code', at: 0.4, strikeAt: 1.2}, {text: 'chỉ cần prompt', at: 1.5, large: true}]}],
 ['layout-side-card-number', 'layout', {variant: 'side-card', number: 1, title: 'yếu tố', lines: [{text: 'khuôn mặt', at: 0.5, large: true}]}],
 ['layout-contents', 'layout', {variant: 'contents', title: 'Trong video', items: [{text: 'vì sao cần', at: 0.4}, {text: 'cách làm', at: 1}, {text: 'lỗi hay gặp', at: 1.6}]}],
 ['layout-progress', 'layout', {variant: 'progress', number: 2, total: 4, label: 'Mẹo', name: 'ghi việc trước khi ngủ'}],
 ['layout-chapter', 'layout', {variant: 'chapter', number: 2, label: 'Phần', name: 'Giải pháp\ncho người bận'}],
 ['layout-beside-person', 'layout', {variant: 'beside-person', content: {type: 'illustration', props: {mode: 'flow', items: [{icon: 'write', at: 0.3, label: 'GHI'}, {icon: 'target', at: 1, label: 'LÀM'}]}}}],
 ['layout-right-or-wrong', 'layout', {variant: 'right-or-wrong', pairs: [{label: 'Giao việc', at: 0.3, rightAt: 1.2, wrong: {text: 'giao miệng rồi quên'}, right: {photo: 'image1.jpg'}}, {label: 'Theo dõi', at: 4.5, wrong: {photo: 'image2.jpg'}, right: {text: 'bảng việc'}}]}],
 ['layout-top-bottom', 'layout', {variant: 'top-bottom', keepCaptions: true, top: {photo: 'image1.jpg', label: 'Trước'}, bottom: {photo: 'image2.jpg', label: 'Sau'}}],
 ['layout-circle-box', 'layout', {variant: 'circle-box', image: {photo: 'image2.jpg'}}],
 ['draw-branch', 'drawing', {drawing: 'BranchOut', eyebrow: 'Một câu lệnh', root: 'Ý TƯỞNG', branches: [{text: 'kịch bản', at: 0.4}, {text: 'hình ảnh', at: 0.8}, {text: 'âm thanh', at: 1.2}], chosen: {text: 'hình ảnh', at: 1.8}, verdict: {text: 'đúng ý', at: 2.3}}],
 ['draw-converge', 'drawing', {drawing: 'GatherIn', backgroundStyle: 'grain', eyebrow: 'Gom về một chỗ', inputs: [{text: 'tin nhắn', at: 0.3}, {text: 'email', at: 0.6}, {text: 'ghi chú', at: 0.9}], middle: {text: 'BỘ NÃO', at: 1.4}, output: {text: 'việc cần làm', at: 2, checkAt: 2.4}}],
 ['draw-big-number', 'drawing', {drawing: 'BigNumber', label: 'Tiết kiệm', number: '5 lần', at: 0.4, subtext: 'chi phí dựng video', bar: {at: 1.2, fromValue: 100, toValue: 20, duration: 1}}],
 ['draw-spotlight', 'drawing', {drawing: 'Spotlight', regions: [{at: 0.4, x: 20, y: 55, width: 60, height: 18, label: 'Chỗ cần nhìn', labelX: 20, labelY: 48}]}],
 ['draw-prompt', 'drawing', {drawing: 'TypedPrompt', label: 'PROMPT', text: 'Viết kịch bản 60 giây về thói quen buổi sáng', at: 0.3, annotation: {text: 'một câu là đủ', subtext: 'không cần biết code', at: 2.4}}],
 ['draw-card-row', 'drawing', {drawing: 'CardRow', eyebrow: 'Làm từ', eyebrowAt: 0.2, cards: [{at: 0.4, image: {photo: 'image1.jpg'}, label: 'ẢNH'}, {at: 0.9, image: {photo: 'image2.jpg'}, label: 'VIDEO'}, {at: 1.4, label: 'GIỌNG NÓI'}], headline: {text: 'một người làm hết', at: 2.2}}],
 ['draw-two-cards', 'drawing', {drawing: 'TwoCards', heading: {text: 'So sánh', at: 0.2}, cards: [{at: 0.5, tag: 'TRƯỚC', headline: 'Thuê đội', number: '20 triệu', subtext: 'mỗi tháng'}, {at: 1.3, tag: 'SAU', headline: 'Tự làm', number: '2 triệu', subtext: 'mỗi tháng', image: {photo: 'image2.jpg'}}]}],
 ['draw-greeting-card', 'drawing', {drawing: 'GreetingCard', onRight: false, eyebrow: 'Xin chào', chips: [{text: 'Trainer', at: 0.6}, {text: 'Công nghệ', at: 1}], top: {text: 'Mình là', at: 0.3}, middle: {text: 'David Cường', at: 0.8}, bottom: {text: 'người dẫn đội làm được', at: 1.6}}],
 ['draw-person-cards', 'drawing', {drawing: 'PersonCards', eyebrow: 'Ba bước', steps: [{at: 0.3, name: 'Ghi', image: {photo: 'image1.jpg'}}, {at: 0.9, name: 'Đo', image: {photo: 'image2.jpg'}}, {at: 1.5, name: 'Sửa', image: {photo: 'image1.jpg'}}]}],
 ['draw-dark-column', 'drawing', {drawing: 'DarkColumn', eyebrow: 'Công cụ', headline: {text: 'Ba thứ cần có', at: 0.3}, items: [{at: 0.8, text: 'máy tính', number: '01'}, {at: 1.3, text: 'một AI', number: '02'}, {at: 1.8, text: 'ý tưởng', number: '03'}], footer: {text: 'vậy là đủ', at: 2.6}}],
 ['draw-name-card', 'drawing', {drawing: 'StitchLine', keepCaptions: true, nameTag: {label: 'Trainer', name: {text: 'David Cường', at: 0.3}, role: {text: 'dẫn đội làm được', at: 1}}}],
 ['draw-quote', 'drawing', {drawing: 'StitchLine', keepCaptions: true, quote: {text: 'Làm giỏi chưa đủ, phải *dẫn đội* làm được', at: 0.3}}],
];
// Cộng thời điểm bắt đầu khe vào mọi khoá mốc thời gian (at và các khoá …At) của cảnh mẫu.
const TIMESTAMP_KEYS = ['at', 'rightAt', 'strikeAt', 'eyebrowAt', 'titleAt', 'labelAt', 'headingAt', 'checkAt'];
const scenes = SAMPLES.map(([id, type, props], i) => ({id, type, start: 1 + i * 6, end: 6 + i * 6, props: shift(props, 1 + i * 6)}));
function shift(value, slotStart) {
  if (Array.isArray(value)) return value.map((item) => shift(item, slotStart));
  if (value && typeof value === 'object') return Object.fromEntries(Object.entries(value).map(([key, entry]) => [key, TIMESTAMP_KEYS.includes(key) && typeof entry === 'number' ? +(entry + slotStart).toFixed(2) : shift(entry, slotStart)]));
  return value;
}
const captions = [];
console.log(`import project from './projects.js';
export const FPS = project.fpsNumerator / project.fpsDenominator; export const WIDTH = project.width; export const HEIGHT = project.height;
export const secondsToFrames = (seconds) => Math.round(seconds * FPS);
export const SCENES = ${JSON.stringify(scenes)};
export const COVER = null; export const STAGE = null; export const TOPICS = []; export const CHAPTERS = []; export const NOTES = []; export const NOTES_BOX = null; export const SIDES = null;
//PHUDE ${JSON.stringify(captions)}`);
