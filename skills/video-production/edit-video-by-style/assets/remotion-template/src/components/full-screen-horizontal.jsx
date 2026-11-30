// Cảnh toàn màn hình bản NGANG 1920×1080, thiết kế toàn khung (podcast ngang — không chia cột).
// Cùng props với bản dọc (full-screen.jsx); Root tự chọn bản này khi khung ngang. Nội dung trong x 96–1824, y 54–790
// (dưới 790 là phụ đề + thanh thời gian). recap/converge/master chưa có bản ngang → đừng dùng ở khung ngang.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {BODY, COLORS, HEAD, ease, popSpring, relativeFrame} from '../theme';
import {Eyebrow} from './overlay';
import {FullShell} from './full-screen';
import {Pictogram} from '../library/icons';
import {PODCAST_FRAME, VIETNAMESE_LINE_METRICS, aboveGap} from '../podcast-frame';

const fit = (text, width, maximum) => Math.min(maximum, Math.floor(width / (Math.max(1, text.length) * 0.46)));

// ---------- Danh sách có ảnh: ảnh lớn trái, số đếm + nhãn phải ----------
export const MontageHorizontal = ({start, eyebrow, items, total = Math.max(...items.map((item) => item.number || 0)), counter = true}) => {
  const frame = useCurrentFrame();
  const appearFrames = items.map((item) => relativeFrame(item.at, start));
  let activeIndex = 0;
  appearFrames.forEach((appearFrame, i) => { if (frame >= appearFrame) activeIndex = i; });
  const rightColumnX = 1170, rightColumnWidth = PODCAST_FRAME.right - rightColumnX;
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 70, left: PODCAST_FRAME.left}}><Eyebrow style={{opacity: ease(frame, 2, 12)}}>{eyebrow}</Eyebrow></div>
      {items.map((item, i) => {
        if (i < activeIndex - 1 || i > activeIndex) return null;
        const localFrame = frame - appearFrames[i];
        const popProgress = popSpring(localFrame, 0, {damping: 20, stiffness: 160, mass: 0.7});
        const leaving = i < activeIndex ? ease(frame - appearFrames[activeIndex], 0, 8) : 0;
        return (
          <React.Fragment key={i}>
            <div style={{position: 'absolute', top: 130, left: PODCAST_FRAME.left, width: 1020, height: 640, borderRadius: 40, overflow: 'hidden',
              boxShadow: '0 40px 100px rgba(0,0,0,0.6)', border: `2px solid ${COLORS.line}`, opacity: Math.min(1, popProgress * 1.5) * (1 - leaving),
              transform: `translateY(${(1 - popProgress) * 120 - leaving * 80}px) rotate(${(1 - popProgress) * -3}deg) scale(${0.92 + 0.08 * popProgress})`}}>
              {item.icon ? <Pictogram name={item.icon} width={1020} height={640} at={appearFrames[i]} />   // không ảnh: biểu tượng vẽ dần
                : <Img src={staticFile(`images/${item.photo}`)} style={{width: '100%', height: '100%', objectFit: 'cover',
                transform: `scale(${1.15 - ease(localFrame, 0, 90) * 0.1})`}} />}
            </div>
            <div style={{position: 'absolute', left: rightColumnX, width: rightColumnWidth, top: 170, opacity: 1 - leaving}}>
              {counter && <div style={{display: 'flex', alignItems: 'baseline', gap: 14, marginBottom: 30, transform: `translateY(${(1 - popProgress) * 40}px)`}}>
                <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 150, lineHeight: 1, color: 'transparent', WebkitTextStroke: `4px ${COLORS.accent}`}}>
                  {String(item.number).padStart(2, '0')}</div>
                <div style={{fontFamily: HEAD, fontWeight: 700, fontSize: 56, color: COLORS.dim}}>/ {total}</div>
              </div>}
              {item.kicker && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 40, color: COLORS.accent, marginBottom: 8, opacity: ease(localFrame, 2, 12)}}>{item.kicker}</div>}
              <div style={{overflow: 'hidden', paddingTop: fit(item.label, rightColumnWidth, 150) * VIETNAMESE_LINE_METRICS.top, paddingBottom: fit(item.label, rightColumnWidth, 150) * VIETNAMESE_LINE_METRICS.bottom,
                marginTop: (item.kicker ? aboveGap(fit(item.label, rightColumnWidth, 150)) : 0) - fit(item.label, rightColumnWidth, 150) * VIETNAMESE_LINE_METRICS.top}}>   {/* chừa chỗ dấu chồng dưới kicker */}
                <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: fit(item.label, rightColumnWidth, 150), lineHeight: VIETNAMESE_LINE_METRICS.lineHeight + VIETNAMESE_LINE_METRICS.gap, color: COLORS.text,
                  textTransform: 'uppercase', transform: `translateY(${(1 - popSpring(localFrame, 3)) * 110}%)`}}>{item.label}</div>
              </div>
            </div>
          </React.Fragment>
        );
      })}
    </FullShell>
  );
};

