import React, {createContext, useContext, useEffect, useState} from 'react';
import {AbsoluteFill, Audio, Easing, Freeze, OffthreadVideo, Sequence, continueRender, delayRender,
  interpolate, random, spring, staticFile, useCurrentFrame} from 'remotion';
import {FONT_CHECKS} from './fonts';
import * as editDecisionList from './cut-list';
import {CALL_TO_ACTION, FPS, HEIGHT, MUSIC, OVERLAYS, SEGMENTS, SOUND_EFFECTS, SUBTITLES, TOTAL, WIDTH, secondsToFrames} from './cut-list';
import {CAPTION_STYLE, ShortLine, highlight} from './library/caption-styles';
import LIFT from './layer-lift.js';
import GUARD from './protection.js';
import PROFILE from './profile.json';
import {Illustration} from './library/illustration';
import {BackgroundContext} from './library/scene-background';   // nền cảnh 'grain' (19/11/2026)
import {Diagram} from './library/diagram';   // sơ đồ nói thay lời + ảnh khung bo góc (khối 07)   // cảnh minh hoạ toàn màn hình — 2 trạng thái (khối 07, thư viện dùng chung)
import {holdEnds} from './library/hold-scene';   // giữ cảnh ≥ 1,2 s sau chữ cuối (khối 07, hồ sơ chung illustration_scene.hold_after_seconds)
// 2 TRẠNG THÁI (hồ sơ two_states): lớp chữ đè người (pow, chips, location, nameCard, replay, pointer, callout) tự vẽ toàn màn hình
// ≤ full_screen_max_seconds; ngoại lệ: thẻ tít mở đầu (pow bắt đầu < 0,5 s) và `keep: true`. Tít ghim tắt.
const TWO_STATES = !!PROFILE.two_states;
const CONVERTIBLE_TYPES = new Set(['pow', 'chips', 'nameCard', 'replay', 'pointer', 'callout']);   // hồ sơ tham số (create-montage.sh / highlight-cut-list.py chép vào)
const CAPTION_PROFILE = PROFILE.captions || {};   // lớp phủ tự chuyển toàn màn hình khi che người (protect-overlay.py)
import DEFAULT_CALL_TO_ACTION, {CALL_TO_ACTION_ICONS, CALL_TO_ACTION_TICK} from './library/call-to-action.js';
import {Icon} from './library/icons';
import BRAND from './library/brand.json';
import {YoutubeEndScreen} from './library/youtube-end-screen';
import {EndCardBody} from './library/end-screen-body';
import {frame, isShortVertical} from './library/brand-identity';   // bộ nhận diện chung: vùng an toàn, dấu góc, thanh thời gian (David chốt 08/11/2026)
import {CornerMark} from './library/corner-mark';
import {TimelineBar} from './library/timeline-bar';   // ruột thẻ cuối dùng chung (khối 08)   // màn kết YouTube 15–20 s (chép từ remotion-template, một nguồn)   // bộ nhận diện David (một nguồn với chế độ 1 video, podcast, highlight)   // biểu tượng nét vẽ dần — chép từ remotion-template (một nguồn với chế độ 1 video)   // câu màn chốt — chép từ remotion-template (một nguồn với chế độ 1 video)

// ===== Phong cách (token) — mặc định: thẻ tối, nhấn cam, chữ cô đặc in hoa trồi lên (bộ nhận diện đã duyệt).
// Có video mẫu/dự án cũ → đổi COLORS, HEADING_FONT, BODY_FONT (+ fonts.js) theo style.md; component giữ nguyên ngôn ngữ chuyển động. =====
import {COLORS} from './brand';   // màu nhận diện chung (brand.js) — biểu tượng vẽ (icons.jsx) cùng đọc
const HEADING_FONT = '"Barlow Condensed", sans-serif';
const BODY_FONT = '"Be Vietnam Pro", sans-serif';
const FRAME_LAYOUT = frame(WIDTH, HEIGHT);
const SAFE = FRAME_LAYOUT.safe;
const SAFE_WIDTH = WIDTH - SAFE.left - SAFE.right;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const popSpring = (currentFrame, at = 0, springConfiguration = {damping: 16, stiffness: 140, mass: 0.7}) => spring({frame: currentFrame - at, fps: FPS, config: springConfiguration});
const ease = (currentFrame, startFrame, endFrame, fromValue = 0, toValue = 1, easing = Easing.out(Easing.cubic)) => interpolate(currentFrame, [startFrame, endFrame], [fromValue, toValue], {...clamp, easing});
const inOut = (currentFrame, total, fadeInLength = 10, fadeOutLength = 8) => Math.min(ease(currentFrame, 0, fadeInLength), ease(currentFrame, total - fadeOutLength, total, 1, 0, Easing.in(Easing.cubic)));
const SHADOW = '0 6px 30px rgba(0,0,0,0.45)';

// ===== HIGHLIGHT (skill cut-highlights) — vlog thường không khai báo nên mọi thứ dưới đây tắt =====
// HIGHLIGHTS = {sourceDuration}: thanh của CẢ tập gốc ở đáy + chip tua ở các đoạn `jump` (đoạn đứng hình ~0,4 s giữa hai câu trích).
// TONE = [[từ, đến, 'calm' | 'lively']] giây timeline — 'calm' (tâm sự, nỗi đau): không chớp trắng, chuyển cảnh tối dần
// không vệt quét/tiếng vút, chữ to hiện chậm, màu dịu; 'lively' (mặc định): như game show.
const HIGHLIGHTS = editDecisionList.HIGHLIGHTS || null;
const TONE = editDecisionList.TONE || [];
const toneAt = (seconds) => (TONE.find(([rangeStart, rangeEnd]) => seconds >= rangeStart && seconds < rangeEnd) || [0, 0, 'lively'])[2];
// THANH THỜI GIAN (David chốt 08/11/2026): mọi loại video đều có, kể cả clip ngắn. HIGHLIGHTS.bar → thanh của cả tập gốc (SourceProgressBar), còn lại thanh
// thường của chính video (TimelineBar, brand-identity.js). Tắt tay: `export const TIMELINE_BAR = false` trong cut-list.js. Phụ đề lên trên thanh.
const SHORT_VERTICAL = isShortVertical(WIDTH, HEIGHT, TOTAL, editDecisionList.SHORT || editDecisionList.HIGHLIGHTS);   // David chốt 10/11/2026: dọc ngắn → không thanh, không thẻ cuối, màn chốt trên hình
const TIMELINE_BAR = editDecisionList.TIMELINE_BAR ?? !SHORT_VERTICAL;
const CAPTION_LIFT = HIGHLIGHTS && HIGHLIGHTS.bar !== false && TIMELINE_BAR ? 56 : TIMELINE_BAR ? SAFE.bottom - CAPTION_STYLE.bottomGap - FRAME_LAYOUT.captionBottom : 0;
// SHORT (cut-list.js, highlight luôn bật): phụ đề 1–3 chữ to mỗi nhịp kiểu kênh lớn (caption-styles.js ShortLine) — vlog dài giữ hộp tối
const SHORT = !!editDecisionList.SHORT;
// DẢI PHỤ ĐỀ (người dùng chỉ ra 2026-11-04: thẻ địa điểm đè phụ đề): phụ đề tối đa 2 dòng ≈ 140 px ở đáy vùng an toàn — giống
// CAPTION_HEIGHT của chế độ 1 video (layout.js). Thẻ thấp (Location, NameCard, Replay) canh ĐÁY vào LOW_Y nên dài/ngắn, có dòng phụ hay
// không cũng không chạm phụ đề; lớp đặt tay (pow y, pointer, chips top) phải có đáy ≤ LOW_Y.
const CAPTION_HEIGHT = 140;
const CAPTION_TOP = SAFE.bottom - CAPTION_STYLE.bottomGap - CAPTION_LIFT - CAPTION_HEIGHT;
// CHẾ ĐỘ GIỮA (lỗi 09/11/2026, app dựng video): lớp phủ bị đổi sang TOÀN MÀN HÌNH (che người) trước đây chỉ bị đẩy lên + phóng 1,12 —
// chữ neo mép trái vẫn dính mép trái, chữ dài tràn khung. Nay FullOverlay bật CenterContext: nội dung căn giữa trong vùng an toàn, không phóng.
const CenterContext = createContext(false);
const useCenter = () => useContext(CenterContext);
const CENTER_BLOCK = {left: SAFE.left, width: SAFE_WIDTH, top: HEIGHT * 0.46, transform: 'translateY(-50%)', display: 'flex', flexDirection: 'column',
  alignItems: 'center', textAlign: 'center'};
const LOW_Y = CAPTION_TOP - 20;
const FULLSCREEN = new Set(['action', 'scene', 'outro']);   // lớp toàn màn hình (phụ đề ẩn hoặc không có) — không chặn
const minutesSeconds = (seconds) => `${Math.floor(seconds / 60)}:${String(Math.floor(seconds % 60)).padStart(2, '0')}`;

// ===== Hình =====
const zoomAt = (currentFrame, segment) => {
  // currentFrame: khung trong đoạn → giây trong clip
  const sourceSeconds = segment.from + (currentFrame / FPS) * segment.rate;
  let scale = 1, x = 0.5, y = 0.5;
  // KHÔNG ZOOM VÀO / RA (13/11/2026 — David: "bỏ hiệu ứng zoom ra zoom vào, không thẩm mỹ"): bỏ qua segment.zoom và zoomIn đổi cỡ; chỉ giữ cỡ tĩnh (zoomIn [a, a, …])
  for (const zoomStep of []) {
    const elapsed = sourceSeconds - zoomStep.at;
    if (elapsed < 0) continue;
    const zoomProgress = elapsed < zoomStep.durationSeconds ? spring({frame: elapsed * FPS / segment.rate, fps: FPS, config: {damping: 14, stiffness: 200}}) : 1;
    // hold (vlog-cut-list.py fx): giữ cú dồn `hold` s rồi nhả về khung gốc trong 0,5 s — không có hold thì giữ tới hết đoạn (như cũ)
    const back = zoomStep.hold != null ? interpolate(elapsed, [zoomStep.hold, zoomStep.hold + 0.5], [1, 0], {...clamp, easing: Easing.inOut(Easing.cubic)}) : 1;
    if (back <= 0) continue;
    scale = 1 + (zoomStep.scale - 1) * zoomProgress * back; x = zoomStep.x; y = zoomStep.y;
  }
  if (segment.zoomIn && segment.zoomIn[0] === segment.zoomIn[1]) { const [fromScale, toScale, zoomX, zoomY] = segment.zoomIn; scale = interpolate(currentFrame, [0, secondsToFrames(segment.duration)], [fromScale, toScale], clamp); x = zoomX; y = zoomY; }
  return {transform: `scale(${scale})`, transformOrigin: `${x * 100}% ${y * 100}%`};
};
const gradeFilter = {calm: 'saturate(0.72) brightness(0.94) contrast(1.03)', replay: 'saturate(0.55) sepia(0.35) contrast(1.05)', dark: 'brightness(0.55) saturate(1.1)', title: 'blur(18px) brightness(0.45) saturate(1.3)'};

