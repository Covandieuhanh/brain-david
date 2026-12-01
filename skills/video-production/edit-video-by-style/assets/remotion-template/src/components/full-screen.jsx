// Cảnh toàn màn hình (thay hẳn hình người nói, tiếng vẫn chạy).
// Mọi nội dung nằm trong vùng an toàn x 70–900, y 210–1420; phần ngoài chỉ có nền.
import React from 'react';
import {enterExit, progress, EASE} from '../library/motion';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, SAFE, SAFE_WIDTH, ease, inOut, popSpring, relativeFrame} from '../theme';
import {Eyebrow} from './overlay';
import {Pictogram} from '../library/icons';
import CAPTIONS from '../captions.js';
import {FULL_ORIGIN, FULL_SCALE, IS_PODCAST, VIETNAMESE_LINE_METRICS, aboveGap} from '../podcast-frame';
import {SceneBackground, useBackground} from '../library/scene-background';

export const FullShell = ({children, hold, keepVideoClear}) => {   // hold: không mờ ra ở cuối (màn chốt kết thúc video)
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  // vào: mờ nhoè → nét, đuôi dài; ra: ngắn hơn ~40 %, tăng tốc, mờ nhoè (thư viện hình motion.js)
  const motionStyle = enterExit(frame, hold ? 1e9 : duration, {enter: 9, exit: 5, blurAmount: 12});
  return (
    <AbsoluteFill style={keepVideoClear ? undefined : {opacity: motionStyle.opacity, filter: motionStyle.filter, transform: `scale(${1.03 - 0.03 * progress(frame, 0, 14, EASE.camera)})`}}>
      <SceneBackground />
      {!useBackground().backgroundStyle && (COLORS.paper
        // nền giấy Sang Huỳnh: sáng ở giữa, tối dần ra mép, lưới chấm rất mờ (đo khung 12:48)
        ? <><AbsoluteFill style={{background: `radial-gradient(ellipse 70% 65% at 50% 42%, ${COLORS.card}, ${COLORS.background} 60%, ${COLORS.surface})`}} />
          <AbsoluteFill style={{backgroundImage: `radial-gradient(rgba(${COLORS.lightRgb},0.07) 1.3px, transparent 1.6px)`, backgroundSize: '30px 30px'}} /></>
        : <AbsoluteFill style={{backgroundImage: `linear-gradient(${COLORS.line} 2px, transparent 2px), linear-gradient(90deg, ${COLORS.line} 2px, transparent 2px)`,
          backgroundSize: '120px 120px', opacity: 0.35, maskImage: 'radial-gradient(circle at 50% 45%, black, transparent 75%)'}} />)}
      {IS_PODCAST ? <AbsoluteFill style={{transform: `scale(${FULL_SCALE})`, transformOrigin: FULL_ORIGIN}}>{children}</AbsoluteFill> : children}
    </AbsoluteFill>
  );
};

const Dots = ({filled, total = 12, y = 1374}) => (
  <div style={{position: 'absolute', top: y, left: SAFE.left, display: 'flex', gap: 12}}>
    {Array.from({length: total}).map((_, i) => (
      <div key={i} style={{width: i < filled ? 36 : 14, height: 14, borderRadius: 7,
        background: i < filled ? COLORS.accent : COLORS.dim, transition: 'none'}} />
    ))}
  </div>
);

