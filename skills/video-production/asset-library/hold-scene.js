// GIỮ CẢNH SAU CHỮ CUỐI (David chốt 2026-11-05, khối 07): lớp chữ / hình chạy theo lời không được tắt ngay khi chữ cuối vừa hiện —
// mắt chưa đọc kịp (vlog Miếu Bà Cam: "QUAY LẠI" chỉ còn 0,4 s, "ĐẦY ĐỦ" 0,75 s). Chuẩn: Kurzgesagt / Vox giữ đồ hoạ ~1–1,5 s sau
// phần tử cuối; phụ đề Netflix ≥ 0,83 s/dòng, ~17 ký tự/giây.
// Luật: hết = max(hết cũ, mốc phần tử cuối + hiện vào + giữ + mờ ra (+ thêm mỗi chữ vượt 3 chữ)), nhưng không quá `max_length_seconds` kể từ
// đầu cảnh, không lấn sang lớp giữ-được kế tiếp, không lấn màn chốt / cuối video (`limit`).
// Tham số: brand-profiles/shared.json → illustration_scene.{hold_after_seconds, hold_per_word_seconds, enter_seconds, exit_seconds, max_length_seconds}. Một bản cho mọi khung dựng:
//   remotion-template/source.jsx (SCENES, props nằm trong scene.props).
const HOLD = new Set(['illustration', 'diagram', 'action', 'chips', 'pow', 'listItem', 'kinetic', 'scene']);
const words = (text) => (text || '').replace(/\*\*/g, '').trim().split(/\s+/).filter(Boolean).length;

// mốc phần tử cuối hiện ra + nhãn của nó (giây, cùng hệ giây với start)
const lastOf = (scene) => {
  const merged = {...scene, ...(scene.props || {})};
  if (merged.type === 'diagram') { const list = merged.items || []; const lastItem = list.reduce((latest, item) => ((item.at ?? merged.start) >= (latest.at ?? merged.start) ? item : latest), list[0] || {});
    return {seconds: Math.max(merged.start, lastItem.at ?? merged.start) + (merged.mode === 'grid' ? (lastItem.fillTo || 0) * 0.04 : 0), wordCount: Math.max((lastItem.label || '').split(/\s+/).length, (merged.label || '').split(/\s+/).length)}; }
  if (merged.type === 'illustration') {
    let seconds = merged.start, lastLabel = merged.label || '';
    for (const item of merged.items || []) if ((item.at ?? merged.start) >= seconds) { seconds = item.at ?? merged.start; lastLabel = item.label || lastLabel; }
    if (merged.counter) seconds = Math.max(seconds, merged.counter.at + (merged.counter.duration || 1.2));
    return {seconds, wordCount: Math.max(words(lastLabel), words(merged.label))};
  }
  if (merged.type === 'action') return {seconds: merged.doneAt ?? merged.start, wordCount: words(merged.label)};
  if (merged.type === 'chips') { const list = (merged.items || []).map((x) => (Array.isArray(x) ? x : [x.text, x.at])); const lastItem = list[list.length - 1] || ['', merged.start];
    return {seconds: lastItem[1] ?? merged.start, wordCount: words(lastItem[0])}; }
  if (merged.type === 'scene') return {seconds: Math.max(merged.start, ...(merged.icons || []).map((x) => (Array.isArray(x) ? x[1] : x.at) ?? merged.start)), wordCount: 0};
  return {seconds: merged.start, wordCount: words(merged.text || merged.label)};   // pow / listItem / kinetic: hiện một lần lúc start
};

export const holdEnds = (list, limit, sharedProfile) => {
  const illustrationSettings = (sharedProfile && sharedProfile.illustration_scene) || {};
  const hold = illustrationSettings.hold_after_seconds ?? 1.5, perWord = illustrationSettings.hold_per_word_seconds ?? 0.3, enter = illustrationSettings.enter_seconds ?? 0.5, exit = illustrationSettings.exit_seconds ?? 0.3, maxLength = illustrationSettings.max_length_seconds ?? Infinity;   // không trần cứng (2026-11-07)
  const starts = list.filter((scene) => HOLD.has(scene.type)).map((scene) => scene.start).sort((left, right) => left - right);
  return list.map((scene) => {
    if (!HOLD.has(scene.type) || scene.keepEnd) return scene;
    const {seconds, wordCount} = lastOf(scene);
    const need = seconds + enter + hold + exit + Math.max(0, wordCount - 3) * perWord;
    if (need <= scene.end) return scene;
    const next = starts.find((sceneStart) => sceneStart > scene.start + 0.01);
    const ceiling = Math.min(scene.start + maxLength, next != null ? next - 0.1 : Infinity, limit ?? Infinity);
    const end = Math.max(scene.end, Math.min(need, ceiling));
    if (need - end > 0.15 && typeof console !== 'undefined')   // bị trần chặn → báo để dời start (khối 07)
      console.warn(`[hold-scene] ${scene.id || scene.type} @${scene.start}: thiếu ${(need - end).toFixed(1)} s giữ — dời start muộn hơn (phần tử cuối hiện ở giây ${(seconds - scene.start).toFixed(1)} của cảnh)`);
    return end > scene.end ? {...scene, end, held: +(end - scene.end).toFixed(2)} : scene;
  });
};