// Đoạn TRÍCH DẪN (người dùng chốt): hình minh hoạ từ clip khác nằm trong KHUNG BO GÓC trên nền tối + quầng cam theo
// phong cách — không toàn khung như clip chính, để người xem biết đây là cảnh được nhắc tới. Luôn TẮT tiếng clip minh hoạ;
// tiếng người nói lấy từ clip chính (segment.audio) nên chạy liền mạch. Khung y 300–1240: chừa phụ đề ở đáy vùng an toàn.
const Cite = ({segment, src, common: commonProps}) => {
  const currentFrame = useCurrentFrame();
  const durationFrames = secondsToFrames(segment.duration);
  const progress = popSpring(currentFrame, 0, {damping: 18, stiffness: 150, mass: 0.7});
  const exitProgress = ease(currentFrame, durationFrames - 8, durationFrames, 0, 1, Easing.in(Easing.cubic));
  const top = 300, frameHeight = 940;
  return (
    <AbsoluteFill style={{backgroundColor: COLORS.background, overflow: 'hidden'}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% 42%, ${COLORS.accentSoft}, transparent 65%)`}} />
      {segment.cite.label && (
        <div style={{position: 'absolute', left: SAFE.left, top: top - 64, opacity: ease(currentFrame, 2, 12) * (1 - exitProgress)}}>
          <Eyebrow>{segment.cite.label}</Eyebrow>
        </div>
      )}
      <div style={{position: 'absolute', left: SAFE.left, top, width: SAFE_WIDTH, height: frameHeight, borderRadius: 36, overflow: 'hidden',
        border: `3px solid ${COLORS.accent}`, boxShadow: '0 40px 100px rgba(0,0,0,0.6)', opacity: Math.min(1, progress * 1.4) * (1 - exitProgress),
        transform: `scale(${0.92 + 0.08 * progress - exitProgress * 0.04})`}}>
        {segment.freeze
          ? <Freeze frame={0}><OffthreadVideo src={src} trimBefore={secondsToFrames(segment.from)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></Freeze>
          : <OffthreadVideo src={src} {...commonProps} muted style={{width: '100%', height: '100%', objectFit: segment.cite.fit || 'cover',
            transform: `scale(${1.06 - ease(currentFrame, 0, durationFrames) * 0.04})`}} />}
      </div>
      {segment.audio && <Audio src={staticFile(`video-segments/${segment.audio.clip}.mp4`)} trimBefore={secondsToFrames(segment.audio.from)} volume={segment.audio.volume} />}
    </AbsoluteFill>
  );
};

const Clip = ({segment}) => {
  const currentFrame = useCurrentFrame();
  const src = staticFile(`video-segments/${segment.clip}.mp4`);
  const commonProps = {trimBefore: secondsToFrames(segment.from), playbackRate: segment.rate, pauseWhenBuffering: false};
  if (segment.cite) return <Cite segment={segment} src={src} common={commonProps} />;
  const volume = segment.audio ? 0 : segment.volume ?? 1;
  const fillStyle = {width: '100%', height: '100%', objectFit: 'cover'};
  let video;
  if (segment.freeze) {
    video = <Freeze frame={0}><OffthreadVideo src={src} trimBefore={secondsToFrames(segment.from)} muted style={fillStyle} /></Freeze>;
  } else if (segment.fit === 'blur') {
    video = (
      <>
        <OffthreadVideo src={src} {...commonProps} muted style={{...fillStyle, filter: 'blur(40px) brightness(0.55)', transform: 'scale(1.2)'}} />
        <AbsoluteFill style={{justifyContent: 'center'}}>
          <OffthreadVideo src={src} {...commonProps} muted style={{width: '100%', transform: `scale(${1.25 + currentFrame * 0.0015})`}} />
        </AbsoluteFill>
      </>
    );
  } else {
    video = <OffthreadVideo src={src} {...commonProps} volume={volume} muted={volume === 0} style={fillStyle} />;
  }
  // NÂNG KHUNG (người dùng chốt): nhân vật/vật chính nằm thấp → đẩy hình lên `y` px (phần trên bị cắt vốn nằm dưới thanh tab
  // nền tảng), đáy hở lấp bằng chính hình đó làm mờ; cần hơn 400 px thì phóng thêm `s` (gốc phóng ở mép trên).
  // Số liệu từ layer-lift.js (scripts/lift_plan.py tự tính theo mặt) hoặc đặt tay `lift: {y, s}` trong đoạn ở cut-list.js.
  const liftSetting = segment.lift || LIFT[segment.id];
  const callToActionAmount = callToActionProgress(secondsToFrames(segment.start) + currentFrame);   // màn chốt: hình đã lùi vào khung, phụ đề nằm ngoài → nhả dần độ nâng
  const lift = liftSetting && {y: (liftSetting.y || 0) * (1 - callToActionAmount), scale: 1 + ((liftSetting.scale || 1) - 1) * (1 - callToActionAmount)};
  if (lift && !segment.fit && callToActionAmount < 1 && (lift.y > 0 || lift.scale > 1)) {
    const blurredBackground = segment.freeze
      ? <Freeze frame={0}><OffthreadVideo src={src} trimBefore={secondsToFrames(segment.from)} muted style={{...fillStyle, filter: 'blur(40px) brightness(0.6)', transform: 'scale(1.15)'}} /></Freeze>
      : <OffthreadVideo src={src} {...commonProps} muted style={{...fillStyle, filter: 'blur(40px) brightness(0.6)', transform: 'scale(1.15)'}} />;
    video = (
      <>
        {blurredBackground}
        <AbsoluteFill style={{transform: `translateY(${-lift.y}px) scale(${lift.scale || 1})`, transformOrigin: '50% 0%',
          WebkitMaskImage: 'linear-gradient(to bottom, #000 calc(100% - 160px), transparent)'}}>{video}</AbsoluteFill>
      </>
    );
  }
  return (
    <AbsoluteFill style={{backgroundColor: '#000', overflow: 'hidden'}}>
      <AbsoluteFill style={{...zoomAt(currentFrame, segment), filter: gradeFilter[segment.grade] || 'none'}}>{video}</AbsoluteFill>
      {segment.audio && <Audio src={staticFile(`video-segments/${segment.audio.clip}.mp4`)} trimBefore={secondsToFrames(segment.audio.from)} volume={segment.audio.volume} />}
    </AbsoluteFill>
  );
};

// Chớp trắng ở mỗi lần chuyển đoạn
const Flash = () => {
  const currentFrame = useCurrentFrame();
  return <AbsoluteFill style={{backgroundColor: '#fff', opacity: interpolate(currentFrame, [0, 5], [0.75, 0], clamp)}} />;
};

// ===== Mảnh dùng chung (như video mẫu) =====
const Eyebrow = ({children, style}) => (
  <div style={{fontFamily: BODY_FONT, fontWeight: 700, fontSize: 26, letterSpacing: 4, color: COLORS.accent, textShadow: '0 2px 10px rgba(0,0,0,0.7)', ...style}}>{children}</div>
);
// Nền tối mờ dần để chữ trắng dễ đọc
const Scrim = ({from = 'bottom', opacity = 1}) => (
  <AbsoluteFill style={{opacity, background: from === 'bottom'
    ? 'linear-gradient(transparent 45%, rgba(0,0,0,0.55) 65%, rgba(0,0,0,0.7))'
    : 'linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.35) 22%, transparent 36%)'}} />
);
// Một chữ trồi lên khỏi mặt nạ (chừa đệm để không cắt dấu tiếng Việt)
// Chữ trồi lên trong khung cắt: chừa chỗ theo cỡ chữ cho dấu chồng (0,5 em trên) và dấu nặng (0,32 em dưới) — chuẩn chung với
// chế độ 1 video (VIETNAMESE_LINE_METRICS trong podcast-frame.js); khoảng 34/30 px cố định cũ cắt dấu và làm 2 dòng dính nhau.
const Rise = ({children, progress, style}) => {
  const fontSize = style?.fontSize || 100;
  return (
    <div style={{overflow: 'hidden', paddingTop: fontSize * 0.5, marginTop: -fontSize * 0.5, paddingBottom: fontSize * 0.32, marginBottom: -fontSize * 0.32}}>
      <div style={{transform: `translateY(${(1 - progress) * 105}%)`, ...style}}>{children}</div>
    </div>
  );
};
const Bar = ({width, style}) => (
  <div style={{height: 9, borderRadius: 5, background: COLORS.accent, width, boxShadow: '0 0 24px rgba(255,122,69,0.55)', ...style}} />
);
const Arrow = ({size = 30, color = COLORS.accent}) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color} strokeWidth="2.4"
    strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></svg>
);

// ===== Phụ đề: KIỂU CHUẨN DÙNG CHUNG (caption-styles.js — giống hệt chế độ 1 video): hộp nền tối, đáy vùng an toàn, từ khoá cam =====
const SPEAKER_COLORS = {1: COLORS.accent, 2: '#4DA3FF'};   // ô phụ đề theo người nói (kiểu hội thoại GaryVee) — chỉ đổi viền
const Caption = ({text, highlights: highlightedWords, lengthInFrames: durationFrames, who: speaker, frameOffset = 0}) => {
  const localFrame = useCurrentFrame(), currentFrame = localFrame + frameOffset;
  const opacity = Math.min(ease(localFrame, 0, 3), 1 - ease(currentFrame, durationFrames - 3, durationFrames));
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: SAFE.bottom - CAPTION_STYLE.bottomGap - CAPTION_LIFT, transform: 'translateY(-100%)',
        display: 'flex', justifyContent: 'center', opacity}}>
        {SHORT
          ? <ShortLine text={text} highlights={highlightedWords} frame={currentFrame} lengthInFrames={durationFrames} font={BODY_FONT} color={COLORS.text} accent={SPEAKER_COLORS[speaker] || COLORS.accent} width={SAFE_WIDTH} size={CAPTION_PROFILE.short_font_size} maxWords={CAPTION_PROFILE.short_max_words} maxCharacters={CAPTION_PROFILE.short_max_characters} />
          : <div style={{maxWidth: SAFE_WIDTH, ...CAPTION_STYLE.box, ...CAPTION_STYLE.text, fontFamily: BODY_FONT, fontSize: CAPTION_STYLE.size, color: COLORS.text,
              ...(SPEAKER_COLORS[speaker] ? {border: `3px solid ${SPEAKER_COLORS[speaker]}`} : {})}}>
              {highlight(text, highlightedWords, COLORS.accent)}</div>}
      </div>
    </AbsoluteFill>
  );
};

// ===== Chữ nhấn kiểu NHÃN DÁN (David 13/11/2026: chữ dính mặt + nền đen mờ là mất thẩm mỹ) =====
// Mỗi dòng một nhãn đặc màu (dòng trước trắng chữ sẫm, dòng cuối cam chữ trắng), không nền mờ phủ hình. Canh ĐÁY vào đáy dải phụ đề
// (phụ đề nhường đúng lúc này) nên khối chữ nằm ngực/bụng, xa cằm. '\n' = chỗ xuống dòng theo cụm nghĩa.
// x (khung ngang): tâm khối chữ theo bề ngang — đặt vào vùng trống cạnh người nói, không đè người
const Pow = ({text, y, x, lengthInFrames: durationFrames, start = 0}) => {
  const currentFrame = useCurrentFrame(); const centered = useCenter();
  const soft = toneAt(start) === 'calm';   // tông lắng: hiện chậm, không nghiêng, không nảy
  const opacity = soft ? inOut(currentFrame, durationFrames, 12, 12) : inOut(currentFrame, durationFrames, 4, 6);
  const lines = text.split('\n').map((line) => line.trim()).filter(Boolean);
  const longest = Math.max(...lines.map((line) => line.length));
  const size = Math.max(64, Math.min(104, Math.floor((SAFE_WIDTH - 80) / (0.52 * Math.max(longest, 6)))));
  const blockBottom = CAPTION_TOP + CAPTION_HEIGHT;   // đáy khối = đáy dải phụ đề
  return (
    <AbsoluteFill style={{opacity}}>
      <div style={centered ? {position: 'absolute', ...CENTER_BLOCK} : {position: 'absolute', ...(x != null ? {left: x - 450, width: 900} : {left: SAFE.left, width: SAFE_WIDTH}),
        ...(y != null && y < 700 ? {top: y} : {top: blockBottom, transform: 'translateY(-100%)'}), display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        {lines.map((line, i) => {
          const isLast = i === lines.length - 1 && lines.length > 1;
          const progress = soft ? ease(currentFrame, 2 + i * 6, 16 + i * 6) : popSpring(currentFrame, 1 + i * 4, {damping: 15, stiffness: 190, mass: 0.6});
          return (
            <div key={i} style={{marginTop: i ? 14 : 0, padding: `${size * 0.16}px ${size * 0.34}px ${size * 0.1}px`, borderRadius: 14,
              background: isLast || lines.length === 1 ? COLORS.accent : '#fff', color: isLast || lines.length === 1 ? '#fff' : '#141418',
              fontFamily: HEADING_FONT, fontWeight: soft ? 700 : 800, fontSize: size, lineHeight: 1.18, whiteSpace: 'nowrap',
              boxShadow: '0 10px 28px rgba(0,0,0,0.28)', opacity: Math.min(1, progress * 1.4),
              transform: `translateY(${(1 - progress) * 40}px) scale(${0.85 + 0.15 * progress}) rotate(${soft ? 0 : i % 2 ? 1.5 : -2}deg)`}}>{line}</div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ===== Màn hình tiêu đề (nền toàn màn hình như cảnh FullShell của mẫu) =====
// over: tiêu đề nằm TRÊN đoạn ghép mở đầu của vlog (vlog-cut-list.py intro) — nền mỏng để cảnh ghép vẫn thấy rõ (kiểu kênh mẫu)
const Title = ({lengthInFrames: durationFrames, eyebrow = 'TẬP ĐẶC BIỆT', leadLine: lineOne = 'NGÀY', mainLine: lineTwo = 'NHẬN XE', subtext: subtitle = '', over = false}) => {
  const currentFrame = useCurrentFrame();
  const opacity = inOut(currentFrame, durationFrames, 4, 6);
  return (
    <AbsoluteFill style={{opacity}}>
      <AbsoluteFill style={{background: over ? 'rgba(13,13,16,0.38)' : 'rgba(13,13,16,0.72)'}} />
      {!over && <AbsoluteFill style={{background: 'radial-gradient(circle at 45% 42%, rgba(255,122,69,0.22), transparent 60%)'}} />}
      {!over && <AbsoluteFill style={{backgroundImage: `linear-gradient(${COLORS.line} 2px, transparent 2px), linear-gradient(90deg, ${COLORS.line} 2px, transparent 2px)`,
        backgroundSize: '120px 120px', opacity: 0.5, maskImage: 'radial-gradient(circle at 50% 45%, black, transparent 75%)',
        transform: `scale(${1.04 - 0.04 * ease(currentFrame, 0, 14)})`}} />}
      {/* over (trên đoạn ghép): canh ĐÁY vào LOW_Y — mặt người tự quay thường ở nửa trên khung, chữ không che mặt */}
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, ...(over ? {top: LOW_Y, transform: 'translateY(-100%)'} : {top: 640})}}>
        <Eyebrow style={{opacity: ease(currentFrame, 2, 12), fontSize: 32}}>{eyebrow}</Eyebrow>
        <Bar width={420 * ease(currentFrame, 4, 20)} style={{marginTop: 18, height: 6}} />
        {over ? (   /* trên đoạn ghép: một dòng gọn kiểu thẻ tên chuyến của kênh mẫu — khối thấp, không lên tới mặt */
          <div style={{marginTop: 14, display: 'flex', flexWrap: 'wrap', gap: '0 24px'}}>
            {[[lineOne, COLORS.text, 5], [lineTwo, COLORS.accent, 9]].filter(([text]) => text).map(([text, color, at]) => (
              <Rise key={at} progress={popSpring(currentFrame, at, {damping: 18, stiffness: 170, mass: 0.6})}
                style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: Math.min(130, Math.floor(SAFE_WIDTH / ((lineOne.length + lineTwo.length + 1) * 0.46))), lineHeight: 1.12,
                  color: color, textShadow: SHADOW}}>{text}</Rise>
            ))}
          </div>
        ) : (
        <div style={{marginTop: 18}}>
          <Rise progress={popSpring(currentFrame, 5, {damping: 18, stiffness: 170, mass: 0.6})}
            style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: Math.min(250, Math.floor(SAFE_WIDTH / (lineOne.length * 0.46))), lineHeight: 1.12,   /* co cho vừa 1 dòng; giãn đủ chỗ dấu tiếng Việt */ color: COLORS.text, textShadow: SHADOW}}>{lineOne}</Rise>
          <Rise progress={popSpring(currentFrame, 9, {damping: 18, stiffness: 170, mass: 0.6})}
            style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: Math.min(250, Math.floor(SAFE_WIDTH / (lineTwo.length * 0.46))), lineHeight: 1.12, marginTop: 18, color: COLORS.accent, textShadow: SHADOW}}>{lineTwo}</Rise>
        </div>
        )}
        {subtitle && <div style={{fontFamily: BODY_FONT, fontWeight: 500, fontSize: 44, color: COLORS.muted, marginTop: over ? 8 : 26,
          opacity: ease(currentFrame, 18, 30), transform: `translateX(${(1 - ease(currentFrame, 18, 32)) * -30}px)`}}>{subtitle}</div>}
      </div>
    </AbsoluteFill>
  );
};

const TeaserTag = ({lengthInFrames: durationFrames}) => {
  const currentFrame = useCurrentFrame();
  return (
    <AbsoluteFill style={{opacity: inOut(currentFrame, durationFrames, 8, 4)}}>
      <Scrim from="top" opacity={0.7} />
      <div style={{position: 'absolute', left: SAFE.left, top: 250}}>
        <Bar width={260 * ease(currentFrame, 2, 16)} style={{height: 6}} />
        <div style={{marginTop: 14}}>
          <Rise progress={popSpring(currentFrame, 4)} style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: 72, color: COLORS.text, textShadow: SHADOW, letterSpacing: 1}}>
            TẬP NÀY CÓ GÌ?</Rise>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Nhãn chương trình nhỏ ở góc
const HeadsUpDisplay = ({lengthInFrames: durationFrames, name = ''}) => {
  const currentFrame = useCurrentFrame();
  const opacity = inOut(currentFrame, durationFrames, 10, 6);
  return (
    <CornerMark topic={name} style={{position: 'absolute', top: FRAME_LAYOUT.brand.top, left: FRAME_LAYOUT.brand.left, opacity: opacity * 0.95,
      transform: `translateX(${(1 - ease(currentFrame, 0, 12)) * -24}px)`}} />
  );
};

// TÍT GHIM (highlight, David duyệt 2026-11-04 — học 5/20 highlight Việt: Pháp Hoà, Dat Bike, Vũ Linh…): sau thẻ tít mở đầu, tít thu
// nhỏ thành dải 1–2 dòng ngay dưới dấu kênh, giữ tới trước màn chốt — người lướt vào giữa clip vẫn biết clip nói gì. Không che mặt
// (mặt được nâng về ~y 800). text = tít của clip (luật 7 cut-highlights).
const PinTitle = ({text = '', lengthInFrames: durationFrames}) => {
  const currentFrame = useCurrentFrame();
  const opacity = inOut(currentFrame, durationFrames, 10, 8);
  const size = text.length > 30 ? 46 : 54;
  return (
    <div style={{position: 'absolute', top: 284, left: SAFE.left, width: SAFE_WIDTH, opacity, transform: `translateY(${(1 - ease(currentFrame, 0, 12)) * -16}px)`}}>
      <div style={{display: 'inline-block', maxWidth: SAFE_WIDTH, padding: '8px 18px 10px', borderRadius: 14, background: 'rgba(13,13,16,0.72)',
        borderLeft: `6px solid ${COLORS.accent}`}}>
        <div style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: size, lineHeight: 1.12, paddingTop: '0.08em', textTransform: 'uppercase',
          color: COLORS.text, textWrap: 'balance'}}>{text}</div>
      </div>
    </div>
  );
};

// Thẻ vòng: số viền cam như montage của mẫu
const Round = ({number: roundNumber, of: roundTotal = 3, text, lengthInFrames: durationFrames}) => {
  const currentFrame = useCurrentFrame();
  const opacity = inOut(currentFrame, durationFrames, 6, 8);
  const progress = popSpring(currentFrame, 0, {damping: 20, stiffness: 160, mass: 0.7});
  return (
    <AbsoluteFill style={{opacity}}>
      <Scrim from="top" opacity={0.9} />
      <div style={{position: 'absolute', top: 300, left: SAFE.left, width: SAFE_WIDTH}}>
        <Eyebrow style={{opacity: ease(currentFrame, 2, 12)}}>VÒNG</Eyebrow>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 14, transform: `translateY(${(1 - progress) * 60}px)`}}>
          <div style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: 150, lineHeight: 1, color: 'transparent', WebkitTextStroke: `4px ${COLORS.accent}`}}>
            {String(roundNumber).padStart(2, '0')}</div>
          <div style={{fontFamily: HEADING_FONT, fontWeight: 700, fontSize: 56, color: COLORS.muted}}>/ {String(roundTotal).padStart(2, '0')}</div>
        </div>
        <div style={{marginTop: 4}}>
          <Rise progress={popSpring(currentFrame, 4)} style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: text.length > 14 ? 92 : 110, lineHeight: 1,
            color: COLORS.text, textShadow: SHADOW}}>{text}</Rise>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Nhãn chỉ vào xe: thẻ tối + mũi tên cam
const Pointer = ({text, x, y, lengthInFrames: durationFrames}) => {
  const currentFrame = useCurrentFrame();
  const progress = popSpring(currentFrame, 0);
  const draw = ease(currentFrame, 4, 16);
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: 'translate(-100%, -100%)', opacity: Math.min(1, progress * 1.4) * ease(currentFrame, durationFrames - 8, durationFrames, 1, 0),
      display: 'flex', flexDirection: 'column', alignItems: 'flex-end'}}>
      <div style={{background: COLORS.card, border: `2px solid ${COLORS.line}`, borderRadius: 24, padding: '16px 28px', boxShadow: '0 20px 50px rgba(0,0,0,0.45)',
        transform: `translateY(${(1 - progress) * 30}px) scale(${0.94 + 0.06 * progress})`}}>
        <div style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: 62, lineHeight: 1, color: COLORS.text, whiteSpace: 'nowrap'}}>{text}</div>
      </div>
      <svg width="110" height="100" viewBox="0 0 110 100" style={{marginRight: -16}}>
        <path d="M14 6 C 56 18, 84 44, 98 88" stroke={COLORS.accent} strokeWidth="7" fill="none" strokeLinecap="round"
          strokeDasharray="130" strokeDashoffset={130 * (1 - draw)} />
        <circle cx="98" cy="88" r={9 * ease(currentFrame, 14, 20)} fill={COLORS.accent} />
      </svg>
    </div>
  );
};

// Giới thiệu nhân vật: đúng kiểu LowerThird của mẫu
const NameCard = ({tag, name, subtext: subtitle, lengthInFrames: durationFrames}) => {
  const currentFrame = useCurrentFrame(); const centered = useCenter();
  const opacity = inOut(currentFrame, durationFrames, 8, 8);
  return (
    <AbsoluteFill style={{opacity}}>
      {!centered && <Scrim opacity={1} />}
      <AbsoluteFill style={{border: `6px solid ${COLORS.accent}`, opacity: ease(currentFrame, 0, 6) * 0.9}} />
      <div style={centered ? {position: 'absolute', ...CENTER_BLOCK} : {position: 'absolute', left: SAFE.left, top: LOW_Y, transform: 'translateY(-100%)'}}>
        <Eyebrow style={{opacity: ease(currentFrame, 2, 12)}}>{tag}</Eyebrow>
        <Bar width={420 * ease(currentFrame, 4, 22)} style={{height: 6, marginTop: 14}} />
        <div style={{marginTop: 16}}>
          <Rise progress={popSpring(currentFrame, 6)} style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: 150, lineHeight: 1, color: COLORS.text, letterSpacing: 4, textShadow: SHADOW}}>{name}</Rise>
        </div>
        <div style={{fontFamily: BODY_FONT, fontWeight: 500, fontSize: 42, color: COLORS.muted, marginTop: 10,
          opacity: ease(currentFrame, 16, 28), transform: `translateX(${(1 - ease(currentFrame, 16, 30)) * -30}px)`}}>{subtitle}</div>
      </div>
    </AbsoluteFill>
  );
};

// Danh sách hiện theo lời (1–2–3 năm sau, các nước…): dòng bắt đầu bằng số → số viền cam; hiện đúng mốc được nói
const Chips = ({items, start, lengthInFrames: durationFrames, top}) => {
  const currentFrame = useCurrentFrame(); const centered = useCenter();
  const opacity = inOut(currentFrame, durationFrames, 4, 6);
  const itemCount = items.length;
  // cỡ chữ tự thu cho mục DÀI NHẤT vẫn một dòng (người dùng chỉ ra 2026-11-04: "KHÔNG BỆNH TẬT NHIỀU" xuống 2 dòng → tràn đè phụ đề)
  const longest = Math.max(...items.map(([label]) => label.replace(/^\d+\s+/, '').length + (/^\d+\s/.test(label) ? 4 : 0)));
  const size = Math.min(itemCount > 3 ? 92 : 110, Math.floor(SAFE_WIDTH / (longest * 0.46)));
  return (
    <AbsoluteFill style={{opacity}}>
      {!centered && <Scrim opacity={0.9} />}
      {/* neo ĐÁY vào LOW_Y: khối mọc LÊN, không bao giờ xuống dải phụ đề (không ước chiều cao) */}
      <div style={centered ? {position: 'absolute', ...CENTER_BLOCK, alignItems: 'stretch'} : {position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, ...(top != null ? {top} : {top: LOW_Y, transform: 'translateY(-100%)'})}}>
        {items.map(([label, at], i) => {
          const progress = popSpring(currentFrame, secondsToFrames(at - start), {damping: 18, stiffness: 170, mass: 0.6});
          const parts = label.split(' ');
          const number = /^\d+$/.test(parts[0]) ? parts.shift() : null;
          const isLastItem = i === itemCount - 1;
          return (
            <div key={i} style={{display: 'flex', alignItems: 'baseline', justifyContent: centered ? 'center' : 'flex-start', gap: 26, padding: '6px 0', borderBottom: !isLastItem ? `2px solid ${COLORS.line}` : 'none',
              opacity: Math.min(1, progress * 1.5)}}>
              {number && <div style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: size * 1.18, lineHeight: 1, width: 90, color: 'transparent',
                WebkitTextStroke: `4px ${COLORS.accent}`, transform: `translateY(${(1 - progress) * 40}px)`}}>{number}</div>}
              <Rise progress={progress} style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: size, lineHeight: 1, color: COLORS.text, textShadow: SHADOW, whiteSpace: 'nowrap'}}>{parts.join(' ')}</Rise>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Thẻ địa điểm: ghim cam + tên nơi chốn (kiểu LowerThird)
const Location = ({eyebrow = 'ĐỊA ĐIỂM', place, subtext: subtitle, lengthInFrames: durationFrames}) => {
  const currentFrame = useCurrentFrame(); const centered = useCenter();
  const opacity = inOut(currentFrame, durationFrames, 8, 8);
  const progress = popSpring(currentFrame, 0);
  return (
    <AbsoluteFill style={{opacity}}>
      {!centered && <Scrim opacity={1} />}
      <div style={centered ? {position: 'absolute', ...CENTER_BLOCK} : {position: 'absolute', left: SAFE.left, top: LOW_Y, transform: 'translateY(-100%)', width: SAFE_WIDTH}}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: centered ? 'center' : 'flex-start', gap: 14}}>
          <svg width="40" height="40" viewBox="0 0 24 24" style={{transform: `translateY(${(1 - progress) * -30}px)`, opacity: progress}}>
            <path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z" fill={COLORS.accent} />
            <circle cx="12" cy="10" r="2.6" fill={COLORS.background} />
          </svg>
          <Eyebrow style={{opacity: ease(currentFrame, 2, 12)}}>{eyebrow}</Eyebrow>
        </div>
        <Bar width={420 * ease(currentFrame, 4, 22)} style={{height: 6, marginTop: 14}} />
        <div style={{marginTop: 16}}>
          <Rise progress={popSpring(currentFrame, 6)} style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: Math.max(84, Math.min(150, Math.floor(SAFE_WIDTH / (0.5 * Math.max(place.length, 6))))), lineHeight: 1.05, color: COLORS.text, textShadow: SHADOW, textWrap: 'balance'}}>{place}</Rise>
        </div>
        {subtitle && <div style={{fontFamily: BODY_FONT, fontWeight: 500, fontSize: 42, color: COLORS.muted, marginTop: 10,
          opacity: ease(currentFrame, 16, 28), transform: `translateX(${(1 - ease(currentFrame, 16, 30)) * -30}px)`}}>{subtitle}</div>}
      </div>
    </AbsoluteFill>
  );
};

// Chú thích bám theo xe: chấm cam + đường mảnh + thẻ tối
const Callout = ({text, offsetX, offsetY, track, start, lengthInFrames: durationFrames}) => {
  const currentFrame = useCurrentFrame();
  const seconds = start + currentFrame / FPS, trackTimes = track.map((point) => point[0]);
  const x = interpolate(seconds, trackTimes, track.map((point) => point[1]), clamp), y = interpolate(seconds, trackTimes, track.map((point) => point[2]), clamp);
  const reach = ease(currentFrame, 0, 10), progress = popSpring(currentFrame, 6);
  const labelX = x + offsetX * reach, labelY = y + offsetY * reach;
  return (
    <AbsoluteFill style={{opacity: ease(currentFrame, durationFrames - 8, durationFrames, 1, 0)}}>
      <svg width={WIDTH} height={HEIGHT} style={{position: 'absolute'}}>
        <line x1={x} y1={y} x2={labelX} y2={labelY} stroke={COLORS.text} strokeWidth="3" opacity="0.9" />
        <circle cx={x} cy={y} r={22 * ease(currentFrame, 0, 6)} fill="none" stroke={COLORS.accent} strokeWidth="3" opacity="0.6" />
        <circle cx={x} cy={y} r={10 * ease(currentFrame, 0, 6)} fill={COLORS.accent} />
      </svg>
      <div style={{position: 'absolute', left: labelX, top: labelY, transform: `translate(-50%, -100%) translateY(${(1 - progress) * 20}px)`,
        opacity: Math.min(1, progress * 1.4), background: COLORS.card, border: `2px solid ${COLORS.line}`, borderRadius: 20, padding: '12px 22px',
        boxShadow: '0 20px 50px rgba(0,0,0,0.45)', whiteSpace: 'nowrap'}}>
        <div style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: 50, lineHeight: 1, color: COLORS.text}}>{text}</div>
      </div>
    </AbsoluteFill>
  );
};

const Replay = ({text, lengthInFrames: durationFrames, eyebrow = 'KHOẢNH KHẮC'}) => {
  const currentFrame = useCurrentFrame();
  const opacity = inOut(currentFrame, durationFrames, 6, 8);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 45%, rgba(0,0,0,0.7) 100%)'}} />
      <div style={{position: 'absolute', left: 0, width: WIDTH, height: 4, top: (currentFrame * 37) % HEIGHT, background: 'rgba(255,255,255,0.18)'}} />
      <div style={{position: 'absolute', top: FRAME_LAYOUT.brand.top, left: SAFE.left, display: 'flex', alignItems: 'center', gap: 16, opacity}}>
        <div style={{display: 'inline-flex', alignItems: 'center', gap: 10, padding: '10px 22px', borderRadius: 999,
          background: COLORS.accentSoft, border: `2px solid ${COLORS.accent}`}}>
          <div style={{width: 12, height: 12, borderRadius: 6, background: COLORS.accent, opacity: 0.4 + 0.6 * Math.abs(Math.sin(currentFrame / 8))}} />
          <div style={{fontFamily: BODY_FONT, fontWeight: 700, fontSize: 30, letterSpacing: 4, color: COLORS.accent}}>REPLAY</div>
        </div>
      </div>
      <AbsoluteFill style={{opacity: Math.min(ease(currentFrame, 12, 22), opacity)}}>
        <Scrim opacity={0.9} />
        <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: LOW_Y, transform: 'translateY(-100%)'}}>
          <Eyebrow>{eyebrow}</Eyebrow>
          <div style={{fontFamily: BODY_FONT, fontWeight: 700, fontSize: 62, lineHeight: 1.15, color: COLORS.text, marginTop: 10, textShadow: SHADOW}}>{text}</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Outro = ({lengthInFrames: durationFrames, eyebrow = 'CHÚC MỪNG', lines = ['CHỊ CÓ', 'XE MỚI.'], callToAction: callToActionText = 'Theo dõi để xem tập sau'}) => {
  const currentFrame = useCurrentFrame();
  const colors = [COLORS.accent, COLORS.text, '#FFB38F', COLORS.muted];
  const barStartFrame = 22;
  return (
    <AbsoluteFill>
      {Array.from({length: 70}).map((_, i) => {
        const startX = random(`x${i}`) * WIDTH, speed = 6 + random(`s${i}`) * 8, delay = random(`d${i}`) * 25;
        const elapsed = Math.max(0, currentFrame - delay);
        return <div key={i} style={{position: 'absolute', left: startX + Math.sin(elapsed / 8 + i) * 40, top: -60 + elapsed * speed, width: 14, height: 26,
          background: colors[i % 4], opacity: 0.85, transform: `rotate(${elapsed * (6 + i % 7)}deg) scaleX(${Math.cos(elapsed / 5 + i)})`, borderRadius: 3}} />;
      })}
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: 720}}>
        <Eyebrow style={{opacity: ease(currentFrame, 2, 12), fontSize: 32}}>{eyebrow}</Eyebrow>
        <div style={{marginTop: 14, display: 'flex', flexDirection: 'column', gap: 190 * 0.24}}>
          {lines.map((line, i) => (
            <Rise key={i} progress={popSpring(currentFrame, 5 + i * 5, {damping: 18, stiffness: 170, mass: 0.6})}
              style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: 190, lineHeight: 1.14, color: i ? COLORS.accent : COLORS.text, textShadow: SHADOW}}>{line}</Rise>
          ))}
        </div>
        <Bar width={`${ease(currentFrame, barStartFrame, barStartFrame + 14) * 80}%`} style={{marginTop: 28}} />
        <div style={{display: 'flex', alignItems: 'center', gap: 12, marginTop: 30, opacity: ease(currentFrame, 34, 46),
          transform: `translateX(${(1 - ease(currentFrame, 34, 48)) * -24}px)`}}>
          <Arrow size={36} /><div style={{fontFamily: BODY_FONT, fontWeight: 600, fontSize: 42, color: COLORS.accent}}>{callToActionText}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ===== MÀN HÀNH ĐỘNG (người dùng chốt): người nói nêu việc người xem làm được → toàn cảnh: vòng tick + NGUYÊN VĂN câu nói
// ({type: 'action', start, end, quote: 'câu đúng từng chữ, **cụm nhấn**', doneAt?}); phụ đề tạm ẩn (câu to = phụ đề) =====
const highlightWords = (text, currentFrame, startFrame, step = 2) => {
  let wordIndex = 0;
  return text.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map((part, i) => {
    const highlighted = part.startsWith('**');
    const wordElements = part.replace(/\*\*/g, '').split(/(\s+)/).map((word, j) => {
      if (/^\s+$/.test(word)) return word;
      const wordStart = startFrame + (wordIndex++) * step;
      return <span key={`${i}-${j}`} style={{opacity: 0.12 + 0.88 * ease(currentFrame, wordStart, wordStart + 6), color: highlighted ? COLORS.accent : COLORS.text}}>{word}</span>;
    });
    return highlighted && part.length <= 30 ? <span key={i} style={{whiteSpace: 'nowrap'}}>{wordElements}</span> : wordElements;
  });
};
const Action = ({lengthInFrames: durationFrames, quote, doneAt, start}) => {
  const currentFrame = useCurrentFrame();
  const done = popSpring(currentFrame, doneAt != null ? secondsToFrames(doneAt) - secondsToFrames(start) : Math.round(durationFrames * 0.55));
  const size = quote.replace(/\*\*/g, '').length <= 60 ? 58 : quote.length <= 110 ? 50 : 44;
  return (
    <AbsoluteFill style={{opacity: inOut(currentFrame, durationFrames, 8, 8), background: COLORS.background}}>
      <AbsoluteFill style={{background: 'radial-gradient(circle at 45% 38%, rgba(255,122,69,0.16), transparent 60%)'}} />
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: 250, height: 1000, display: 'flex', flexDirection: 'column',
        justifyContent: 'center', gap: 56}}>
        <div style={{width: 260, height: 260, borderRadius: '50%', border: `3px solid ${COLORS.accent}`, background: COLORS.accentSoft,
          display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${0.85 + 0.15 * popSpring(currentFrame, 2)})`}}>
          <svg width={150} height={150} viewBox="0 0 24 24" fill="none" stroke="#30A46C" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round">
            <path d="M5 12.5l4.5 4.5L19 7.5" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.min(1, done)} />
          </svg>
        </div>
        <div style={{fontFamily: BODY_FONT, fontWeight: 700, fontSize: size, lineHeight: 1.36, color: COLORS.text, textWrap: 'balance'}}>{highlightWords(quote, currentFrame, 8)}</div>
      </div>
    </AbsoluteFill>
  );
};

