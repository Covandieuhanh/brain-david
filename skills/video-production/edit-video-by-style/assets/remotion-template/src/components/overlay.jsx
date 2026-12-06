// Lớp phủ nền trong suốt: tên người nói, chữ to, thẻ thông tin.
// Tất cả nằm gọn trong vùng an toàn: x 70–900, y 985–1420 (dưới mặt, trên phần tiêu đề của nền tảng).
import React, {createContext, useContext} from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, HEAD, SAFE, SAFE_WIDTH, ease, inOut, popSpring, relativeFrame} from '../theme';
import {VIETNAMESE_LINE_METRICS, aboveGap} from '../podcast-frame';
import BRAND from '../library/brand.json';
import {CornerMark} from '../library/corner-mark';
import {Pictogram} from '../library/icons';
import {cardShadow, leave, reveal} from '../library/motion';

const Arrow = ({size = 30, color = COLORS.accent}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="2.4"
    strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
);

export const Eyebrow = ({children, style}) => (
  <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 26, letterSpacing: 4, color: COLORS.accent, ...style}}>
    {children}
  </div>
);

// Nền tối sau chữ do Place (layout.js) vẽ toàn khung — lớp phủ bị thu nhỏ nên nền vẽ ở đây sẽ thành một ô lộ mép;
// khung ngang pillar thì nền hai bên đã tối sẵn. Giữ chỗ gọi <Scrim /> để component mới viết theo cùng mẫu.
const Scrim = () => null;

// ---------- DẤU KÊNH (người dùng chốt 2026-11-04): ● DAVID │ chủ đề — CÙNG kiểu ở cả 4 loại video (Hud của chế độ ghép) ----------
// brand.json = một nguồn tên kênh. Video 1 người: captions.jsx đặt ở góc trên vùng an toàn; podcast: đầu sân khấu (stage.jsx).
export const BrandMark = ({topic, style}) => <CornerMark topic={topic} style={style} />;   // một bản: asset-library/corner-mark.jsx

// ---------- Tên người nói ----------
export const LowerThird = ({name, role}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const opacity = inOut(frame, duration, 12, 10);
  const bar = ease(frame, 4, 22);
  return (
    <AbsoluteFill style={{opacity}}>
      <Scrim />
      <div style={{position: 'absolute', left: SAFE.left, top: 1150}}>
        <div style={{width: 420 * bar, height: 6, background: COLORS.accent, borderRadius: 3}} />
        <div style={{overflow: 'hidden', marginTop: aboveGap(130) - 130 * VIETNAMESE_LINE_METRICS.top, paddingTop: 130 * VIETNAMESE_LINE_METRICS.top, paddingBottom: 130 * VIETNAMESE_LINE_METRICS.bottom, marginBottom: -130 * VIETNAMESE_LINE_METRICS.bottom}}>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 130, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, color: COLORS.text,
            letterSpacing: 4, transform: `translateY(${(1 - popSpring(frame, 6)) * 110}%)`}}>{name}</div>
        </div>
        <div style={{fontFamily: BODY, fontWeight: 500, fontSize: 40, color: COLORS.muted, marginTop: 8,
          opacity: ease(frame, 16, 28), transform: `translateX(${(1 - ease(frame, 16, 30)) * -30}px)`}}>{role}</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- Chữ to nhấn mạnh (kinetic typography) ----------