// ---------- Các lớp chồng lên nhau (trái) + chữ lớn (phải) ----------
export const GenerationsHorizontal = ({start, eyebrow, layers, years, yearsAt, unit = 'NĂM'}) => {
  const frame = useCurrentFrame();
  const yearsProgress = popSpring(frame, relativeFrame(yearsAt, start));
  const base = 740, centerX = 560, layerHeight = 140;
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 70, left: PODCAST_FRAME.left}}><Eyebrow style={{opacity: ease(frame, 2, 12)}}>{eyebrow}</Eyebrow></div>
      {layers.map((layer, i) => {
        const popProgress = popSpring(frame, relativeFrame(layer.at, start), {damping: 18, stiffness: 150, mass: 0.8});
        const layerWidth = 760 - i * 90, isLast = i === layers.length - 1;
        return (
          <div key={i} style={{position: 'absolute', left: centerX - layerWidth / 2, top: base - (i + 1) * (layerHeight + 16), width: layerWidth, height: layerHeight, borderRadius: 22,
            background: isLast ? COLORS.accent : 'rgba(255,255,255,0.07)', border: `2px solid ${isLast ? COLORS.accent : COLORS.line}`,
            display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: Math.min(1, popProgress * 1.4), transform: `translateY(${(1 - popProgress) * -160}px)`}}>
            <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 72, letterSpacing: 2, color: isLast ? COLORS.background : COLORS.text}}>{layer.label}</div>
          </div>
        );
      })}
      <div style={{position: 'absolute', top: base, left: centerX - 420, width: 840, height: 10, borderRadius: 5, background: COLORS.dim}} />
      <div style={{position: 'absolute', left: 1080, width: PODCAST_FRAME.right - 1080, top: 300, opacity: Math.min(1, yearsProgress * 1.4),
        transform: `translateX(${(1 - yearsProgress) * 60}px)`}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: fit(String(years), PODCAST_FRAME.right - 1080, 200), lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, color: COLORS.text}}>{years}</div>
        {unit && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 90, color: COLORS.accent, marginTop: 10}}>{unit}</div>}
      </div>
    </FullShell>
  );
};

// ---------- Xây từng bước: công trình trái, BƯỚC n + nhãn phải ----------
export const BuildHorizontal = ({start, eyebrow, steps}) => {
  const frame = useCurrentFrame();
  let activeIndex = 0;
  steps.forEach((step, i) => { if (frame >= relativeFrame(step.at, start)) activeIndex = i; });
  const current = steps[activeIndex];
  const currentProgress = popSpring(frame, relativeFrame(current.at, start));
  const base = 760, centerX = 560, rightColumnX = 1080, rightColumnWidth = PODCAST_FRAME.right - rightColumnX;
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 70, left: PODCAST_FRAME.left}}><Eyebrow style={{opacity: ease(frame, 2, 12)}}>{eyebrow}</Eyebrow></div>
      {steps.map((step, i) => {
        const popProgress = popSpring(frame, relativeFrame(step.at, start), {damping: 18, stiffness: 140, mass: 0.8});
        const isBase = i === 0, blockWidth = isBase ? 780 : 580, blockHeight = isBase ? 80 : 150;
        const top = isBase ? base - blockHeight : base - 80 - i * (150 + 12);
        const active = i === activeIndex;
        return (
          <div key={i} style={{position: 'absolute', left: centerX - blockWidth / 2, top, width: blockWidth, height: blockHeight, borderRadius: isBase ? 12 : 18,
            background: active ? COLORS.accent : isBase ? COLORS.dim : 'rgba(255,255,255,0.08)', border: `2px solid ${active ? COLORS.accent : COLORS.line}`,
            opacity: Math.min(1, popProgress * 1.4), transform: `translateY(${(1 - popProgress) * -140}px)`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 22}}>
            {!isBase && [0, 1, 2].map((windowIndex) => <div key={windowIndex} style={{width: 100, height: 72, borderRadius: 10, background: active ? 'rgba(13,13,16,0.25)' : 'rgba(255,255,255,0.08)'}} />)}
            {isBase && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 30, letterSpacing: 4, color: active ? COLORS.background : COLORS.muted}}>MÓNG</div>}
          </div>
        );
      })}
      <div style={{position: 'absolute', top: base, left: centerX - 460, width: 920, height: 10, borderRadius: 5, background: COLORS.dim}} />
      <div key={activeIndex} style={{position: 'absolute', left: rightColumnX, width: rightColumnWidth, top: 260, opacity: Math.min(1, currentProgress * 1.4), transform: `translateY(${(1 - currentProgress) * 30}px)`}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 110, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight + VIETNAMESE_LINE_METRICS.gap, color: COLORS.accent}}>BƯỚC {current.n}</div>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: fit(current.label, rightColumnWidth, 120), lineHeight: VIETNAMESE_LINE_METRICS.lineHeight + VIETNAMESE_LINE_METRICS.gap, color: COLORS.text, textTransform: 'uppercase', marginTop: aboveGap(fit(current.label, rightColumnWidth, 120)) - fit(current.label, rightColumnWidth, 120) * (VIETNAMESE_LINE_METRICS.lineHeight - 1)}}>{current.label}</div>
      </div>
    </FullShell>
  );
};