// ===== MÀN CHỐT (người dùng chốt — MỌI video): ~4 s cuối, cả hình lùi vào khung bo góc phía trên (Show co lớp hình), câu chốt
// bên dưới — câu Claude TỰ SÁNG TẠO theo nội dung: CALL_TO_ACTION = {text, kind} trong cut-list.js (null = không có màn chốt). Phụ đề vẫn chạy ở đáy. =====
const CALL_TO_ACTION_SECONDS = 4;
const HELD_OVERLAYS = holdEnds(OVERLAYS, CALL_TO_ACTION ? TOTAL - CALL_TO_ACTION_SECONDS : TOTAL, PROFILE);   // lớp phủ đã kéo dài theo luật giữ (hold-scene.js)
const callToActionProgress = (currentFrame) => !CALL_TO_ACTION || SHORT_VERTICAL ? 0 : ease(currentFrame, secondsToFrames(TOTAL - CALL_TO_ACTION_SECONDS), secondsToFrames(TOTAL - CALL_TO_ACTION_SECONDS) + 14);
// Khung ngang (shared-identity: «ô video 50 % bề ngang»): hình lùi vào ô 50 % bề ngang ngay dưới dấu góc, câu chốt ở dưới
const CALL_TO_ACTION_WINDOW = FRAME_LAYOUT.isVertical ? {width: 400, height: Math.round(400 * 16 / 9), y: 240} : {width: Math.round(WIDTH * 0.5), height: Math.round(WIDTH * 0.5 * 9 / 16), y: FRAME_LAYOUT.brand.bottom + 16};
const CALL_TO_ACTION_BOX = FRAME_LAYOUT.isVertical ? {left: SAFE.left, width: SAFE_WIDTH} : {left: Math.round((WIDTH - WIDTH * 0.62) / 2), width: Math.round(WIDTH * 0.62)};
const callToActionTransform = (progress) => progress <= 0 ? {} : {transform: `translate(${(WIDTH - CALL_TO_ACTION_WINDOW.width) / 2 * progress}px, ${CALL_TO_ACTION_WINDOW.y * progress}px) scale(${1 + (CALL_TO_ACTION_WINDOW.width / WIDTH - 1) * progress})`,
  transformOrigin: '0 0', borderRadius: 36 / (CALL_TO_ACTION_WINDOW.width / WIDTH) * progress, overflow: 'hidden', border: progress > 0.5 ? `${3 / (CALL_TO_ACTION_WINDOW.width / WIDTH)}px solid ${COLORS.accent}` : 'none'};