// ---------- Dồn dập từng nghề, có ảnh ----------
// total: tổng số mục để đếm "05 / 12" (mặc định = số lớn nhất trong items); counter: false = bỏ số đếm + chấm
export const Montage = ({start, eyebrow, items, total = Math.max(...items.map((item) => item.number || 0)), counter = true}) => {
  const frame = useCurrentFrame();
  const appearFrames = items.map((item) => relativeFrame(item.at, start));
  let activeIndex = 0;
  appearFrames.forEach((appearFrame, i) => { if (frame >= appearFrame) activeIndex = i; });
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 240, left: SAFE.left, width: SAFE_WIDTH}}>
        <Eyebrow style={{opacity: ease(frame, 2, 12)}}>{eyebrow}</Eyebrow>
      </div>
      {items.map((item, i) => {
        if (i < activeIndex - 1 || i > activeIndex) return null;
        const localFrame = frame - appearFrames[i];
        const popProgress = popSpring(localFrame, 0, {damping: 20, stiffness: 160, mass: 0.7});
        const leaving = i < activeIndex ? ease(frame - appearFrames[activeIndex], 0, 8) : 0;
        return (
          <React.Fragment key={i}>
            {counter && <div style={{position: 'absolute', top: 280, left: SAFE.left, display: 'flex', alignItems: 'baseline', gap: 14,
              opacity: (1 - leaving)}}>
              <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 150, lineHeight: 1, color: 'transparent',
                WebkitTextStroke: `4px ${COLORS.accent}`, transform: `translateY(${(1 - popProgress) * 60}px)`}}>
                {String(item.number).padStart(2, '0')}
              </div>
              <div style={{fontFamily: HEAD, fontWeight: 700, fontSize: 56, color: COLORS.dim}}>/ {total}</div>
            </div>}
            <div style={{position: 'absolute', top: 440, left: SAFE.left, width: SAFE_WIDTH, height: 570, borderRadius: 40,
              overflow: 'hidden', boxShadow: '0 40px 100px rgba(0,0,0,0.6)', border: `2px solid ${COLORS.line}`,
              opacity: Math.min(1, popProgress * 1.5) * (1 - leaving),
              transform: `translateX(${(1 - popProgress) * 260 - leaving * 160}px) rotate(${(1 - popProgress) * 4}deg) scale(${0.92 + 0.08 * popProgress})`}}>
              {item.icon ? <Pictogram name={item.icon} width={SAFE_WIDTH} height={570} at={appearFrames[i]} />   // không ảnh: biểu tượng vẽ dần
                : <Img src={staticFile(`images/${item.photo}`)} style={{width: '100%', height: '100%', objectFit: 'cover',
                transform: `scale(${1.15 - ease(localFrame, 0, 90) * 0.1})`}} />}
              <AbsoluteFill style={{background: 'linear-gradient(transparent 55%, rgba(0,0,0,0.55))'}} />
            </div>
            {/* Chữ dưới khung ảnh: cách mép ảnh 34 px; dòng nhỏ (kicker) rồi chữ to — chừa aboveGap cho dấu chồng của chữ to */}
            <div style={{position: 'absolute', top: 1044, left: SAFE.left, width: SAFE_WIDTH, opacity: 1 - leaving}}>
              {item.kicker && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 38, lineHeight: 1.3, color: COLORS.accent,
                opacity: ease(localFrame, 2, 12)}}>{item.kicker}</div>}
              {(() => {
                const size = item.label.length > 11 ? 92 : 120;
                return (
                  <div style={{overflow: 'hidden', paddingTop: size * VIETNAMESE_LINE_METRICS.top, paddingBottom: size * VIETNAMESE_LINE_METRICS.bottom,
                    marginTop: (item.kicker ? aboveGap(size) : 0) - size * VIETNAMESE_LINE_METRICS.top, marginBottom: -size * VIETNAMESE_LINE_METRICS.bottom}}>
                    <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: size, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight + VIETNAMESE_LINE_METRICS.gap,
                      color: COLORS.text, textTransform: 'uppercase', transform: `translateY(${(1 - popSpring(localFrame, 3)) * 110}%)`}}>
                      {item.label}
                    </div>
                  </div>
                );
              })()}
            </div>
          </React.Fragment>
        );
      })}
      {counter && !CAPTIONS.length && <Dots filled={items[activeIndex].number} total={total} />}   {/* có phụ đề: chừa đáy */}
    </FullShell>
  );
};

// ---------- Tổng kết 12 nghề ----------
export const Recap = ({start, jobs, subtitle, subtitleAt}) => {
  const frame = useCurrentFrame();
  const shownCount = Math.max(1, Math.round(ease(frame, 4, 40) * jobs.length));
  const subtitleProgress = ease(frame, relativeFrame(subtitleAt, start), relativeFrame(subtitleAt, start) + 12);
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 240, left: SAFE.left, width: SAFE_WIDTH, textAlign: 'center'}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 280, lineHeight: 0.9, color: COLORS.text}}>{shownCount}</div>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 96, letterSpacing: 16, color: COLORS.accent, marginTop: 6}}>{'NGHỀ'}</div>
      </div>
      <div style={{position: 'absolute', top: 650, left: SAFE.left, width: SAFE_WIDTH, display: 'flex', flexWrap: 'wrap', gap: 16, justifyContent: 'center'}}>
        {jobs.map((job, i) => {
          const popProgress = popSpring(frame, 6 + i * 3);
          return (
            <div key={job} style={{padding: '16px 26px', borderRadius: 999, border: `2px solid ${i === jobs.length - 1 ? COLORS.accent : COLORS.line}`,
              background: 'rgba(255,255,255,0.05)', fontFamily: BODY, fontWeight: 600, fontSize: 34, color: COLORS.text,
              opacity: Math.min(1, popProgress * 1.4), transform: `translateY(${(1 - popProgress) * 40}px) scale(${0.8 + 0.2 * popProgress})`}}>{job}</div>
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 1150, left: SAFE.left, width: SAFE_WIDTH, textAlign: 'center', fontFamily: BODY, fontWeight: 600,
        fontSize: 46, lineHeight: 1.35, color: COLORS.muted, opacity: subtitleProgress, transform: `translateY(${(1 - subtitleProgress) * 20}px)`}}>
        {subtitle}
      </div>
    </FullShell>
  );
};