export const Kinetic = ({lines}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const opacity = inOut(frame, duration, 6, 10);
  const words = lines.map((line) => line.split(' '));
  let wordCounter = 0;
  const lineDone = 6 + words.flat().length * 3;
  // Cỡ lớn nhất để dòng dài nhất không xuống hàng (chữ cô đặc in hoa có dấu ≈ 0,46 em/ký tự)
  const size = Math.min(120, Math.floor(SAFE_WIDTH / (Math.max(...lines.map((line) => line.length)) * 0.46)));
  return (
    <AbsoluteFill style={{opacity}}>
      <Scrim />
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: 1040}}>
        {words.map((lineWords, lineIndex) => (
          <div key={lineIndex} style={{display: 'flex', flexWrap: 'wrap', gap: '0 24px', marginTop: lineIndex ? size * VIETNAMESE_LINE_METRICS.gap : 0}}>
            {lineWords.map((word, wordIndex) => {
              const progress = popSpring(frame, 2 + (wordCounter++) * 3, {damping: 18, stiffness: 170, mass: 0.6});
              return (
                <div key={wordIndex} style={{overflow: 'hidden',   // chừa chỗ cho dấu chồng/dấu nặng theo cỡ chữ (VN, podcast-frame.js)
                  paddingTop: size * VIETNAMESE_LINE_METRICS.top, marginTop: -size * VIETNAMESE_LINE_METRICS.top, paddingBottom: size * VIETNAMESE_LINE_METRICS.bottom, marginBottom: -size * VIETNAMESE_LINE_METRICS.bottom}}>
                  <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: size, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, color: COLORS.text,
                    textShadow: '0 6px 30px rgba(0,0,0,0.45)',
                    transform: `translateY(${(1 - progress) * 105}%)`}}>{word}</div>
                </div>
              );
            })}
          </div>
        ))}
        <div style={{height: 9, marginTop: 28, borderRadius: 5, background: COLORS.accent,
          width: `${ease(frame, lineDone, lineDone + 14) * 80}%`}} />
      </div>
    </AbsoluteFill>
  );
};