const CallToActionEnd = ({text, kind}) => {
  const currentFrame = useCurrentFrame();
  const closingText = text || DEFAULT_CALL_TO_ACTION.text;
  const iconKind = kind || (text ? 'comment' : DEFAULT_CALL_TO_ACTION.kind);
  const tickProgress = popSpring(currentFrame, secondsToFrames(CALL_TO_ACTION_TICK), {damping: 9, stiffness: 220, mass: 0.6});   // tick nhỏ + tiếng ting (Audio trong Show)
  return (
    <div style={{position: 'absolute', left: CALL_TO_ACTION_BOX.left, top: SHORT_VERTICAL ? SAFE.bottom - 330 : CALL_TO_ACTION_WINDOW.y + CALL_TO_ACTION_WINDOW.height + 30, width: CALL_TO_ACTION_BOX.width, padding: '30px 34px', boxSizing: 'border-box',
      borderRadius: 36, background: COLORS.card, border: `2px solid ${COLORS.line}`, boxShadow: '0 30px 80px rgba(0,0,0,0.45)', display: 'flex',
      alignItems: 'center', gap: 30, opacity: ease(currentFrame, 10, 18), transform: `translateY(${(1 - popSpring(currentFrame, 12)) * 40}px)`}}>
      <div style={{position: 'relative', flexShrink: 0, width: 140, height: 140, borderRadius: '50%', background: COLORS.accent, display: 'flex',
        alignItems: 'center', justifyContent: 'center', boxShadow: '0 0 60px rgba(255,122,69,0.45)', transform: `scale(${1 + 0.04 * Math.sin(currentFrame / 6)})`}}>
        <svg width={82} height={82} viewBox="0 0 24 24" fill="none" stroke={COLORS.background} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">{(CALL_TO_ACTION_ICONS[iconKind] || CALL_TO_ACTION_ICONS.comment).map((pathData, i) => <path key={i} d={pathData} />)}</svg>
        {iconKind === 'comment' && <div style={{position: 'absolute', top: 55, display: 'flex', gap: 9}}>
          {[0, 1, 2].map((i) => <div key={i} style={{width: 10, height: 10, borderRadius: '50%', background: COLORS.background, opacity: 0.35 + 0.65 * Math.max(0, Math.sin((currentFrame - i * 5) / 5))}} />)}
        </div>}
        <div style={{position: 'absolute', right: -6, top: -6, width: 54, height: 54, borderRadius: '50%', background: '#30A46C', border: `4px solid ${COLORS.background}`,
          display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${tickProgress})`, boxShadow: `0 0 ${24 * Math.min(1, tickProgress)}px rgba(48,164,108,0.8)`}}>
          <svg width={28} height={28} viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="3.8" strokeLinecap="round" strokeLinejoin="round">
            <path d="M5 12.5l4.5 4.5L19 7.5" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.min(1, tickProgress)} />
          </svg>
        </div>
      </div>
      <div style={{fontFamily: BODY_FONT, fontWeight: 700, fontSize: ((characterCount) => characterCount <= 45 ? 50 : characterCount <= 60 ? 46 : 42)(closingText.replace(/\*\*/g, '').length), lineHeight: 1.3, color: COLORS.text,
        textWrap: 'balance'}}>{highlightWords(closingText, currentFrame, 18)}</div>
    </div>
  );
};

// ===== THẺ CUỐI (highlight, người dùng chốt 2026-11-03): ~1,8 s SAU màn chốt, dẫn về bản đầy đủ — kiểu thẻ cuối Have A Sip.
// END_CARD = {title, speaker, clip, at, durationSeconds} trong cut-list.js (null = không có). CHỈ chữ của bản gốc: title = tên tập gốc, speaker = tên
// người nói gốc — không nhãn tự viết ("BẢN ĐẦY ĐỦ", "XEM NGAY"…). Ảnh = khung đứng hình của người nói (clip, at = giây trong clip). =====
const END_CARD = (editDecisionList.END_CARD_ON ?? !SHORT_VERTICAL) ? (editDecisionList.END_CARD || null) : null;   // dọc ngắn: không thẻ cuối (10/11/2026)
const EndCard = ({title, speaker, clip, at, play = true, youtubeEndSeconds = 0, schedule = ''}) => {   // schedule: lịch phát David đưa (PO-6)   // play: nhãn "Bản đầy đủ trên kênh …"; false = thẻ nhận diện (vlog)
  const currentFrame = useCurrentFrame();
  // youtubeEndSeconds (giây, plan.json "youtube_end_seconds"): sau thẻ nhận diện là MÀN KẾT YOUTUBE (khung chừa 2 video + nút đăng ký), có nhạc kênh nhỏ
  if (youtubeEndSeconds > 5 && currentFrame >= secondsToFrames(BRAND.endCardDuration)) return (
    <AbsoluteFill><YoutubeEndScreen name={BRAND.name} topic={title} schedule={schedule} start={secondsToFrames(BRAND.endCardDuration)} />
      {MUSIC.tracks?.[0] && <Audio src={staticFile(`sound-effects/${MUSIC.tracks[0].file}.mp3`)} loop
        volume={(frameIndex) => 0.16 * Math.min(1, frameIndex / 20) * Math.min(1, Math.max(0, (secondsToFrames(youtubeEndSeconds) - frameIndex) / 40))} />}</AbsoluteFill>);
  const progress = popSpring(currentFrame, 0, {damping: 15, stiffness: 160, mass: 0.7});
  const buttonProgress = popSpring(currentFrame, 8, {damping: 10, stiffness: 220, mass: 0.6});
  return (
    <AbsoluteFill style={{backgroundColor: COLORS.background, opacity: ease(currentFrame, 0, 6)}}>
      {clip && <Freeze frame={0}><OffthreadVideo src={staticFile(`video-segments/${clip}.mp4`)} trimBefore={secondsToFrames(at || 0)} muted
        style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'brightness(0.42) saturate(1.1)', transform: `scale(${1.06 + currentFrame * 0.0012})`}} /></Freeze>}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(13,13,16,0.1) 30%, rgba(13,13,16,0.92) 78%)'}} />
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: FRAME_LAYOUT.isVertical ? 1000 : Math.round(HEIGHT * 0.42), display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34,
        transform: `translateY(${(1 - progress) * 60}px)`}}>
        <EndCardBody title={title} speaker={speaker} play={play} schedule={schedule} channel={PROFILE.channel_end_screen || ''} big={96} gap={34} shadow={SHADOW} />
      </div>
    </AbsoluteFill>
  );
};

// ===== CHUYỂN CẢNH HIGHLIGHT: đoạn `jump` (đứng hình) — tối dần + chip ⏩/⏪ + mốc phút của câu kế trong tập gốc =====
const STREAKS = Array.from({length: 16}, (_, i) => ({y: (i * 137) % 100, height: 2 + (i * 7) % 6, width: 18 + (i * 29) % 40, phase: (i * 0.37) % 1}));
const Rewind = ({segment}) => {
  const currentFrame = useCurrentFrame();
  const progress = Math.min(1, currentFrame / Math.max(1, secondsToFrames(segment.duration)));
  const opacity = Math.sin(Math.PI * progress);
  const soft = toneAt(segment.start) === 'calm';
  const back = segment.jump.to < segment.jump.from;
  const chipSize = 54;
  return (
    <AbsoluteFill style={{background: `rgba(10,10,12,${(soft ? 0.78 : 0.62) * opacity})`}}>
      {!soft && STREAKS.map((streak, i) => {
        const position = ((progress * 2.2 + streak.phase) % 1.4) - 0.4;
        const x = back ? 1 - position - streak.width / 100 : position;
        return <div key={i} style={{position: 'absolute', top: `${streak.y}%`, left: `${x * 100}%`, width: `${streak.width}%`, height: streak.height,
          borderRadius: streak.height, opacity: 0.55 * opacity, background: `linear-gradient(90deg, transparent, ${i % 3 ? COLORS.text : COLORS.accent})`}} />;
      })}
      <div style={{position: 'absolute', left: 0, right: 0, top: HEIGHT * 0.42, display: 'flex', justifyContent: 'center',
        opacity: Math.min(1, opacity * (soft ? 1.2 : 1.6)), transform: soft ? 'none' : `translateX(${(back ? 0.5 - progress : progress - 0.5) * 60}px) scale(${0.92 + 0.12 * opacity})`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: chipSize * 0.5, padding: `${chipSize * 0.3}px ${chipSize * 0.6}px`, borderRadius: chipSize,
          background: soft ? 'rgba(24,24,28,0.9)' : COLORS.accent, border: soft ? `2px solid ${COLORS.accent}` : 'none',
          boxShadow: soft ? 'none' : '0 0 60px rgba(255,122,69,0.55)'}}>
          <svg width={chipSize * 1.3} height={chipSize} viewBox="0 0 26 20" fill={soft ? COLORS.accent : COLORS.background} style={{transform: back ? 'scaleX(-1)' : 'none'}}>
            <path d="M1 1 L12 10 L1 19 Z M13 1 L24 10 L13 19 Z" /></svg>
          <div style={{fontFamily: HEADING_FONT, fontWeight: 800, fontSize: chipSize * 1.25, lineHeight: 1, color: soft ? COLORS.text : COLORS.background, fontVariantNumeric: 'tabular-nums'}}>
            {minutesSeconds(segment.jump.to)}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ===== THANH TẬP GỐC (highlight): các câu được trích tô cam mờ, phần đã phát cam đậm, chấm = vị trí đang phát trong tập gốc =====
const sourceTimeAt = (seconds) => {
  let segment = SEGMENTS[0];
  for (const candidate of SEGMENTS) if (seconds >= candidate.start) segment = candidate;
  if (segment.jump) { const progress = Math.min(1, (seconds - segment.start) / segment.duration); const eased = progress * progress * (3 - 2 * progress); return segment.jump.from + (segment.jump.to - segment.jump.from) * eased; }
  return Math.min(segment.to, segment.from + Math.max(0, seconds - segment.start) * segment.rate);
};
const SourceTimelineBar = () => { const currentFrame = useCurrentFrame(); return <TimelineBar elapsed={currentFrame / FPS} total={TOTAL} frameLayout={FRAME_LAYOUT} />; };
const SourceProgressBar = () => {
  const currentFrame = useCurrentFrame();
  if (!HIGHLIGHTS || HIGHLIGHTS.bar === false) return null;
  const seconds = currentFrame / FPS, sourceDuration = HIGHLIGHTS.sourceDuration, now = sourceTimeAt(seconds);
  const parts = SEGMENTS.filter((segment) => !segment.jump && !segment.freeze);
  const bar = (fromSeconds, widthSeconds, barOpacity) => <div style={{position: 'absolute', left: `${fromSeconds / sourceDuration * 100}%`, width: `${widthSeconds / sourceDuration * 100}%`, top: 0, bottom: 0,
    borderRadius: 4, background: COLORS.accent, opacity: barOpacity}} />;
  const label = {fontFamily: BODY_FONT, fontWeight: 600, fontSize: 24, color: COLORS.text, fontVariantNumeric: 'tabular-nums', whiteSpace: 'nowrap'};
  return (
    <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: SAFE.bottom - 40, height: 40, display: 'flex', alignItems: 'center',
      gap: 18, padding: '0 16px', boxSizing: 'border-box', borderRadius: 40, background: 'rgba(0,0,0,0.5)', opacity: 1 - callToActionProgress(currentFrame)}}>
      <div style={label}>{minutesSeconds(now)}</div>
      <div style={{position: 'relative', flex: 1, height: 8, borderRadius: 4, background: 'rgba(255,255,255,0.18)'}}>
        {parts.map((segment, i) => (
          <React.Fragment key={i}>
            {bar(segment.from, segment.to - segment.from, 0.35)}
            {seconds >= segment.start && bar(segment.from, Math.max(0, Math.min(segment.to, now) - segment.from), 1)}
          </React.Fragment>
        ))}
        <div style={{position: 'absolute', left: `${now / sourceDuration * 100}%`, top: 4, width: 18, height: 18, borderRadius: 9, background: COLORS.text,
          transform: 'translate(-50%, -50%)', boxShadow: '0 0 12px rgba(255,122,69,0.7)'}} />
      </div>
      <div style={label}>{minutesSeconds(sourceDuration)}</div>
    </div>
  );
};

// ===== CẢNH MINH HOẠ VẼ (người dùng chốt 2026-11-04 — như thẻ toàn cảnh của chế độ 1 video): nền tối + 1–3 biểu tượng nét vẽ dần
// ĐÚNG LÚC lời nhắc tới (icons: [[tên, giây timeline]]), mũi tên nối khi `flow`, bên dưới NGUYÊN VĂN câu nói sáng dần theo lời.
// 4–8 s / cảnh, 3–4 cảnh / video; phụ đề tạm ẩn (câu to giữa màn là phụ đề). Biểu tượng: icons.jsx (một nguồn với chế độ 1 video). =====
const Scene = ({lengthInFrames: durationFrames, start, icons, quote, flow = true}) => {
  const currentFrame = useCurrentFrame();
  const iconCount = icons.length, iconSize = iconCount === 1 ? 520 : iconCount === 2 ? 360 : 230;
  const plain = quote.replace(/\*\*/g, '');
  const size = plain.length <= 60 ? 58 : plain.length <= 110 ? 50 : plain.length <= 170 ? 44 : 38;
  const words = []; quote.split(/(\*\*[^*]+\*\*)/).filter(Boolean).forEach((part) => {
    const highlighted = part.startsWith('**'); part.replace(/\*\*/g, '').split(/\s+/).filter(Boolean).forEach((word) => words.push([word, highlighted]));
  });
  const revealFrames = Math.max(1, durationFrames - secondsToFrames(0.8));   // chữ sáng dần đều theo thời lượng cảnh (≈ nhịp nói)
  return (
    <AbsoluteFill style={{opacity: inOut(currentFrame, durationFrames, 8, 5), background: COLORS.background}}>
      <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 30%, rgba(255,122,69,0.18), transparent 60%)'}} />
      <div style={{position: 'absolute', left: SAFE.left, width: SAFE_WIDTH, top: 250, height: 1000, display: 'flex', flexDirection: 'column',
        justifyContent: 'center', gap: 64}}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 18}}>
          {icons.map(([name, at], i) => {
            const appearFrame = secondsToFrames(at - start), progress = popSpring(currentFrame, appearFrame, {damping: 15, stiffness: 150, mass: 0.7});
            return (
              <React.Fragment key={i}>
                {flow && i > 0 && <div style={{opacity: ease(currentFrame, appearFrame - 4, appearFrame + 4)}}><Arrow size={46} /></div>}
                <div style={{position: 'relative', width: iconSize, height: iconSize, opacity: Math.min(1, progress * 1.4), transform: `translateY(${(1 - progress) * 40}px)`}}>
                  <svg width={iconSize} height={iconSize} style={{position: 'absolute', inset: 0}}>
                    <circle cx={iconSize / 2} cy={iconSize / 2} r={iconSize * 0.46} fill="rgba(255,122,69,0.07)" stroke={COLORS.accent} strokeOpacity={0.3} strokeWidth={2}
                      strokeDasharray={`${iconSize * 0.06} ${iconSize * 0.05}`} />
                  </svg>
                  <div style={{position: 'absolute', left: iconSize * 0.18, top: iconSize * 0.18, filter: 'drop-shadow(0 0 18px rgba(255,122,69,0.45))'}}>
                    <Icon name={name} size={iconSize * 0.64} at={appearFrame} stroke={2.8} />
                  </div>
                </div>
              </React.Fragment>
            );
          })}
        </div>
        <div style={{fontFamily: BODY_FONT, fontWeight: 700, fontSize: size, lineHeight: 1.36, color: COLORS.text, textWrap: 'balance', textAlign: 'center'}}>
          {words.map(([word, highlighted], i) => {
            const opacity = ease(currentFrame, 6 + (revealFrames * i) / words.length, 6 + (revealFrames * i) / words.length + 8);
            return <span key={i} style={{opacity: 0.18 + 0.82 * opacity, color: highlighted ? COLORS.accent : COLORS.text}}>{word}{i < words.length - 1 ? ' ' : ''}</span>;
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Nền của lớp tự chuyển toàn màn hình: hiện/ẩn mềm 6 khung, nền tối + quầng cam (như cảnh toàn màn hình của bộ nhận diện)
const FullOverlay = ({children}) => {
  const currentFrame = useCurrentFrame();
  return (
    <AbsoluteFill style={{opacity: ease(currentFrame, 0, 6)}}>
      <AbsoluteFill style={{backgroundColor: COLORS.background}} />
      <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 44%, rgba(255,122,69,0.2), transparent 60%)'}} />
      {children}
    </AbsoluteFill>
  );
};

// backgroundStyle (nền cảnh, selection-guide.md bước 2b): 'grain' chạy ở khuôn ghép; 'blurred-person' cần public/source.mp4 (khuôn 1 video) → ở đây về nền tối mặc định
const OverlayBackground = ({backgroundStyle, children}) => <BackgroundContext.Provider value={{backgroundStyle: backgroundStyle === 'grain' ? 'grain' : null, firstFrame: 0}}>{children}</BackgroundContext.Provider>;
const IllustrationOverlay = ({start, lengthInFrames: durationFrames, backgroundStyle, ...otherProps}) => <OverlayBackground backgroundStyle={backgroundStyle}><Illustration {...otherProps} start={start} lengthInFrames={durationFrames} /></OverlayBackground>;
const DiagramOverlay = ({start, lengthInFrames: durationFrames, backgroundStyle, ...otherProps}) => <OverlayBackground backgroundStyle={backgroundStyle}><Diagram {...otherProps} start={start} lengthInFrames={durationFrames} /></OverlayBackground>;
// MỖI LÚC MỘT CHỖ CHỮ (David chốt 2026-11-08): lớp motion graphic có chữ đang hiện → phụ đề nhường (ẩn đúng khoảng đó, phần
// còn lại của dòng vẫn hiện). Không tính lớp chạy suốt clip (dấu góc, tít ghim, nhãn teaser).
const NO_TEXT_TYPES = new Set(['pinTitle', 'headsUpDisplay', 'teaserTag']);
const yieldParts = (subtitle) => {
  let parts = [{...subtitle, lineStart: subtitle.start, lineEnd: subtitle.end}];
  const layers = CALL_TO_ACTION ? [...HELD_OVERLAYS, {type: 'callToAction', start: TOTAL - CALL_TO_ACTION_SECONDS, end: TOTAL}] : HELD_OVERLAYS;   // màn chốt cũng là một chỗ chữ   // lineStart/lineEnd: mốc gốc của dòng → phần sau tiếp đúng cụm chữ đang nói
  for (const layer of layers) {
    if (NO_TEXT_TYPES.has(layer.type) || layer.end == null) continue;
    parts = parts.flatMap((part) => {
      if (layer.end <= part.start + 0.1 || layer.start >= part.end - 0.1) return [part];
      const remaining = [];
      if (layer.start - part.start >= 0.6) remaining.push({...part, end: layer.start});
      if (part.end - layer.end >= 0.6) remaining.push({...part, start: layer.end});
      return remaining;
    });
  }
  return parts;
};
const TYPES = {illustration: IllustrationOverlay, diagram: DiagramOverlay, pinTitle: PinTitle, action: Action, pow: Pow, title: Title, teaserTag: TeaserTag, headsUpDisplay: HeadsUpDisplay, round: Round, pointer: Pointer,
  nameCard: NameCard, chips: Chips, callout: Callout, replay: Replay, outro: Outro, location: Location, scene: Scene};

// ===== Nhạc nền có hạ âm khi có lời =====
const musicVolume = (currentFrame) => {
  const seconds = currentFrame / FPS;
  const fadeIn = interpolate(seconds, [0, 0.6], [0, 1], clamp), fadeOut = interpolate(seconds, [TOTAL - 1.5, TOTAL], [1, 0], clamp);
  let volume = MUSIC.base;
  if (SUBTITLES.some((subtitle) => seconds > subtitle.start - 0.15 && seconds < subtitle.end + 0.15)) volume = MUSIC.duck;
  if (MUSIC.loudRanges.some(([rangeStart, rangeEnd]) => seconds >= rangeStart && seconds < rangeEnd)) volume = MUSIC.loud;
  return volume * fadeIn * fadeOut;
};
// MUSIC.tracks = [{file: 'lively-1', start, end, gain}] (highlight): mỗi bài một khoảng timeline, chồng mờ 0,8 s ở mối; không có → music.wav
const CROSSFADE_SECONDS = 0.8;
// gain không ghi → mức cân của bài ở hồ sơ chung music.level (một nguồn), rồi mới tới 1
const Track = ({track}) => {
  const startSeconds = Math.max(0, track.start - CROSSFADE_SECONDS);
  const fadeIn = (seconds) => track.start <= 0 ? 1 : interpolate(seconds, [track.start - CROSSFADE_SECONDS, track.start + CROSSFADE_SECONDS], [0, 1], clamp);
  const fadeOut = (seconds) => track.end >= TOTAL ? 1 : interpolate(seconds, [track.end - CROSSFADE_SECONDS, track.end + CROSSFADE_SECONDS], [1, 0], clamp);
  return (
    <Sequence from={secondsToFrames(startSeconds)} durationInFrames={secondsToFrames(Math.min(TOTAL, track.end + CROSSFADE_SECONDS) - startSeconds)} name={`music ${track.file}`} layout="none">
      <Audio src={staticFile(`sound-effects/${track.file}.mp3`)} trimBefore={secondsToFrames(track.from || 0)} loop
        volume={(frameIndex) => { const seconds = startSeconds + frameIndex / FPS; return musicVolume(secondsToFrames(seconds)) * (track.gain ?? PROFILE.music?.level?.[track.file] ?? 1) * fadeIn(seconds) * fadeOut(seconds); }} />
    </Sequence>
  );
};

export const Show = () => {
  const currentFrame = useCurrentFrame();
  const [handle] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(FONT_CHECKS.map((fontCheck) => document.fonts.load(fontCheck, 'Tiếng Việt ĐẾN ĐÂU'))).then(() => continueRender(handle));
  }, [handle]);
  return (
    <AbsoluteFill style={{backgroundColor: COLORS.background}}>
      <AbsoluteFill style={{background: 'radial-gradient(circle at 45% 38%, rgba(255,122,69,0.16), transparent 60%)'}} />
      <AbsoluteFill style={callToActionTransform(callToActionProgress(currentFrame))}>
        {SEGMENTS.map((segment, i) => (
          <Sequence key={segment.id} from={secondsToFrames(segment.start)} durationInFrames={secondsToFrames(segment.duration)} name={segment.id}>
            <Clip segment={segment} />
            {segment.jump && <Rewind segment={segment} />}
            {i > 0 && !SHORT && !segment.jump && !SEGMENTS[i - 1].jump && toneAt(segment.start) !== 'calm' && <Flash />}
          </Sequence>
        ))}
      </AbsoluteFill>
      {CALL_TO_ACTION && (
        <Sequence from={secondsToFrames(TOTAL - CALL_TO_ACTION_SECONDS)} name="closing" layout="none"><AbsoluteFill><CallToActionEnd text={CALL_TO_ACTION.text} kind={CALL_TO_ACTION.kind} /></AbsoluteFill></Sequence>
      )}
      {CALL_TO_ACTION && (
        <Sequence from={secondsToFrames(TOTAL - CALL_TO_ACTION_SECONDS + CALL_TO_ACTION_TICK)} name="ting" layout="none"><Audio src={staticFile('sound-effects/ting.wav')} volume={0.55} /></Sequence>
      )}
      {HELD_OVERLAYS.map((overlay, i) => {
        const OverlayComponent = TYPES[overlay.type];
        let protection = GUARD[String(i)];
        if (!protection && TWO_STATES && !overlay.keep && overlay.type === 'pinTitle') protection = {off: true};
        if (!protection && TWO_STATES && !overlay.keep && CONVERTIBLE_TYPES.has(overlay.type) && !(overlay.type === 'pow' && overlay.start < 0.5))
          protection = {full: true, end: overlay.held ? overlay.end : Math.min(overlay.end, overlay.start + (PROFILE.full_screen_max_seconds ?? Infinity)), offsetY: overlay.y != null ? Math.round(HEIGHT * 0.44 - (overlay.y + 120)) : -260};
        if (protection?.off) return null;   // tít ghim che đầu người nói / tắt theo 2 trạng thái → ẩn
        // TỰ CHUYỂN TOÀN MÀN HÌNH (David chốt 2026-11-04): lớp này sẽ che mặt / thân trên → nền tối che hình, nội dung dời ra giữa
        // khung + phóng nhẹ, dài tối đa 4 giây (protection.end); phụ đề vẫn chạy
        if (protection?.full) {
          const fullScreenLength = secondsToFrames(protection.end) - secondsToFrames(overlay.start);
          return (
            <Sequence key={i} from={secondsToFrames(overlay.start)} durationInFrames={fullScreenLength} name={`${overlay.type} (toàn màn hình)`} layout="none">
              <FullOverlay><CenterContext.Provider value={true}><AbsoluteFill>
                <OverlayComponent {...overlay} lengthInFrames={fullScreenLength} /></AbsoluteFill></CenterContext.Provider></FullOverlay>
            </Sequence>
          );
        }
        const durationFrames = secondsToFrames(overlay.end) - secondsToFrames(overlay.start);
        // CHẶN CỨNG (người dùng chỉ ra nhiều lần: thẻ / chữ đè phụ đề): mọi lớp không toàn màn hình bị cắt ở mép trên dải phụ đề —
        // lưới an toàn như layout.js của chế độ 1 video; component vẫn phải tự neo đáy LOW_Y (cắt chữ = lỗi bố cục, chụp soát phải thấy)
        const guard = !FULLSCREEN.has(overlay.type) && overlay.type !== 'pow' && overlay.type !== 'illustration' && overlay.type !== 'diagram' && !(overlay.type === 'title' && !overlay.over);
        return (
          <Sequence key={i} from={secondsToFrames(overlay.start)} durationInFrames={durationFrames} name={overlay.type} layout="none">
            {guard
              ? <AbsoluteFill><div style={{position: 'absolute', left: 0, top: 0, width: WIDTH, height: CAPTION_TOP - 6, overflow: 'hidden'}}>
                  <AbsoluteFill style={{height: HEIGHT}}><OverlayComponent {...overlay} lengthInFrames={durationFrames} /></AbsoluteFill></div></AbsoluteFill>
              : <AbsoluteFill><OverlayComponent {...overlay} lengthInFrames={durationFrames} /></AbsoluteFill>}
          </Sequence>
        );
      })}
      {SUBTITLES.flatMap((subtitle) => yieldParts(subtitle)).map((subtitle, i) => {
        const durationFrames = secondsToFrames(subtitle.end) - secondsToFrames(subtitle.start);
        return (
          <Sequence key={`s${i}`} from={secondsToFrames(subtitle.start)} durationInFrames={durationFrames} name="sub" layout="none">
            <AbsoluteFill><Caption {...subtitle} lengthInFrames={secondsToFrames(subtitle.lineEnd) - secondsToFrames(subtitle.lineStart)} frameOffset={secondsToFrames(subtitle.start) - secondsToFrames(subtitle.lineStart)} /></AbsoluteFill>
          </Sequence>
        );
      })}
      {TIMELINE_BAR && <SourceProgressBar />}
      {TIMELINE_BAR && !(HIGHLIGHTS && HIGHLIGHTS.bar !== false) && <Sequence from={0} durationInFrames={secondsToFrames(TOTAL)} name="timeline-bar" layout="none"><SourceTimelineBar /></Sequence>}
      {END_CARD && (
        <Sequence from={secondsToFrames(TOTAL)} name="end-card" layout="none"><EndCard {...END_CARD} /></Sequence>
      )}
      {SEGMENTS.filter((segment) => segment.jump && toneAt(segment.start) !== 'calm').map((segment) => (
        <Sequence key={`rewind${segment.id}`} from={Math.max(0, secondsToFrames(segment.start + segment.duration / 2 - 0.21))} name="rewind" layout="none">
          <Audio src={staticFile('sound-effects/transition.wav')} volume={0.32} />
        </Sequence>
      ))}
      {SOUND_EFFECTS.map((soundEffect, i) => (
        <Sequence key={`x${i}`} from={Math.max(0, secondsToFrames(soundEffect.at))} name={soundEffect.file} layout="none">
          <Audio src={staticFile(`sound-effects/${soundEffect.file}.wav`)} volume={soundEffect.volume} />
        </Sequence>
      ))}
      {MUSIC.tracks ? MUSIC.tracks.map((track, i) => <Track key={`m${i}`} track={track} />)
        : <Audio src={staticFile('sound-effects/music.wav')} volume={musicVolume} />}
    </AbsoluteFill>
  );
};
