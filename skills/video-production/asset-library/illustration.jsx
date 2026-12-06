// CẢNH MINH HOẠ TOÀN MÀN HÌNH — một kiểu của bố cục tự cân (khối 07; "2 trạng thái" 04/11 đã bỏ 07/11). Một bản cho mọi khung dựng.
// Người xem chỉ có MỘT điểm nhìn: hình động minh hoạ đúng ý đang nói + phụ đề vẫn chạy bên dưới (không câu trích dài, không chữ to).
// props:
//   mode : 'single' (1 hình lớn) · 'flow' (A → B → C) · 'versus' (A ✗ | B ✓) · 'count' (số chạy + biểu tượng) · 'list' (2–5 hình hiện dần)
//   items: [{icon: '<tên icons.jsx>', at: <giây — cùng hệ giây với `start`>, label?: '≤ 3 chữ', good?: true|false (versus)}]
//   label: nhãn chung ≤ 3 chữ (tên riêng / con số / cụm đắt — TRÍCH lời), hiện dưới hình; bỏ trống được
//   counter: {to: 15, from?: 0, at, unit?: 'PHÚT', duration?: 1.2}  (mode 'count' — đúng con số người nói)
//   start: giây bắt đầu cảnh (cùng hệ giây với items[].at) — khung dựng truyền sẵn
// Vùng vẽ: dọc 10%–56% chiều cao (chừa đáy cho phụ đề + nút nền tảng) · ngang 12%–80% (dưới dấu góc, trên phụ đề); tự cân theo khung dọc / ngang.
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, ease} from './design-tokens';
import {CARD_RADIUS_RATIO, LEAD_FRAMES, cardShadow, leave, reveal} from './motion';
import {Icon} from './icons';
import {SceneBackground, useBackground} from './scene-background';

const clampOptions = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
// Mũi tên vẽ nét trước khi hình kế tiếp hiện (luật nét trước, số sau): draw 0 → 1, không mờ dần.
const Arrow = ({size, draw, flip}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={COLORS.accent} strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round"
    style={{opacity: draw > 0 ? 1 : 0, transform: flip ? 'scaleX(-1)' : 'none'}}><path d="M4 12h15M13 6l6 6-6 6" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - draw} /></svg>
);
// Dấu nên / tránh: vật nhỏ nên nảy (vượt 6 % rồi đứng), không phát sáng.
const Mark = ({good, size, motion}) => (
  <div style={{position: 'absolute', right: -size * 0.08, top: -size * 0.08, width: size * 0.34, height: size * 0.34, borderRadius: size, ...motion,
    background: good ? COLORS.good : COLORS.bad, display: 'flex', alignItems: 'center', justifyContent: 'center',
    boxShadow: cardShadow(size, COLORS.shadowRgb, 0.35)}}>
    <svg width={size * 0.22} height={size * 0.22} viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="3.4" strokeLinecap="round">
      {good ? <path d="M5 12.5l4.5 4.5L19 7.5" /> : <path d="M6 6l12 12M18 6L6 18" />}</svg>
  </div>
);

// KIỂU VÀO theo ý của câu (khối 07 — không để mọi cảnh cùng "trồi lên"): 1 hình = phóng tại chỗ · nhân quả = đi theo hướng đọc ·
// so sánh = hai phía tiến vào · danh sách = trồi lên lần lượt. Mọi kiểu hiện đặc trong 2 khung (motion.js); hình đã vào là ĐỨNG YÊN.
const enter = (mode, i, frame, startFrame, shortSide) => {
  const distance = shortSide * 0.035;
  if (mode === 'flow') return reveal(frame, startFrame, {distance, direction: 'right'});
  if (mode === 'versus') return reveal(frame, startFrame, {distance, direction: i === 0 ? 'right' : 'left'});
  if (mode === 'list') return reveal(frame, startFrame, {distance, direction: 'up'});
  return reveal(frame, startFrame, {kind: 'grow'});
};