// ---------- Mở đầu (hook) — 3 giây đầu: nói ngay video về cái gì ----------
// Hiện từ khung đầu tiên (không để màn hình trống lúc người xem quyết định lướt hay ở lại):
// tiêu đề đập vào (phóng 1,25 → 1), nhãn chủ đề trượt vào, dòng nhấn có nền màu quét qua.
// lines: 2 dòng in hoa, ≤ 4 từ/dòng; accentLine: dòng tô màu nhấn (mặc định dòng cuối)
export const Hook = ({eyebrow, lines, accentLine = lines.length - 1}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const progress = popSpring(frame, 0, {damping: 14, stiffness: 190, mass: 0.6});
  const exitProgress = ease(frame, duration - 8, duration, 0, 1, Easing.in(Easing.cubic));
  // Cỡ chữ lớn nhất mà dòng dài nhất vẫn nằm trên MỘT dòng (chữ cô đặc in hoa có dấu ≈ 0,46 em/ký tự — đổi font thì đo lại)
  const size = Math.min(118, Math.floor((SAFE_WIDTH - 30) / (Math.max(...lines.map((line) => line.length)) * 0.46)));
  const flash = interpolate(frame, [0, 4], [0.15, 0], {extrapolateRight: 'clamp'});
  const lineStyle = {fontFamily: HEAD, fontWeight: 800, fontSize: size, lineHeight: 1.08, whiteSpace: 'nowrap',
    padding: `${size * 0.26}px 14px ${size * 0.24}px`};   // ô màu bọc trọn dấu chồng + dấu nặng
  return (
    <AbsoluteFill style={{opacity: 1 - exitProgress}}>
      <Scrim />
      <AbsoluteFill style={{background: '#fff', opacity: flash}} />
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: SAFE.overlayTop + 10,
        transform: `translateY(${exitProgress * 40}px)`}}>
        {/* KHUÔN TIÊU ĐỀ CHUNG (người dùng chốt 2026-11-04, cả 4 loại video — giống Title của chế độ ghép): dòng nhỏ cam → gạch cam →
            chữ cô đặc in hoa trắng, dòng nhấn màu cam */}
        {eyebrow && (
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 30, letterSpacing: 4, color: COLORS.accent, textShadow: '0 4px 20px rgba(0,0,0,0.5)',
            transform: `translateX(${(1 - ease(frame, 0, 8)) * -60}px)`, opacity: ease(frame, 0, 6)}}>{eyebrow}</div>
        )}
        <div style={{width: 420 * ease(frame, 2, 16), height: 6, borderRadius: 3, background: COLORS.accent, marginTop: 14}} />
        <div style={{marginTop: 18, transform: `scale(${1.25 - 0.25 * progress})`, transformOrigin: 'left center', opacity: 0.8 + 0.2 * progress, marginLeft: -14}}>
          {lines.map((line, i) => {
            const isAccent = i === accentLine;
            const wipe = ease(frame, 5 + i * 3, 15 + i * 3);
            return (
              <div key={i} style={{position: 'relative', display: 'table', marginTop: i ? size * 0.06 : 0}}>   {/* ô màu đã có đệm cho dấu → khe nhỏ */}
                <div style={{...lineStyle, color: COLORS.text, textShadow: '0 6px 30px rgba(0,0,0,0.5)'}}>{line}</div>
                {isAccent && (   // dòng nhấn: chữ cam quét dần từ trái sang (khuôn chung — không còn ô nền màu)
                  <div style={{...lineStyle, position: 'absolute', inset: 0, color: COLORS.accent, textShadow: '0 6px 30px rgba(0,0,0,0.5)',
                    clipPath: `inset(0 ${(1 - wipe) * 100}% 0 0)`}}>{line}</div>
                )}
              </div>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- Thẻ thông tin ----------
// Thẻ toàn cảnh (full-screen-card.jsx) bật cờ này → khung thẻ vẽ trong dòng chảy (không định vị tuyệt đối ở dải lớp phủ)
export const CardInline = createContext(false);

const CardShell = ({children}) => {
  const inline = useContext(CardInline);
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  // thẻ hiện đặc trong 2 khung rồi trượt lên 32 điểm ảnh trong 8 khung (khoảng 3 % cạnh ngắn); ra trong 5 khung, nhanh hơn vào (library/motion.js)
  const motion = reveal(frame, 0, {distance: 32, direction: 'up'});
  const exitOpacity = leave(frame, duration, 5);
  const shadow = cardShadow(1080, COLORS.shadowRgb, COLORS.shadowOpacity);
  if (inline) return (
    <div style={{width: '100%', boxSizing: 'border-box', background: COLORS.card, border: `2px solid ${COLORS.line}`, borderRadius: 36,
      padding: '32px 40px 34px', boxShadow: shadow, ...motion}}>{children}</div>
  );
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: SAFE.overlayTop, boxSizing: 'border-box',
        maxHeight: SAFE.bottom - SAFE.overlayTop, overflow: 'hidden',
        background: COLORS.card, border: `2px solid ${COLORS.line}`, borderRadius: 36, padding: '32px 40px 34px',
        boxShadow: shadow, opacity: motion.opacity * exitOpacity, transform: motion.transform}}>
        {children}
      </div>
    </AbsoluteFill>
  );
};

const Footer = ({text, at, style}) => {
  const frame = useCurrentFrame();
  if (useContext(CardInline) === 'min') return null;   // thẻ toàn cảnh có quote: chỉ giữ hình động + nhãn
  const opacity = ease(frame, at, at + 10);
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: 12, marginTop: 22, opacity,
      transform: `translateX(${(1 - opacity) * -24}px)`, ...style}}>
      <Arrow />
      <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 36, color: COLORS.accent}}>{text}</div>
    </div>
  );
};

const Title = ({children, size = 60}) => useContext(CardInline) === 'min' ? null : (
  <div style={{fontFamily: BODY, fontWeight: 700, fontSize: size, color: COLORS.text, lineHeight: 1.15, marginTop: 8}}>
    {children}
  </div>
);

