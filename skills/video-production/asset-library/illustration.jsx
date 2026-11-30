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
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, ease} from './design-tokens';
import {Icon} from './icons';
import {SceneBackground, useBackground} from './scene-background';

const clampOptions = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const Arrow = ({size, opacity, flip}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={COLORS.accent} strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"
    style={{opacity, transform: flip ? 'scaleX(-1)' : 'none'}}><path d="M4 12h15M13 6l6 6-6 6" strokeDasharray="30" strokeDashoffset={30 * (1 - opacity)} /></svg>
);
const Mark = ({good, size, opacity}) => (
  <div style={{position: 'absolute', right: -size * 0.08, top: -size * 0.08, width: size * 0.34, height: size * 0.34, borderRadius: size, opacity,
    background: good ? COLORS.good : COLORS.bad, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${opacity})`,
    boxShadow: `0 0 30px ${good ? 'rgba(61,220,132,0.5)' : 'rgba(255,77,77,0.5)'}`}}>
    <svg width={size * 0.22} height={size * 0.22} viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="3.4" strokeLinecap="round">
      {good ? <path d="M5 12.5l4.5 4.5L19 7.5" /> : <path d="M6 6l12 12M18 6L6 18" />}</svg>
  </div>
);

// KIỂU VÀO theo ý của câu (khối 07 — không để mọi cảnh cùng "trồi lên"): 1 hình = phóng tại chỗ · nhân quả = đi theo hướng đọc ·
// so sánh = hai phía tiến vào · danh sách = trồi lên lần lượt. Hình đã vào là ĐỨNG YÊN (không lơ lửng, không vòng xoay).
const enter = (mode, i, progress, iconSize) => {
  const offset = (1 - progress) * iconSize * 0.22;
  if (mode === 'flow') return `translateX(${-offset}px)`;
  if (mode === 'versus') return `translateX(${i === 0 ? -offset : offset}px)`;
  if (mode === 'list') return `translateY(${offset}px)`;
  return `scale(${0.82 + 0.18 * progress})`;
};

export const Illustration = ({mode = 'single', items = [], label = '', counter = null, start = 0, lengthInFrames, compact = false, surface = true}) => {   // surface=false: không vẽ nền (lồng trong bố cục Layout)   // compact: chừa giữa khung cho chữ chính
  const frame = useCurrentFrame();
  const {fps, width: videoWidth, height: videoHeight, durationInFrames} = useVideoConfig();
  const lengthFrames = lengthInFrames || durationInFrames;
  const relativeFrame = (seconds) => Math.round(((seconds ?? start) - start) * fps);
  const isLandscape = videoWidth > videoHeight, shortSide = Math.min(videoWidth, videoHeight);
  const {backgroundStyle} = useBackground();
  const fadeOut = interpolate(frame, [lengthFrames - 5, lengthFrames], [1, 0], clampOptions);   // ra ngắn hơn vào ~40% (vào 8 khung · ra 5 khung)
  const count = Math.max(1, items.length);
  // khung ngang (podcast 1920×1080): hình nhỏ hơn để cả dấu ✓/✗ + nhãn nằm gọn trong vùng vẽ (2026-11-05: bản cũ bị cắt mép trên)
  const iconSize = compact ? shortSide * 0.36 : mode === 'count' ? shortSide * (isLandscape ? 0.22 : 0.5) : mode === 'single' ? shortSide * (isLandscape ? 0.34 : 0.5) : count === 2 ? shortSide * (isLandscape ? 0.26 : 0.36) : shortSide * (isLandscape ? 0.2 : 0.24);
  const icon = (item, i) => {
    const startFrame = relativeFrame(item.at), progress = spring({frame: frame - startFrame, fps, config: {damping: 14, stiffness: 150, mass: 0.7}});
    const dim = mode === 'versus' && item.good === false ? 0.55 : 1;
    return (
      <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: iconSize * 0.1, opacity: Math.min(1, progress * 1.3) * dim,
        transform: enter(mode, i, progress, iconSize)}}>
        <div style={{position: 'relative', width: iconSize, height: iconSize}}>
          <svg width={iconSize} height={iconSize} style={{position: 'absolute', inset: 0}}>
            <circle cx={iconSize / 2} cy={iconSize / 2} r={iconSize * 0.47} fill={`rgba(${COLORS.accentRgb},0.07)`} stroke={COLORS.accent} strokeOpacity={0.32} strokeWidth={2}
              strokeDasharray={`${iconSize * 0.06} ${iconSize * 0.05}`} />
          </svg>
          <div style={{position: 'absolute', left: iconSize * 0.18, top: iconSize * 0.18, filter: `drop-shadow(0 0 22px rgba(${COLORS.accentRgb},0.45))`}}>
            <Icon name={item.icon} size={iconSize * 0.64} at={startFrame} stroke={iconSize > 400 ? 2.6 : 3} />
          </div>
          {mode === 'versus' && typeof item.good === 'boolean' && <Mark good={item.good} size={iconSize} opacity={ease(frame, startFrame + 14, startFrame + 22)} />}
        </div>
        {item.label && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: Math.round(iconSize * (count > 2 ? 0.2 : 0.16)), color: COLORS.text,
          textTransform: COLORS.headingCase, letterSpacing: 1, opacity: ease(frame, startFrame + 8, startFrame + 16), textAlign: 'center', maxWidth: iconSize * 1.3}}>{item.label}</div>}
      </div>
    );
  };
  // số chạy (count): đúng con số người nói, chạy trong `dur` giây từ `at`
  let numberElement = null;
  if (mode === 'count' && counter) {
    const startFrame = relativeFrame(counter.at), durationFrames = Math.round((counter.duration || 1.2) * fps);
    const value = Math.round(interpolate(frame, [startFrame, startFrame + durationFrames], [counter.from || 0, counter.to], {...clampOptions, easing: (x) => 1 - Math.pow(1 - x, 3)}));
    numberElement = (
      <div style={{display: 'flex', alignItems: 'baseline', gap: shortSide * 0.02, opacity: ease(frame, startFrame, startFrame + 6)}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: shortSide * (isLandscape ? 0.17 : 0.3), lineHeight: 1, color: COLORS.accent,
          fontVariantNumeric: 'tabular-nums', textShadow: `0 0 60px rgba(${COLORS.accentRgb},0.35)`}}>{value.toLocaleString('vi-VN')}</div>
        {counter.unit && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: shortSide * (isLandscape ? 0.06 : 0.08), color: COLORS.text, textTransform: COLORS.headingCase}}>{counter.unit}</div>}
      </div>
    );
  }
  const first = items.length ? relativeFrame(items[0].at) : 0;
  const row = mode === 'flow' || mode === 'versus' || mode === 'list';
  // list 4–5 hình ở khung dọc: lưới 2 cột (một cột tràn khỏi vùng vẽ — vlog VF3 2026-11-05); khung ngang / ≤ 3 hình: một hàng
  const grid = mode === 'list' && !isLandscape && count > 3;
  return (
    <AbsoluteFill style={{opacity: Math.min(ease(frame, 0, 8), fadeOut)}}>
      {surface && backgroundStyle && <SceneBackground />}
      {surface && !backgroundStyle && <AbsoluteFill style={{background: COLORS.background}} />}
      {surface && !backgroundStyle && <AbsoluteFill style={{background: `radial-gradient(circle at 50% ${isLandscape ? 42 : 38}%, rgba(${COLORS.accentRgb},0.2), transparent 60%)`}} />}
      <div style={{position: 'absolute', left: videoWidth * 0.06, right: videoWidth * 0.06, top: compact ? videoHeight * 0.115 : videoHeight * (isLandscape ? 0.12 : 0.1), height: compact ? videoHeight * 0.235 : videoHeight * (isLandscape ? 0.68 : 0.46), display: 'flex', flexDirection: 'column',
        alignItems: 'center', justifyContent: 'center', gap: shortSide * 0.05}}>
        {numberElement}
        <div style={{display: 'flex', flexDirection: row ? 'row' : 'column', flexWrap: mode === 'list' ? 'wrap' : 'nowrap', alignItems: 'center',
          justifyContent: 'center', gap: shortSide * 0.035, ...(grid ? {width: iconSize * 2.7 + shortSide * 0.035, rowGap: shortSide * 0.02} : {})}}>
          {items.map((item, i) => (
            <React.Fragment key={i}>
              {mode === 'flow' && i > 0 && <Arrow size={iconSize * 0.32} opacity={ease(frame, relativeFrame(item.at) - 6, relativeFrame(item.at) + 4)} />}
              {mode === 'versus' && i > 0 && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: iconSize * 0.22, color: COLORS.muted,
                opacity: ease(frame, relativeFrame(item.at) - 6, relativeFrame(item.at))}}>VS</div>}
              {icon(item, i)}
            </React.Fragment>
          ))}
        </div>
        {label && <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: shortSide * 0.018,
          opacity: ease(frame, first + 10, first + 20), transform: `translateY(${(1 - ease(frame, first + 10, first + 20)) * 20}px)`}}>
          <div style={{width: shortSide * 0.12 * ease(frame, first + 12, first + 26), height: 6, borderRadius: 3, background: COLORS.accent}} />
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: shortSide * (isLandscape ? 0.07 : 0.085), lineHeight: 1.1, paddingTop: '0.1em', color: COLORS.text,
            textTransform: COLORS.headingCase, textAlign: 'center'}}>{label}</div>
        </div>}
      </div>
    </AbsoluteFill>
  );
};