export const Illustration = ({mode = 'single', items = [], label = '', counter = null, start = 0, lengthInFrames, compact = false, surface = true}) => {   // surface=false: không vẽ nền (lồng trong bố cục Layout)   // compact: chừa giữa khung cho chữ chính
  const frame = useCurrentFrame();
  const {fps, width: videoWidth, height: videoHeight, durationInFrames} = useVideoConfig();
  const lengthFrames = lengthInFrames || durationInFrames;
  const relativeFrame = (seconds) => Math.round(((seconds ?? start) - start) * fps);
  const isLandscape = videoWidth > videoHeight, shortSide = Math.min(videoWidth, videoHeight);
  const {backgroundStyle} = useBackground();
  const exitOpacity = leave(frame, lengthFrames, 5);   // vào bằng cắt cảnh, ra trong 5 khung (nhanh hơn vào)
  const count = Math.max(1, items.length);
  // khung ngang (podcast 1920×1080): hình nhỏ hơn để cả dấu ✓/✗ + nhãn nằm gọn trong vùng vẽ (2026-11-05: bản cũ bị cắt mép trên)
  // khung ngang: nhóm hình chiếm khoảng 55–65 % bề ngang như hình mẫu đo được, không để hình nhỏ trôi giữa khoảng trống
  const iconSize = compact ? shortSide * 0.36 : mode === 'count' ? shortSide * (isLandscape ? 0.3 : 0.5) : mode === 'single' ? shortSide * (isLandscape ? 0.44 : 0.5) : count === 2 ? shortSide * (isLandscape ? 0.36 : 0.36) : shortSide * (isLandscape ? 0.28 : 0.26);
  const icon = (item, i) => {
    // hình vào trước từ khoá LEAD_FRAMES khung để rõ hẳn đúng lúc từ được nói; nhãn theo sau 3 khung
    const startFrame = relativeFrame(item.at) - LEAD_FRAMES, motion = enter(mode, i, frame, startFrame, shortSide);
    const dim = mode === 'versus' && item.good === false ? 0.55 : 1;
    const labelMotion = reveal(frame, startFrame + 3, {distance: iconSize * 0.06, direction: 'up'});
    return (
      <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: iconSize * 0.12, opacity: motion.opacity * dim, transform: motion.transform}}>
        {/* ô biểu tượng: thẻ đặc bo góc khoảng 3 % cạnh ngắn, bóng mềm lệch xuống; không vòng nét đứt, không phát sáng */}
        <div style={{position: 'relative', width: iconSize, height: iconSize, borderRadius: Math.max(iconSize * 0.14, shortSide * CARD_RADIUS_RATIO), background: COLORS.card,
          border: `2px solid ${COLORS.line}`, boxSizing: 'border-box', boxShadow: cardShadow(shortSide, COLORS.shadowRgb, COLORS.shadowOpacity)}}>
          <div style={{position: 'absolute', left: iconSize * 0.2, top: iconSize * 0.2}}>
            <Icon name={item.icon} size={iconSize * 0.6} at={startFrame} stroke={iconSize > 400 ? 2.6 : 3} />
          </div>
          {mode === 'versus' && typeof item.good === 'boolean' && <Mark good={item.good} size={iconSize} motion={reveal(frame, startFrame + 12, {kind: 'pop'})} />}
        </div>
        {item.label && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: Math.round(iconSize * (count > 2 ? 0.22 : 0.18)), lineHeight: 1.1, paddingTop: '0.1em', color: COLORS.text,
          textTransform: COLORS.headingCase, letterSpacing: 1, textAlign: 'center', maxWidth: iconSize * 1.4, ...labelMotion}}>{item.label}</div>}
      </div>
    );
  };
  // số chạy (count): đúng con số người nói, chạy trong `dur` giây từ `at`
  let numberElement = null;
  if (mode === 'count' && counter) {
    const startFrame = relativeFrame(counter.at) - LEAD_FRAMES, durationFrames = Math.round((counter.duration || 0.5) * fps);   // số chạy đuôi dài khoảng 15 khung
    const value = Math.round(interpolate(frame, [startFrame, startFrame + durationFrames], [counter.from || 0, counter.to], {...clampOptions, easing: (x) => 1 - Math.pow(1 - x, 3)}));
    numberElement = (
      <div style={{display: 'flex', alignItems: 'baseline', gap: shortSide * 0.02, ...reveal(frame, startFrame, {kind: 'pop'})}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: shortSide * (isLandscape ? 0.17 : 0.3), lineHeight: 1, color: COLORS.accent,
          fontVariantNumeric: 'tabular-nums'}}>{value.toLocaleString('vi-VN')}</div>
        {counter.unit && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: shortSide * (isLandscape ? 0.06 : 0.08), color: COLORS.text, textTransform: COLORS.headingCase}}>{counter.unit}</div>}
      </div>
    );
  }
  const first = items.length ? relativeFrame(items[0].at) : 0;
  const row = mode === 'flow' || mode === 'versus' || mode === 'list';
  // list 4–5 hình ở khung dọc: lưới 2 cột (một cột tràn khỏi vùng vẽ — vlog VF3 2026-11-05); khung ngang / ≤ 3 hình: một hàng
  const grid = mode === 'list' && !isLandscape && count > 3;
  return (
    <AbsoluteFill style={{opacity: exitOpacity}}>
      {surface && backgroundStyle && <SceneBackground />}
      {surface && !backgroundStyle && <AbsoluteFill style={{background: COLORS.background}} />}
      <div style={{position: 'absolute', left: videoWidth * 0.06, right: videoWidth * 0.06, top: compact ? videoHeight * 0.115 : videoHeight * (isLandscape ? 0.12 : 0.1), height: compact ? videoHeight * 0.235 : videoHeight * (isLandscape ? 0.68 : 0.46), display: 'flex', flexDirection: 'column',
        alignItems: 'center', justifyContent: 'center', gap: shortSide * 0.05}}>
        {numberElement}
        <div style={{display: 'flex', flexDirection: row ? 'row' : 'column', flexWrap: mode === 'list' ? 'wrap' : 'nowrap', alignItems: 'center',
          justifyContent: 'center', gap: shortSide * 0.035, ...(grid ? {width: iconSize * 2.7 + shortSide * 0.035, rowGap: shortSide * 0.02} : {})}}>
          {items.map((item, i) => (
            <React.Fragment key={i}>
              {mode === 'flow' && i > 0 && <Arrow size={iconSize * 0.32} draw={ease(frame, relativeFrame(item.at) - LEAD_FRAMES - 10, relativeFrame(item.at) - LEAD_FRAMES)} />}
              {mode === 'versus' && i > 0 && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: iconSize * 0.22, color: COLORS.muted,
                ...reveal(frame, relativeFrame(item.at) - LEAD_FRAMES - 4, {kind: 'pop'})}}>VS</div>}
              {icon(item, i)}
            </React.Fragment>
          ))}
        </div>
        {label && <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: shortSide * 0.018}}>
          {/* nét gạch vẽ trước, chữ nhãn hiện sau (luật nét trước, số sau) */}
          <div style={{width: shortSide * 0.12 * ease(frame, first + 6, first + 16), height: 6, borderRadius: 3, background: COLORS.accent}} />
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: shortSide * (isLandscape ? 0.08 : 0.085), lineHeight: 1.1, paddingTop: '0.1em', color: COLORS.text,
            textTransform: COLORS.headingCase, textAlign: 'center', ...reveal(frame, first + 14, {distance: shortSide * 0.025})}}>{label}</div>
        </div>}
      </div>
    </AbsoluteFill>
  );
};