// ---------- Các nghề hội tụ về một điểm chung ----------
export const Converge = ({start, jobs, mergeAt, outputs}) => {
  const frame = useCurrentFrame();
  const mergeProgress = ease(frame, relativeFrame(mergeAt, start) - 20, relativeFrame(mergeAt, start) + 4);
  const centerX = SAFE.left + SAFE_WIDTH / 2, centerY = 640, radiusX = 210, radiusY = 280;
  const core = popSpring(frame, relativeFrame(mergeAt, start) - 4);
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 240, left: SAFE.left, width: SAFE_WIDTH, textAlign: 'center'}}>
        <Eyebrow style={{opacity: ease(frame, 2, 12)}}>{'TẤT CẢ NHỮNG NGHỀ ĐÃ LÀM'}</Eyebrow>
      </div>
      {jobs.map((job, i) => {
        // 2 cột x 6 hàng, so le nhẹ cho tự nhiên
        const col = i % 2, row = Math.floor(i / 2);
        const popProgress = popSpring(frame, 2 + i * 2);
        const x = interpolate(mergeProgress, [0, 1], [centerX + (col ? 1 : -1) * (radiusX - (row % 2) * 30), centerX]);
        const y = interpolate(mergeProgress, [0, 1], [centerY - radiusY + row * (radiusY * 2 / 5), centerY]);
        return (
          <div key={job} style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, -50%) scale(${(0.6 + 0.4 * popProgress) * (1 - 0.7 * mergeProgress)})`,
            opacity: Math.min(1, popProgress * 1.4) * (1 - mergeProgress), padding: '12px 22px', borderRadius: 999, whiteSpace: 'nowrap',
            border: `2px solid ${COLORS.line}`, background: 'rgba(255,255,255,0.06)', fontFamily: BODY, fontWeight: 600, fontSize: 34, color: COLORS.text}}>
            {job}
          </div>
        );
      })}
      <div style={{position: 'absolute', left: centerX, top: centerY, width: 340, height: 340, borderRadius: 170,
        transform: `translate(-50%, -50%) scale(${core})`, background: COLORS.accent,
        boxShadow: `0 0 80px rgba(${COLORS.accentRgb},0.6)`, display: 'flex', alignItems: 'center', justifyContent: 'center',
        textAlign: 'center'}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 80, lineHeight: 0.95, color: COLORS.background}}>ĐIỂM<br />CHUNG</div>
      </div>
      <div style={{position: 'absolute', top: 1010, left: SAFE.left, width: SAFE_WIDTH}}>
        {outputs.map((output, i) => {
          const appearFrame = relativeFrame(output.at, start);
          const popProgress = popSpring(frame, appearFrame);
          const last = i === outputs.length - 1;
          return (
            <div key={output.label} style={{display: 'flex', alignItems: 'center', gap: 22, padding: '16px 0',
              borderTop: `2px solid ${COLORS.line}`, opacity: Math.min(1, popProgress * 1.4), transform: `translateX(${(1 - popProgress) * -60}px)`}}>
              <svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke={COLORS.accent} strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round">
                <path d="M5 12h14M13 6l6 6-6 6" /></svg>
              <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: last ? 76 : 88, lineHeight: 1,
                color: last ? COLORS.accent : COLORS.text}}>{output.label}</div>
            </div>
          );
        })}
      </div>
    </FullShell>
  );
};

// ---------- Siêu cao thủ một nghề so với biết mỗi thứ một chút (thời đại AI) ----------
export const Master = ({start, masterAt, shallowAt, aiAt, replaceAt}) => {
  const frame = useCurrentFrame();
  const masterFrame = relativeFrame(masterAt, start), shallowFrame = relativeFrame(shallowAt, start), aiFrame = relativeFrame(aiAt, start), replaceFrame = relativeFrame(replaceAt, start);
  const tall = popSpring(frame, masterFrame + 4, {damping: 22, stiffness: 90, mass: 1});
  const aiProgress = popSpring(frame, aiFrame);
  const gray = ease(frame, aiFrame + 4, aiFrame + 16);
  const strike = ease(frame, replaceFrame, replaceFrame + 12);
  const base = 1180;
  const small = [130, 95, 145, 110, 80, 135, 100, 120];
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 240, left: SAFE.left, width: SAFE_WIDTH}}>
        <Eyebrow style={{opacity: ease(frame, masterFrame, masterFrame + 10)}}>THÀ LÀM</Eyebrow>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 104, lineHeight: 1, color: COLORS.text, marginTop: 10,
          opacity: ease(frame, masterFrame + 2, masterFrame + 14)}}>{'MASTER MỘT NGHỀ'}</div>
      </div>
      {/* cột cao thủ */}
      <div style={{position: 'absolute', left: 90, bottom: 1920 - base, width: 200, height: 680 * tall, borderRadius: '28px 28px 0 0',
        background: `linear-gradient(${COLORS.accent}, ${COLORS.accentDeep})`, boxShadow: `0 0 ${40 + 30 * strike}px rgba(${COLORS.accentRgb},${0.35 + 0.3 * strike})`}} />
      <div style={{position: 'absolute', left: 90, top: base + 24, width: 260, fontFamily: BODY, fontWeight: 700, fontSize: 36,
        color: COLORS.text, opacity: tall}}>{'Siêu cao thủ'}<br /><span style={{color: COLORS.accent}}>{'1 nghề'}</span></div>
      {/* nhiều cột thấp */}
      {small.map((barHeight, i) => {
        const popProgress = popSpring(frame, shallowFrame + i * 2);
        return <div key={i} style={{position: 'absolute', left: 380 + i * 60, bottom: 1920 - base, width: 40, height: barHeight * popProgress,
          borderRadius: '12px 12px 0 0', background: interpolate(gray, [0, 1], [0, 1]) > 0.5 ? COLORS.dim : COLORS.text,
          opacity: 1 - 0.4 * strike}} />;
      })}
      <div style={{position: 'absolute', left: 380, top: base + 24, width: 480, fontFamily: BODY, fontWeight: 700, fontSize: 36,
        color: COLORS.muted, opacity: ease(frame, shallowFrame, shallowFrame + 10)}}>{'Biết mỗi thứ'}<br />{'một chút'}</div>
      <div style={{position: 'absolute', left: 370, top: base - 180, width: 500, height: 8, background: COLORS.accent, borderRadius: 4,
        transformOrigin: 'left center', transform: `rotate(-14deg) scaleX(${strike})`}} />
      {/* AI */}
      <div style={{position: 'absolute', left: 560, top: 600, width: 180, height: 180, borderRadius: 36, border: `4px solid ${COLORS.accent}`,
        background: COLORS.background, display: 'flex', alignItems: 'center', justifyContent: 'center',
        opacity: Math.min(1, aiProgress * 1.3), transform: `translateY(${(1 - aiProgress) * -120}px) scale(${0.7 + 0.3 * aiProgress})`,
        boxShadow: `0 0 60px rgba(${COLORS.accentRgb},0.4)`}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 104, color: COLORS.accent}}>AI</div>
      </div>
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: 1316, textAlign: 'center', fontFamily: HEAD, fontWeight: 800,
        fontSize: 84, color: COLORS.accent, opacity: strike, transform: `translateY(${(1 - strike) * 30}px)`}}>
        {'DỄ BỊ THAY THẾ'}
      </div>
    </FullShell>
  );
};

// ---------- Các thế hệ chồng lên nhau như tầng nhà + số năm ----------
// layers[{label, at}] (dưới lên trên), years: '50–60', yearsAt, eyebrow
export const Generations = ({start, eyebrow, layers, years, yearsAt, unit = 'NĂM'}) => {
  const frame = useCurrentFrame();
  const yearsProgress = popSpring(frame, relativeFrame(yearsAt, start));
  const baseWidth = 620, layerHeight = 150, base = 1000;
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 240, left: SAFE.left, width: SAFE_WIDTH}}>
        <Eyebrow style={{opacity: ease(frame, 2, 12)}}>{eyebrow}</Eyebrow>
      </div>
      {layers.map((layer, i) => {
        const popProgress = popSpring(frame, relativeFrame(layer.at, start), {damping: 18, stiffness: 150, mass: 0.8});
        const layerWidth = baseWidth - i * 80;
        const last = i === layers.length - 1;
        return (
          <div key={i} style={{position: 'absolute', left: SAFE.left + (SAFE_WIDTH - layerWidth) / 2, top: base - (i + 1) * (layerHeight + 16), width: layerWidth, height: layerHeight,
            borderRadius: 22, background: last ? COLORS.accent : 'rgba(255,255,255,0.07)', border: `2px solid ${last ? COLORS.accent : COLORS.line}`,
            display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: Math.min(1, popProgress * 1.4),
            transform: `translateY(${(1 - popProgress) * -160}px)`}}>
            <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 76, letterSpacing: 2, color: last ? COLORS.background : COLORS.text}}>{layer.label}</div>
          </div>
        );
      })}
      <div style={{position: 'absolute', top: base, left: SAFE.left, width: SAFE_WIDTH, height: 10, borderRadius: 5, background: COLORS.dim}} />
      <div style={{position: 'absolute', top: base + 40, left: SAFE.left, width: SAFE_WIDTH, textAlign: 'center',
        opacity: Math.min(1, yearsProgress * 1.4), transform: `scale(${0.8 + 0.2 * yearsProgress})`}}>
        <span style={{fontFamily: HEAD, fontWeight: 800, fontSize: 170, lineHeight: 1, color: COLORS.text}}>{years}</span>
        <span style={{fontFamily: HEAD, fontWeight: 800, fontSize: 80, color: COLORS.accent, marginLeft: 18}}>{unit}</span>
      </div>
    </FullShell>
  );
};

// ---------- Xây từng bước: móng → tầng một → tầng hai ----------
// steps[{number, label, at}] — bước 1 là móng (rộng, thấp), các bước sau là tầng chồng lên
export const Build = ({start, eyebrow, steps}) => {
  const frame = useCurrentFrame();
  let activeIndex = 0;
  steps.forEach((step, i) => { if (frame >= relativeFrame(step.at, start)) activeIndex = i; });
  const current = steps[activeIndex];
  const currentProgress = popSpring(frame, relativeFrame(current.at, start));
  const base = 1010, centerX = SAFE.left + SAFE_WIDTH / 2;
  return (
    <FullShell>
      <div style={{position: 'absolute', top: 240, left: SAFE.left, width: SAFE_WIDTH}}>
        <Eyebrow style={{opacity: ease(frame, 2, 12)}}>{eyebrow}</Eyebrow>
        <div key={activeIndex} style={{marginTop: 12, opacity: Math.min(1, currentProgress * 1.4), transform: `translateY(${(1 - currentProgress) * 30}px)`}}>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 96, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, color: COLORS.accent}}>BƯỚC {current.n}</div>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 104, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight + VIETNAMESE_LINE_METRICS.gap, color: COLORS.text, textTransform: 'uppercase',
            marginTop: aboveGap(104) - 104 * (VIETNAMESE_LINE_METRICS.lineHeight - 1)}}>{current.label}</div>
        </div>
      </div>
      {steps.map((step, i) => {
        const popProgress = popSpring(frame, relativeFrame(step.at, start), {damping: 18, stiffness: 140, mass: 0.8});
        const isBase = i === 0;
        const blockWidth = isBase ? 700 : 520, blockHeight = isBase ? 90 : 170;
        const top = isBase ? base - blockHeight : base - 90 - i * (170 + 12);
        const active = i === activeIndex;
        return (
          <div key={i} style={{position: 'absolute', left: centerX - blockWidth / 2, top, width: blockWidth, height: blockHeight, borderRadius: isBase ? 12 : 18,
            background: active ? COLORS.accent : isBase ? COLORS.dim : 'rgba(255,255,255,0.08)',
            border: `2px solid ${active ? COLORS.accent : COLORS.line}`, opacity: Math.min(1, popProgress * 1.4),
            transform: `translateY(${(1 - popProgress) * -140}px)`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 20}}>
            {!isBase && [0, 1, 2].map((windowIndex) => <div key={windowIndex} style={{width: 90, height: 80, borderRadius: 10,
              background: active ? 'rgba(13,13,16,0.25)' : 'rgba(255,255,255,0.08)'}} />)}
            {isBase && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 32, letterSpacing: 4, color: active ? COLORS.background : COLORS.muted}}>MÓNG</div>}
          </div>
        );
      })}
      <div style={{position: 'absolute', top: base, left: SAFE.left, width: SAFE_WIDTH, height: 10, borderRadius: 5, background: COLORS.dim}} />
    </FullShell>
  );
};
