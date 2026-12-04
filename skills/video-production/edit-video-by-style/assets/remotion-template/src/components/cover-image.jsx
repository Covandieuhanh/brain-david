// Màn hình BÌA (podcast): ~1 giây ghép TRƯỚC video (export-final.py) để mạng xã hội lấy làm ảnh bìa. Đứng yên (ảnh bìa = khung đầu).
// Tiêu đề do NGƯỜI DÙNG đưa (mỗi video hỏi lại) → COVER.title trong scenes.js; '\n' = xuống dòng bắt buộc, dòng cuối tô màu nhấn.
// Tự chia dòng cho chữ to nhất có thể (≤ 4 dòng), giãn dòng tiếng Việt (VN). Trang trí: quầng cam, lưới, vòng micro, sóng âm.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {BODY, COLORS, HEAD} from '../theme';
import {COVER, STAGE} from '../scenes';
import {IS_LANDSCAPE, PODCAST_FRAME, PODCAST_FRAME_WIDTH, VIETNAMESE_LINE_METRICS} from '../podcast-frame';

const GEOMETRY = IS_LANDSCAPE
  ? {box: {x: PODCAST_FRAME.left, y: 150, width: 1160, height: 600}, maxSize: 168, ring: {x: 1530, y: 450, radius: 190}, wave: {y: 800, height: 80}}
  : {box: {x: PODCAST_FRAME.left, y: 800, width: PODCAST_FRAME_WIDTH, height: 440}, maxSize: 150, ring: {x: 485, y: 530, radius: 170}, wave: {y: 1290, height: 80}};

// Chia một đoạn chữ thành k dòng cân nhất (dòng dài nhất ngắn nhất)
const splitIntoLines = (words, lineCount) => {
  if (lineCount <= 1 || words.length <= 1) return [words.join(' ')];
  let best = null;
  for (let i = 1; i < words.length; i++) {
    const rest = splitIntoLines(words.slice(i), lineCount - 1);
    const lines = [words.slice(0, i).join(' '), ...rest];
    const longestLength = Math.max(...lines.map((line) => line.length));
    if (!best || longestLength < best.longestLength) best = {longestLength, lines};
  }
  return best.lines;
};

// Chọn cách chia (mỗi đoạn 1–3 dòng, tổng ≤ 4) cho cỡ chữ lớn nhất vừa khung
const layout = (title) => {
  const segments = title.toUpperCase().split('\n').map((segment) => segment.trim()).filter(Boolean);
  const combinations = segments.reduce((accumulated) => accumulated.flatMap((combination) => [1, 2, 3].map((count) => [...combination, count])), [[]]);
  let best = null;
  for (const lineCounts of combinations) {
    const totalLines = lineCounts.reduce((sum, count) => sum + count, 0);
    if (totalLines > 4) continue;
    const lines = segments.flatMap((segment, i) => splitIntoLines(segment.split(' '), lineCounts[i]).map((text) => ({text, accent: i === segments.length - 1 && segments.length > 1})));
    const longest = Math.max(...lines.map((line) => line.text.length));
    const size = Math.min(GEOMETRY.maxSize, GEOMETRY.box.width / (longest * 0.46), GEOMETRY.box.height / (totalLines * VIETNAMESE_LINE_METRICS.lineHeight + (totalLines - 1) * VIETNAMESE_LINE_METRICS.gap + VIETNAMESE_LINE_METRICS.bottom));
    if (!best || size > best.size + 0.5) best = {size: Math.floor(size), lines};
  }
  return best;
};