export const Card = ({start, ...props}) => {
  const frame = useCurrentFrame();
  const isMinimal = useContext(CardInline) === 'min';   // thẻ toàn cảnh có quote: bỏ chữ phụ lặp lại câu nói (note, pill)
  const toSceneFrame = (absoluteSeconds) => relativeFrame(absoluteSeconds, start);
  const variants = {
    year: () => {
      const from = Math.round(interpolate(frame, [toSceneFrame(props.toAt), toSceneFrame(props.toAt) + 30], [props.to, props.from], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
      const span = ease(frame, toSceneFrame(props.fromAt), toSceneFrame(props.fromAt) + 14);
      return (<>
        <Eyebrow>{props.eyebrow}</Eyebrow>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 24}}>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 160, lineHeight: 1, color: COLORS.text}}>{from}</div>
          <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 40, color: COLORS.muted, opacity: span}}>→ {props.to}</div>
        </div>
        <div style={{position: 'relative', height: 12, background: COLORS.line, borderRadius: 6, marginTop: 14}}>
          <div style={{position: 'absolute', inset: 0, width: `${span * 100}%`, background: COLORS.accent, borderRadius: 6}} />
        </div>
        <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: BODY, fontSize: 28,
          color: COLORS.muted, marginTop: 10, opacity: span}}>
          <span>{props.from}</span><span style={{color: COLORS.text, fontWeight: 700}}>{props.to - props.from} năm đi làm</span><span>{props.to}</span>
        </div>
        <Footer text={props.footer} at={toSceneFrame(props.footerAt)} />
      </>);
    },
    job: () => (
      <div style={{display: 'flex', gap: 32, alignItems: 'center'}}>
        <div style={{width: 300, height: 300, borderRadius: 24, overflow: 'hidden', flexShrink: 0}}>
          {props.icon ? <Pictogram name={props.icon} width={300} height={300} at={4} />   // không ảnh: biểu tượng vẽ dần
            : <Img src={staticFile(`images/${props.photo}`)} style={{width: '100%', height: '100%', objectFit: 'cover',
            transform: `scale(${1.12 - ease(frame, 0, 120) * 0.08})`}} />}
        </div>
        <div>
          <Eyebrow>{props.eyebrow}</Eyebrow>
          <Title size={56}>{props.title}</Title>
          <Footer text={props.footer} at={toSceneFrame(props.footerAt)} style={{alignItems: 'flex-start'}} />
        </div>
      </div>
    ),
    marketing: () => {
      const points = [[0, 150], [100, 130], [200, 140], [300, 95], [400, 105], [500, 60], [600, 66], [730, 16]];
      const pathLength = 1000;
      const draw = ease(frame, 10, 50);
      const path = points.map(([x, y], i) => `${i ? 'L' : 'M'}${x} ${y}`).join(' ');
      return (<>
        <Eyebrow>{props.eyebrow}</Eyebrow>
        <Title size={60}>{props.title}</Title>
        <svg width="740" height="170" viewBox="-10 0 750 170" style={{marginTop: 16, overflow: 'visible'}}>
          {[40, 90, 140].map((y) => <line key={y} x1="0" x2="740" y1={y} y2={y} stroke={COLORS.line} strokeWidth="2" />)}
          {points.map(([x], i) => {
            const barHeight = (26 + i * 15) * popSpring(frame, 8 + i * 3);
            return <rect key={i} x={x - 16} y={165 - barHeight} width="32" height={barHeight} rx="7" fill={COLORS.accentSoft} />;
          })}
          <path d={path} fill="none" stroke={COLORS.accent} strokeWidth="7" strokeLinejoin="round" strokeLinecap="round"
            strokeDasharray={pathLength} strokeDashoffset={pathLength * (1 - draw)} />
          <circle cx="730" cy="16" r={11 * ease(frame, 48, 56)} fill={COLORS.accent} />
        </svg>
        <Footer text={props.footer} at={toSceneFrame(props.footerAt)} />
      </>);
    },
    years4: () => (<>
      <Eyebrow>{props.eyebrow}</Eyebrow>
      <div style={{display: 'flex', alignItems: 'baseline', gap: 20}}>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 190, lineHeight: 1, color: COLORS.text}}>
          {Math.max(1, Math.round(ease(frame, 4, 34) * props.value))}
        </div>
        <div style={{fontFamily: HEAD, fontWeight: 700, fontSize: 90, color: COLORS.accent}}>{props.unit}</div>
      </div>
      <div style={{display: 'flex', gap: 12, marginTop: 10}}>
        {[0, 1, 2, 3].map((i) => (
          <div key={i} style={{flex: 1, height: 14, borderRadius: 7, background: COLORS.line, overflow: 'hidden'}}>
            <div style={{height: '100%', width: `${ease(frame, 4 + i * 8, 12 + i * 8) * 100}%`, background: COLORS.accent}} />
          </div>
        ))}
      </div>
      <Footer text={props.footer} at={toSceneFrame(props.footerAt)} />
    </>),
    daily: () => {
      const radius = 88, circumference = 2 * Math.PI * radius;
      const fill = ease(frame, 6, 70);
      const pill = popSpring(frame, toSceneFrame(props.pillAt));
      return (<>
        <div style={{display: 'flex', alignItems: 'center', gap: 36}}>
          <svg width="220" height="220" viewBox="0 0 220 220" style={{flexShrink: 0}}>
            <circle cx="110" cy="110" r={radius} stroke={COLORS.line} strokeWidth="18" fill="none" />
            <circle cx="110" cy="110" r={radius} stroke={COLORS.accent} strokeWidth="18" fill="none" strokeLinecap="round"
              strokeDasharray={circumference} strokeDashoffset={circumference * (1 - 0.22 * fill)} transform="rotate(-90 110 110)" />
            <circle cx="110" cy="110" r="8" fill={COLORS.text} />
            <line x1="110" y1="110" x2="110" y2="66" stroke={COLORS.text} strokeWidth="9" strokeLinecap="round" />
            <line x1="110" y1="110" x2="110" y2="50" stroke={COLORS.accent} strokeWidth="5" strokeLinecap="round"
              transform={`rotate(${fill * 79} 110 110)`} />
          </svg>
          <div>
            <Eyebrow>{props.eyebrow}</Eyebrow>
            <Title size={56}>{props.title}</Title>
          </div>
        </div>
        {!isMinimal && <div style={{display: 'inline-flex', alignItems: 'center', gap: 14, marginTop: 24, padding: '14px 26px',
          borderRadius: 999, background: COLORS.accentSoft, border: `2px solid ${COLORS.accent}`,
          opacity: Math.min(1, pill * 1.3), transform: `scale(${0.85 + 0.15 * pill})`, transformOrigin: 'left center'}}>
          {props.icon !== false && (   // chuông tắt ("không ai làm phiền"); icon: false để bỏ
            <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke={COLORS.accent} strokeWidth="2.2" strokeLinecap="round">
              <path d="M18 8a6 6 0 0 0-9.33-5M6.26 6.26A6 6 0 0 0 6 8c0 7-3 9-3 9h14M13.73 21a2 2 0 0 1-3.46 0M3 3l18 18" />
            </svg>
          )}
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 32, letterSpacing: 3, color: COLORS.accent}}>{props.pill}</div>
        </div>}
      </>);
    },
    steps: () => (<>
      <Eyebrow>{props.eyebrow}</Eyebrow>
      <div style={{marginTop: 8}}>
        {props.steps.map((step, i) => {
          // dòng chưa được nói thì chưa chiếm chỗ, thẻ lớn dần (David góp ý 01/12/2026); dòng hiện đặc trước từ khoá 2 khung rồi trượt từ trái; vòng số nảy rồi tô cam (library/motion.js)
          const startFrame = toSceneFrame(step.at) - 2;
          if (frame < startFrame - 1) return null;
          const check = ease(frame, startFrame + 6, startFrame + 10);
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 26, padding: '16px 0',
              borderBottom: i < props.steps.length - 1 && frame >= toSceneFrame(props.steps[i + 1].at) - 3 ? `2px solid ${COLORS.line}` : 'none',
              ...reveal(frame, startFrame, {distance: 28, direction: 'right'})}}>
              <div style={{width: 84, height: 84, borderRadius: 42, flexShrink: 0, display: 'flex', alignItems: 'center', ...reveal(frame, startFrame + 2, {kind: 'pop'}),
                justifyContent: 'center', background: check > 0.5 ? COLORS.accent : 'transparent', border: `3px solid ${COLORS.accent}`,
                fontFamily: HEAD, fontWeight: 800, fontSize: String(step.number ?? i + 1).length > 1 ? 38 : 50, color: check > 0.5 ? COLORS.background : COLORS.muted}}>{step.number ?? i + 1}</div>
              <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 60, lineHeight: 1.15, color: COLORS.text}}>{step.text}</div>
            </div>
          );
        })}
      </div>
    </>),
    // Hai dòng so sánh trước/sau: rows[{tag, title, note, at, highlighted}]
    versus: () => (<>
      <Eyebrow>{props.eyebrow}</Eyebrow>
      <div style={{marginTop: 10}}>
        {props.rows.map((row, i) => {
          const startFrame = toSceneFrame(row.at) - 2;   // dòng chưa được nói thì chưa chiếm chỗ; hiện đặc rồi trượt từ trái
          if (frame < startFrame - 1) return null;
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 24, padding: '16px 0',
              borderBottom: i < props.rows.length - 1 && frame >= toSceneFrame(props.rows[i + 1].at) - 3 ? `2px solid ${COLORS.line}` : 'none',
              ...reveal(frame, startFrame, {distance: 28, direction: 'right'})}}>
              <div style={{width: 190, flexShrink: 0, fontFamily: BODY, fontWeight: 700, fontSize: 34, letterSpacing: 2,
                color: row.highlighted ? COLORS.accent : COLORS.muted}}>{row.tag}</div>
              <div>
                <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 72, lineHeight: 1, color: COLORS.text}}>{row.title}</div>
                {!isMinimal && <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 44, marginTop: 8, color: row.highlighted ? COLORS.accent : COLORS.muted}}>{row.note}</div>}
              </div>
            </div>
          );
        })}
      </div>
    </>),
    // Các mốc tuổi bật lần lượt + nhãn gạch: ages[{value, at}], unit, pill, pillAt
    ages: () => {
      const pill = popSpring(frame, toSceneFrame(props.pillAt));
      return (<>
        <Eyebrow>{props.eyebrow}</Eyebrow>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 30, marginTop: 6}}>
          {props.ages.map((age, i) => {
            const appear = popSpring(frame, toSceneFrame(age.at));
            return <div key={i} style={{fontFamily: HEAD, fontWeight: 800, fontSize: 150, lineHeight: 1,
              color: i === props.ages.length - 1 ? COLORS.accent : COLORS.text, opacity: Math.min(1, appear * 1.4),
              transform: `translateY(${(1 - appear) * 40}px)`}}>{age.value}</div>;
          })}
          <div style={{fontFamily: HEAD, fontWeight: 700, fontSize: 64, color: COLORS.muted, opacity: ease(frame, toSceneFrame(props.ages[0].at), toSceneFrame(props.ages[0].at) + 10)}}>{props.unit}</div>
        </div>
        {!isMinimal && <div style={{display: 'inline-flex', alignItems: 'center', gap: 14, marginTop: 22, padding: '14px 26px',
          borderRadius: 999, background: COLORS.accentSoft, border: `2px solid ${COLORS.accent}`,
          opacity: Math.min(1, pill * 1.3), transform: `scale(${0.85 + 0.15 * pill})`, transformOrigin: 'left center'}}>
          <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke={COLORS.accent} strokeWidth="2.8" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg>
          <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 34, letterSpacing: 2, color: COLORS.accent}}>{props.pill}</div>
        </div>}
      </>);
    },
    // Trích một câu: eyebrow, title, footer
    quote: () => (<>
      <Eyebrow>{props.eyebrow}</Eyebrow>
      <Title size={58}>{props.title}</Title>
      <Footer text={props.footer} at={toSceneFrame(props.footerAt)} />
    </>),
    early: () => {
      const earlyProgress = ease(frame, 6, 40), lateProgress = ease(frame, toSceneFrame(props.secondAt), toSceneFrame(props.secondAt) + 30);
      return (<>
        <Eyebrow>{props.eyebrow}</Eyebrow>
        <Title size={54}>{props.title}</Title>
        <svg width="740" height="200" viewBox="0 0 740 200" style={{marginTop: 16}}>
          <line x1="0" x2="740" y1="192" y2="192" stroke={COLORS.line} strokeWidth="3" />
          <path d="M0 192 C 230 186, 410 120, 730 14" fill="none" stroke={COLORS.accent} strokeWidth="8" strokeLinecap="round"
            strokeDasharray="900" strokeDashoffset={900 * (1 - earlyProgress)} />
          <path d="M380 192 C 510 188, 620 165, 730 125" fill="none" stroke={COLORS.dim} strokeWidth="6" strokeLinecap="round"
            strokeDasharray="450" strokeDashoffset={450 * (1 - lateProgress)} />
          <text x="0" y="160" fill={COLORS.accent} opacity={earlyProgress} style={{fontFamily: BODY, fontWeight: 700, fontSize: 30}}>Tìm sớm</text>
          <text x="470" y="160" fill={COLORS.muted} opacity={lateProgress} style={{fontFamily: BODY, fontWeight: 600, fontSize: 30}}>Tìm muộn</text>
        </svg>
      </>);
    },
  };
  return <CardShell>{variants[props.variant]()}</CardShell>;
};

