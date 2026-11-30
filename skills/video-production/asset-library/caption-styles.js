// PHỤ ĐỀ CHUẨN — MỘT NGUỒN DUY NHẤT cho mọi chế độ (1 video, ghép nhiều clip, podcast). Người dùng chốt: phụ đề hai chế độ
// phải khớp 100% (hộp nền tối bo góc, chữ đậm, giãn dòng đủ cho dấu, đáy vùng an toàn). create-montage.sh chép file này sang
// dự án ghép — sửa kiểu phụ đề CHỈ ở đây.
import React from 'react';
import {COLORS} from './design-tokens';

export const CAPTION_STYLE = {
  size: 42,                 // dọc 1080×1920 (podcast tự đổi cỡ qua podcast-frame.js)
  bottomGap: 6,             // đáy hộp cách đáy vùng an toàn
  box: {padding: '10px 22px 13px', borderRadius: 16, background: COLORS.surface},
  text: {fontWeight: 700, lineHeight: 1.28, textAlign: 'center', textWrap: 'balance',   // dòng dài chia đều, không rơi 1 chữ
    textShadow: '0 2px 8px rgba(0,0,0,0.5)'},
};

// ===== PHỤ ĐỀ VIDEO NGẮN (David chốt 2026-11-04: "người xem là trung tâm — sao chép chuẩn kênh lớn") =====
// PHỤ ĐỀ CLIP DỌC (David chốt 2026-11-08, thay kiểu 1–3 chữ to in hoa của Hormozi/DOAC): mỗi lần hiện MỘT CỤM TRỌN Ý ~5–8 chữ,
// tối đa 2 dòng, cỡ BẰNG chữ trong thẻ motion graphic (58), chữ thường, viền đen mảnh để đọc được trên hình, từ khoá cam.
// Bật cho highlight (luôn) và video 1 người dọc ≤ 90 s (project.short). Video dài, vlog ghép, podcast giữ phụ đề hộp tối (CAPTION_STYLE).
// Mỗi lúc chỉ MỘT chỗ chữ: lớp motion graphic có chữ đang hiện → phụ đề ẩn (captions.jsx / show.jsx).
export const SHORT_CAPTION_STYLE = {
  size: 58,
  text: {fontWeight: 800, lineHeight: 1.24, textAlign: 'center', letterSpacing: 0.2, textWrap: 'balance',
    WebkitTextStroke: '7px #000', paintOrder: 'stroke fill', textShadow: '0 4px 14px rgba(0,0,0,0.6)'},
};
// Chia một dòng phụ đề thành các cụm ≤ maxWords chữ / ≤ maxCharacters ký tự (hồ sơ captions.short_max_words / short_max_characters), CHIA ĐỀU (không để
// cụm cuối lẻ loi), ưu tiên ngắt sau dấu phẩy; CỤM TỪ KHOÁ trong `highlights` (kể cả +/-) giữ liền một cụm. Thời gian chia theo độ dài chữ → [{a, b, text}]
const normalize = (word) => word.toLowerCase().replace(/[.,!?…:;"“”]/g, '');
export const chunks = (text, lengthFrames, highlights = [], maxWords = 10, maxCharacters = 52) => {
  const wordList = text.split(/\s+/).filter(Boolean);
  const tokens = [];   // mỗi token = 1 từ, hoặc cả cụm từ khoá
  const phrases = highlights.map((entry) => entry.replace(/^[+\-^]+/, '').toLowerCase().split(/\s+/).filter(Boolean)).filter((phraseWords) => phraseWords.length > 1);
  for (let i = 0; i < wordList.length;) {
    const matchedPhrase = phrases.find((phraseWords) => phraseWords.every((x, offset) => wordList[i + offset] && normalize(wordList[i + offset]) === normalize(x)));
    if (matchedPhrase) { tokens.push(wordList.slice(i, i + matchedPhrase.length).join(' ')); i += matchedPhrase.length; } else { tokens.push(wordList[i]); i += 1; }
  }
  const wordCount = wordList.length, characterCount = text.length;
  const chunkCount = Math.max(1, Math.ceil(wordCount / maxWords), Math.ceil(characterCount / maxCharacters));
  const out = [];
  let current = [], done = 0;   // done = số chữ đã xếp
  tokens.forEach((token, i) => {
    current.push(token);
    const currentWordCount = current.join(' ').split(' ').length;
    const target = Math.round((out.length + 1) * wordCount / chunkCount);   // mốc chia đều
    const next = tokens[i + 1];
    const comma = /[,;:]$/.test(token) && done + currentWordCount >= target - 2;
    if (next && out.length < chunkCount - 1 && (done + currentWordCount >= target || comma)) { out.push(current.join(' ')); done += currentWordCount; current = []; }
  });
  if (current.length) out.push(current.join(' '));
  const totalLength = out.reduce((sum, chunk) => sum + chunk.length + 1, 0);
  let accumulated = 0;
  return out.map((chunk) => { const start = Math.round(accumulated / totalLength * lengthFrames); accumulated += chunk.length + 1; return {start, end: Math.round(accumulated / totalLength * lengthFrames), text: chunk}; });
};
// Nhịp đang hiện ở khung hình `frame` (tính từ đầu dòng) — từ thuộc cụm `highlights` tô màu nhấn
export const ShortLine = ({text, highlights = [], frame, lengthInFrames: lengthFrames, font, color, accent, width, size = SHORT_CAPTION_STYLE.size, maxWords = 10, maxCharacters = 52}) => {   // size/maxW/maxC: hồ sơ captions.*
  const chunkList = chunks(text, lengthFrames, highlights, maxWords, maxCharacters);
  const chunk = chunkList.find((candidate) => frame >= candidate.start && frame < candidate.end) || chunkList[chunkList.length - 1];
  // MÀU THEO NGHĨA (David duyệt 2026-11-04, học Huỳnh Duy Khương): mục highlights bắt đầu "+" = nên làm (xanh lá), "-" = tránh (đỏ),
  // còn lại = cam nhận diện. Ví dụ highlights: ['+tỏ rõ', '-nói vòng vo', 'bộ não']
  const words = (list) => new Set(list.join(' ').toLowerCase().split(/\s+/).filter(Boolean));
  // TỪ KHOÁ TO (học MagentX 20/11/2026): mục highlights bắt đầu "^" = chữ quyết định nghĩa của cụm (con số, "thấp", "2 lần") → to gấp ~1,6,
  // màu nhấn; tối đa MỘT mục "^" mỗi dòng phụ đề. Chỉ ở phụ đề dọc ngắn (ShortLine); phụ đề hộp tối (highlight) coi "^" như từ khoá thường.
  // "^" ghép được với "+"/"-" ("^+giữ nguyên"): to + màu nghĩa.
  const stripMarkers = (entry) => entry.replace(/^[+\-^]+/, '');
  const good = words(highlights.filter((entry) => /^\^?\+/.test(entry)).map(stripMarkers));
  const bad = words(highlights.filter((entry) => /^\^?-/.test(entry)).map(stripMarkers));
  const big = words(highlights.filter((entry) => entry.startsWith('^')).map(stripMarkers));
  const highlightWords = words(highlights.filter((entry) => !/^\^?[+-]/.test(entry)).map(stripMarkers));
  const colorOf = (word) => good.has(word) ? COLORS.good : bad.has(word) ? COLORS.bad : highlightWords.has(word) ? accent : null;
  const pop = Math.min(1, (frame - chunk.start + 1) / 4);   // hiện nhẹ mỗi cụm
  return (
    <div style={{maxWidth: width, ...SHORT_CAPTION_STYLE.text, fontFamily: font, fontSize: size, color,
      opacity: 0.4 + 0.6 * pop, transform: `translateY(${(1 - pop) * 6}px)`}}>
      {chunk.text.split(' ').map((x, i) => (
        <React.Fragment key={i}>{i > 0 && ' '}
          {(() => { const cleanWord = x.toLowerCase().replace(/[.,!?…:;]/g, ''), wordColor = colorOf(cleanWord), isBig = big.has(cleanWord);
            return <span style={wordColor || isBig ? {color: wordColor || undefined, fontSize: isBig ? '1.6em' : undefined, lineHeight: isBig ? 1.05 : undefined,
              display: isBig ? 'inline-block' : undefined, verticalAlign: isBig ? 'baseline' : undefined} : null}>{x}</span>; })()}</React.Fragment>))}
    </div>
  );
};

// Tô màu nhấn các cụm trong `rawHighlights` (cụm nhiều chữ được) — trả về mảng phần tử React
export const highlight = (text, rawHighlights = [], color) => {
  const tone = Object.fromEntries(rawHighlights.map((entry) => { const stripped = entry.replace(/^\^/, ''); return [stripped.replace(/^[+-]/, ''), stripped[0] === '+' ? COLORS.good : stripped[0] === '-' ? COLORS.bad : color]; }));
  const highlights = Object.keys(tone);
  if (!highlights.length) return text;
  const pattern = new RegExp(`(${highlights.map((entry) => entry.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`, 'g');
  return text.split(pattern).map((part, i) => (highlights.includes(part) ? <span key={i} style={{color: tone[part]}}>{part}</span> : part));
};