export const Cover = () => {
  const {title = '', eyebrow} = COVER || {};
  const {show = '', speakers = []} = STAGE || {};
  const tag = eyebrow ?? show;
  const {size, lines} = layout(title || ' ');
  const names = speakers.filter((speaker) => speaker && speaker.name).map((speaker) => speaker.name).join(' · ');
  const barCount = IS_LANDSCAPE ? 72 : 40, gap = 8, barWidth = (PODCAST_FRAME_WIDTH - gap * (barCount - 1)) / barCount;
  return (
    <AbsoluteFill style={{background: COLORS.background}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at ${IS_LANDSCAPE ? '78% 40%' : '50% 28%'}, rgba(${COLORS.accentRgb},0.30), transparent 55%)`}} />
      <AbsoluteFill style={{backgroundImage: `linear-gradient(${COLORS.line} 2px, transparent 2px), linear-gradient(90deg, ${COLORS.line} 2px, transparent 2px)`,
        backgroundSize: '120px 120px', opacity: 0.35, maskImage: 'radial-gradient(circle at 60% 40%, black, transparent 80%)'}} />
      {/* Vòng micro */}
      {[1.55, 1.3, 1.08].map((ringScale, i) => (
        <div key={i} style={{position: 'absolute', left: GEOMETRY.ring.x - GEOMETRY.ring.radius * ringScale, top: GEOMETRY.ring.y - GEOMETRY.ring.radius * ringScale, width: GEOMETRY.ring.radius * 2 * ringScale, height: GEOMETRY.ring.radius * 2 * ringScale,
          borderRadius: '50%', border: `${i === 2 ? 4 : 2}px solid ${COLORS.accent}`, opacity: 0.18 + i * 0.16}} />
      ))}
      <div style={{position: 'absolute', left: GEOMETRY.ring.x - GEOMETRY.ring.radius * 0.8, top: GEOMETRY.ring.y - GEOMETRY.ring.radius * 0.8, width: GEOMETRY.ring.radius * 1.6, height: GEOMETRY.ring.radius * 1.6,
        borderRadius: '50%', background: COLORS.accent, boxShadow: `0 0 120px rgba(${COLORS.accentRgb},0.6)`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <svg width={GEOMETRY.ring.radius * 0.85} height={GEOMETRY.ring.radius * 0.85} viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
          <rect x="9" y="3" width="6" height="11" rx="3" /><path d="M5 11a7 7 0 0 0 14 0M12 18v3" />
        </svg>
      </div>
      {/* Tiêu đề */}
      <div style={{position: 'absolute', left: GEOMETRY.box.x, top: GEOMETRY.box.y, width: GEOMETRY.box.width, height: GEOMETRY.box.height, display: 'flex', flexDirection: 'column',
        justifyContent: IS_LANDSCAPE ? 'center' : 'flex-start'}}>
        {tag && <div style={{alignSelf: 'flex-start', padding: '8px 18px 9px', borderRadius: 10, background: COLORS.accent, marginBottom: 22,
          fontFamily: BODY, fontWeight: 700, fontSize: 28, letterSpacing: 3, color: COLORS.background}}>{tag.toUpperCase()}</div>}
        {lines.map((line, i) => (
          <div key={i} style={{fontFamily: HEAD, fontWeight: 800, fontSize: size, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, marginTop: i ? size * VIETNAMESE_LINE_METRICS.gap : 0,
            paddingTop: i ? 0 : size * 0.04, color: line.accent ? COLORS.accent : COLORS.text, whiteSpace: 'nowrap', textShadow: '0 8px 40px rgba(0,0,0,0.5)'}}>{line.text}</div>
        ))}
        <div style={{width: '32%', height: 10, borderRadius: 5, background: COLORS.accent, marginTop: size * 0.3}} />
        {names && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 34, color: COLORS.muted, marginTop: 22}}>{names}</div>}
      </div>
      {/* Sóng âm tĩnh */}
      <div style={{position: 'absolute', left: PODCAST_FRAME.left, top: GEOMETRY.wave.y, width: PODCAST_FRAME_WIDTH, height: GEOMETRY.wave.height, display: 'flex', alignItems: 'center', gap}}>
        {Array.from({length: barCount}).map((_, i) => {
          const level = (0.25 + 0.75 * Math.sin(Math.PI * (i + 0.5) / barCount)) * (0.55 + 0.45 * Math.abs(Math.sin(i * 1.7)));
          return <div key={i} style={{width: barWidth, height: Math.max(6, level * GEOMETRY.wave.height), borderRadius: barWidth / 2, background: COLORS.accent, opacity: 0.35 + 0.5 * level}} />;
        })}
      </div>
    </AbsoluteFill>
  );
};