// ---------- NHÃN SỐ DANH SÁCH (David duyệt 2026-11-04, học BS Tùng / Huỳnh Duy Khương: mỗi ý một nhãn đúng lúc nói) ----------
// {type: 'listItem', start, end, props: {number: 3, of: 10, text: 'Tránh xa thức ăn nhanh'}} — text là cụm việc viết gọn, trọn ý, đúng lời người nói,
// 2,5–4 s mỗi ý; vẽ trong dải lớp phủ (Place lo vị trí, không che mặt). `of` tuỳ chọn (hiện "3/10" nhỏ để người xem chờ tới cuối).
export const ListItem = ({number, of, text}) => {
  const frame = useCurrentFrame();
  const {durationInFrames: duration} = useVideoConfig();
  const opacity = inOut(frame, duration, 5, 8);
  const progress = popSpring(frame, 0, {damping: 14, stiffness: 190, mass: 0.6});
  const size = Math.min(92, Math.floor((SAFE_WIDTH - 200) / (Math.max(8, text.length) * 0.46)));
  return (
    <AbsoluteFill style={{opacity}}>
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: 1110, display: 'flex', alignItems: 'center', gap: 26}}>
        <div style={{flex: '0 0 auto', width: 150, height: 150, borderRadius: 75, background: COLORS.accent, display: 'flex', alignItems: 'center',
          justifyContent: 'center', transform: `scale(${progress})`, boxShadow: cardShadow(1080, COLORS.shadowRgb, COLORS.shadowOpacity)}}>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 104, lineHeight: 1, color: COLORS.background, paddingTop: 8}}>{n}</div>
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 6, transform: `translateX(${(1 - ease(frame, 2, 12)) * 30}px)`}}>
          {of && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: 34, color: COLORS.accent}}>{number}/{of}</div>}
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: size, lineHeight: VIETNAMESE_LINE_METRICS.lineHeight, color: COLORS.text, textTransform: 'uppercase',
            textShadow: '0 6px 30px rgba(0,0,0,0.55)', paddingTop: size * VIETNAMESE_LINE_METRICS.top * 0.5}}>{text}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
