// Khuôn clip sự kiện (event highlight): học bố cục, thứ tự hiện, chuyển động và nhịp từ clip mẫu "highlight-veltrix-cuoc-hoi-ngo"
// (phiếu học: layout-design/reference-sources/veltrix-event-highlight-2026-12-02.md). Màu và font lấy từ bộ nhận diện chung
// (design-tokens.js) với biến thể vàng kim `event-gold`: ngoại lệ duy nhất dành cho clip sự kiện (shared-identity.md mục 0, David xác nhận 02/12/2026).
// Cấu trúc mỗi clip đọc từ plan.json: mỗi cảnh có kiểu (collage, title, framed, triptych, outro), phách vào và phách ra theo nhịp nhạc.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import {COLORS as BASE_COLORS, THEMES} from './design-tokens';
const COLORS = {...BASE_COLORS, ...THEMES['event-gold']};   // nền tối của bộ chung, màu nhấn vàng kim
import plan from './plan.json';

export const FPS = plan.fps;
const WIDTH = plan.width, HEIGHT = plan.height;
const beatToFrame = (beat) => Math.round(beat * plan.beatSeconds * FPS);
export const TOTAL_FRAMES = beatToFrame(Math.max(...plan.shots.map((shot) => shot.endBeat)));
const HEAD = COLORS.head, BODY = COLORS.body;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const easeOut = (frame, from, to, outFrom = 0, outTo = 1) => interpolate(frame, [from, to], [outFrom, outTo], {...clamp, easing: Easing.out(Easing.cubic)});
const easeInOut = (frame, from, to, outFrom = 0, outTo = 1) => interpolate(frame, [from, to], [outFrom, outTo], {...clamp, easing: Easing.inOut(Easing.cubic)});

// Một tư liệu (video hoặc ảnh) lấp đầy khung chứa; `push` là mức phóng chậm từ đầu tới cuối cảnh (chuyển động máy quay giả).
const Media = ({item, length, push = 0.06, style}) => {
  const frame = useCurrentFrame();
  const scale = 1 + push * (frame / Math.max(1, length)) + (item.zoom || 0);
  const common = {width: '100%', height: '100%', objectFit: 'cover', objectPosition: item.focus || '50% 50%',
    transform: `scale(${scale})`, transformOrigin: item.focus || '50% 50%', ...style};
  return item.type === 'image'
    ? <Img src={staticFile(item.file)} style={common} />
    : <OffthreadVideo src={staticFile(item.file)} startFrom={Math.round((item.from || 0) * FPS)} muted style={common} />;
};

// Nền chung của mọi cảnh có khung: chính tư liệu đó phóng to, làm mờ và tối đi (mẫu dùng nền mờ của cảnh đang chiếu).
const BlurredBackground = ({item, length, darkness = 0.62}) => (
  <AbsoluteFill style={{backgroundColor: COLORS.background}}>
    <AbsoluteFill style={{filter: 'blur(42px) saturate(0.9)', transform: 'scale(1.18)'}}>
      <Media item={item} length={length} push={0.03} />
    </AbsoluteFill>
    <AbsoluteFill style={{backgroundColor: `rgba(17,17,17,${darkness})`}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(17,17,17,0) 40%, rgba(17,17,17,0.75) 100%)'}} />
  </AbsoluteFill>
);

// Thẻ khung bo góc chứa tư liệu: viền vàng kim ánh kim (sáng ở hai góc chéo, đậm ở giữa cạnh, mẫu Veltrix), quầng vàng mờ và bóng mềm.
const GOLD_BORDER_WIDTH = 3;
const FrameCard = ({left, top, width, height, children, opacity = 1, transform = 'none', radius = 22}) => (
  <div style={{position: 'absolute', left, top, width, height, borderRadius: radius, padding: GOLD_BORDER_WIDTH, opacity, transform,
    backgroundImage: `linear-gradient(135deg, ${COLORS.goldTop} 0%, ${COLORS.goldDeep} 22%, ${COLORS.goldMiddle} 50%, ${COLORS.goldDeep} 78%, ${COLORS.goldTop} 100%)`,
    boxShadow: `0 0 26px rgba(${COLORS.accentRgb},0.28), 0 30px 80px rgba(0,0,0,${COLORS.shadowOpacity + 0.15})`}}>
    <div style={{position: 'relative', width: '100%', height: '100%', borderRadius: radius - GOLD_BORDER_WIDTH, overflow: 'hidden', backgroundColor: COLORS.surface}}>
      {children}
    </div>
  </div>
);

// Chữ vàng kim nổi khối: lớp khối đồng đậm đổ xuống dưới tạo độ dày, lớp mặt chữ chuyển màu ánh kim phủ cả phần dấu phía trên.
// Không dùng viền chữ (WebkitTextStroke): font Playfair Display có nét chồng nhau nên viền hiện thành vệt sáng giữa chữ.
const GoldText = ({children, size, style}) => {
  const depth = Math.max(4, Math.round(size * 0.06));
  const extrusion = Array.from({length: depth}, (_, step) => `0 ${step + 1}px 0 ${step < depth / 2 ? COLORS.goldExtrusionLight : COLORS.goldExtrusionDark}`).join(', ');
  const layer = {position: 'absolute', inset: 0, paddingTop: size * 0.22};
  return (
    <div style={{position: 'relative', marginTop: -size * 0.22, whiteSpace: 'nowrap',
      filter: `drop-shadow(0 0 22px rgba(${COLORS.accentRgb},0.32))`, ...style}}>
      <div style={{...layer, color: COLORS.goldExtrusionDark, textShadow: `${extrusion}, 0 ${depth + 8}px 22px rgba(0,0,0,0.7)`}}>{children}</div>
      <div style={{position: 'relative', paddingTop: size * 0.22, backgroundImage: `linear-gradient(180deg, ${COLORS.goldShine} 0%, ${COLORS.goldShine} 22%, ${COLORS.goldTop} 36%, ${COLORS.goldMiddle} 56%, ${COLORS.goldDeep} 76%, ${COLORS.goldMiddle} 90%, ${COLORS.goldTop} 100%)`,
        WebkitBackgroundClip: 'text', color: 'transparent'}}>{children}</div>
    </div>
  );
};

// Nhãn nơi chốn ở góc trên trái của thẻ: chấm màu nhấn và chữ in hoa (mẫu: "• VĂN PHÒNG VELTRIX").
const Chip = ({text, delay = 6}) => {
  const frame = useCurrentFrame();
  const enter = easeOut(frame, delay, delay + 12);
  return (
    <div style={{position: 'absolute', left: 34, top: 30, display: 'flex', alignItems: 'center', gap: 14, padding: '12px 24px 12px 20px',
      borderRadius: 999, backgroundColor: `rgba(17,17,17,0.72)`, border: `1px solid rgba(${COLORS.lightRgb},0.14)`,
      opacity: enter, transform: `translateX(${(1 - enter) * -40}px)`}}>
      <div style={{width: 12, height: 12, borderRadius: 6, backgroundColor: COLORS.accent}} />
      <div style={{fontFamily: BODY, fontWeight: 600, fontSize: 26, letterSpacing: '0.08em', color: COLORS.text, textTransform: 'uppercase'}}>{text}</div>
    </div>
  );
};

// Khối tiêu đề: vạch mảnh trên và dưới mở rộng từ giữa, chữ lớn hiện theo vệt quét trái sang phải, dòng phụ giãn chữ hiện sau.
const TitleBlock = ({title, subtitle, size = 118, delay = 0, exitAt = null}) => {
  const frame = useCurrentFrame();
  const line = easeInOut(frame, delay, delay + 16);
  const wipe = easeOut(frame, delay + 4, delay + 22);
  const spacing = interpolate(frame, [delay + 4, delay + 40], [0.1, 0.04], clamp);
  const sub = easeOut(frame, delay + 16, delay + 30);
  const exit = exitAt == null ? 1 : interpolate(frame, [exitAt, exitAt + 10], [1, 0], clamp);
  // Vạch vàng kim mảnh, hai đầu có chấm tròn (mẫu: vạch mở rộng từ giữa ra).
  const Line = ({width}) => (
    <div style={{position: 'relative', width: width * line, height: 2, backgroundColor: COLORS.accent, opacity: line > 0.01 ? 1 : 0}}>
      {[0, 1].map((side) => <div key={side} style={{position: 'absolute', top: -4, [side ? 'right' : 'left']: -5, width: 10, height: 10, borderRadius: 5,
        backgroundColor: COLORS.goldTop, boxShadow: `0 0 10px rgba(${COLORS.accentRgb},0.8)`}} />)}
    </div>
  );
  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: size * 0.2, opacity: exit}}>
      <Line width={size * 3.2} />
      <div style={{fontFamily: COLORS.titleFont, fontWeight: 700, fontSize: size, lineHeight: 1.15, textTransform: 'uppercase', letterSpacing: `${spacing}em`,
        clipPath: `inset(-80% ${(1 - wipe) * 100}% -40% 0)`}}>
        <GoldText size={size}>{title}</GoldText>
      </div>
      <div style={{fontFamily: BODY, fontWeight: 600, fontSize: Math.max(24, size * 0.27), letterSpacing: '0.32em', color: COLORS.text, textTransform: 'uppercase',
        opacity: sub, transform: `translateY(${(1 - sub) * 14}px)`, whiteSpace: 'nowrap'}}>{subtitle}</div>
      <Line width={size * 2.2} />
    </div>
  );
};

// Cụm ảnh mở đầu: các thẻ nhỏ bay vào theo từng phách rồi xếp thành lưới trên nền tối (mẫu 0–1,5 giây).
const Collage = ({shot, length}) => {
  const frame = useCurrentFrame();
  const beat = plan.beatSeconds * FPS;
  const cardWidth = WIDTH * 0.3, cardHeight = cardWidth * 9 / 16, gap = 28;
  const slots = [[-1, -1], [1, -1], [-1, 1], [1, 1]];
  const directions = [[-1, -0.4], [1, -0.4], [-1, 0.4], [1, 0.4]];
  return (
    <AbsoluteFill>
      <BlurredBackground item={shot.media[0]} length={length} darkness={0.7} />
      {shot.media.slice(0, 4).map((item, index) => {
        const progress = spring({frame: frame - index * beat * 0.5, fps: FPS, config: {damping: 18, stiffness: 120, mass: 0.8}});
        const [slotX, slotY] = slots[index], [directionX, directionY] = directions[index];
        const centerX = WIDTH / 2 + slotX * (cardWidth / 2 + gap / 2), centerY = HEIGHT / 2 + slotY * (cardHeight / 2 + gap / 2);
        const offsetX = (1 - progress) * directionX * WIDTH * 0.6, offsetY = (1 - progress) * directionY * HEIGHT * 0.6;
        return (
          <FrameCard key={index} left={centerX - cardWidth / 2 + offsetX} top={centerY - cardHeight / 2 + offsetY} width={cardWidth} height={cardHeight}
            radius={16} opacity={Math.min(1, progress * 1.4)} transform={`rotate(${(1 - progress) * directionX * 8}deg)`}>
            <Media item={item} length={length} push={0.05} />
          </FrameCard>
        );
      })}
    </AbsoluteFill>
  );
};

// Màn tiêu đề: cụm ảnh lùi ra sau, mờ và tối dần, tiêu đề hiện giữa khung (mẫu 1,5–4 giây).
const TitleScreen = ({shot, length, previous}) => {
  const frame = useCurrentFrame();
  const settle = easeInOut(frame, 0, 14);
  const previousLength = beatToFrame(previous.endBeat) - beatToFrame(previous.startBeat);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: `blur(${settle * 14}px) brightness(${1 - settle * 0.55})`, transform: `scale(${1 + settle * 0.06})`}}>
        {/* Cụm ảnh chạy tiếp từ khung cuối của cảnh trước, không bay vào lại */}
        <Sequence from={-previousLength}><Collage shot={previous} length={previousLength + length} /></Sequence>
      </AbsoluteFill>
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
        <TitleBlock title={plan.title.text} subtitle={plan.title.subtitle} delay={4} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// Cảnh khung: tư liệu trong thẻ bo góc lớn trên nền mờ của chính nó, nhãn nơi chốn, tuỳ chọn tiêu đề phía dưới (mẫu 4–8 giây, 9–11 giây).
const FramedShot = ({shot, length}) => {
  const frame = useCurrentFrame();
  const enter = spring({frame, fps: FPS, config: {damping: 20, stiffness: 150, mass: 0.7}});
  const marginX = WIDTH * 0.035, marginY = HEIGHT * 0.05;
  const item = shot.media[0];
  return (
    <AbsoluteFill>
      <BlurredBackground item={item} length={length} />
      <FrameCard left={marginX} top={marginY} width={WIDTH - marginX * 2} height={HEIGHT - marginY * 2}
        opacity={Math.min(1, 0.45 + enter * 1.5)} transform={`scale(${1.06 - enter * 0.06})`}>
        <Media item={item} length={length} push={shot.push ?? 0.07} />
        {shot.lowerTitle && (
          <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(17,17,17,0) 45%, rgba(17,17,17,0.78) 100%)'}} />
        )}
        {shot.chip && <Chip text={shot.chip} />}
        {shot.lowerTitle && (
          <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: HEIGHT * 0.1}}>
            <TitleBlock title={shot.lowerTitle.text} subtitle={shot.lowerTitle.subtitle} size={74} delay={8} />
          </AbsoluteFill>
        )}
      </FrameCard>
    </AbsoluteFill>
  );
};

// Chia ba khung dọc: ba tư liệu trượt lên lần lượt theo nửa phách, cùng chạy song song (mẫu 12–14 giây).
const Triptych = ({shot, length}) => {
  const frame = useCurrentFrame();
  const beat = plan.beatSeconds * FPS;
  const gap = 22, marginX = WIDTH * 0.035, marginY = HEIGHT * 0.05;
  const panelWidth = (WIDTH - marginX * 2 - gap * 2) / 3, panelHeight = HEIGHT - marginY * 2;
  return (
    <AbsoluteFill>
      <BlurredBackground item={shot.media[1] || shot.media[0]} length={length} darkness={0.7} />
      {shot.media.slice(0, 3).map((item, index) => {
        const progress = spring({frame: frame - index * beat * 0.33, fps: FPS, config: {damping: 20, stiffness: 140, mass: 0.7}});
        return (
          <FrameCard key={index} left={marginX + index * (panelWidth + gap)} top={marginY + (1 - progress) * HEIGHT * 0.5}
            width={panelWidth} height={panelHeight} opacity={Math.min(1, 0.3 + progress * 1.6)}>
            <Media item={item} length={length} push={0.05} />
          </FrameCard>
        );
      })}
    </AbsoluteFill>
  );
};

// Màn kết: tư liệu cuối mờ và tối dần, tiêu đề hiện lại, rồi tắt về đen ở phách cuối (mẫu 19,5–24,6 giây).
const Outro = ({shot, length}) => {
  const frame = useCurrentFrame();
  const dim = easeInOut(frame, 0, 18);
  const blackout = interpolate(frame, [length - beatToFrame(1.5), length - 2], [0, 1], clamp);
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <AbsoluteFill style={{filter: `blur(${dim * 16}px) brightness(${1 - dim * 0.6})`, transform: `scale(${1.02 + dim * 0.05})`}}>
        <Media item={shot.media[0]} length={length} push={0.04} />
      </AbsoluteFill>
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
        <TitleBlock title={plan.title.text} subtitle={plan.title.subtitle} delay={10} />
      </AbsoluteFill>
      <AbsoluteFill style={{backgroundColor: '#000', opacity: blackout}} />
    </AbsoluteFill>
  );
};

// Chớp sáng chuyển cảnh: một vệt sáng màu kem loé lên rồi tắt quanh mối cắt (mẫu khoảng 8,5 giây).
const Flash = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 4, 12], [0, 0.85, 0], clamp);
  return <AbsoluteFill style={{background: `radial-gradient(ellipse at 30% 40%, ${COLORS.text} 0%, rgba(${COLORS.accentRgb},0.6) 55%, rgba(${COLORS.accentRgb},0) 100%)`,
    opacity, mixBlendMode: 'screen'}} />;
};

const SCENE_OF = {collage: Collage, title: TitleScreen, framed: FramedShot, triptych: Triptych, outro: Outro};

export const EventHighlight = () => {
  const musicFadeOut = beatToFrame(plan.music.fadeOutBeats ?? 3);
  return (
    <AbsoluteFill style={{backgroundColor: COLORS.background}}>
      {plan.shots.map((shot, index) => {
        const from = beatToFrame(shot.startBeat), length = beatToFrame(shot.endBeat) - from;
        const Scene = SCENE_OF[shot.kind];
        const previous = plan.shots[index - 1];
        return (
          <Sequence key={shot.id} from={from} durationInFrames={length} name={shot.id}>
            <Scene shot={shot} length={length} previous={previous} />
          </Sequence>
        );
      })}
      {plan.shots.filter((shot) => shot.transitionIn === 'flash').map((shot) => (
        <Sequence key={`flash-${shot.id}`} from={beatToFrame(shot.startBeat) - 4} durationInFrames={14}><Flash /></Sequence>
      ))}
      <Audio src={staticFile(plan.music.file)} volume={(f) => plan.music.volume * Math.min(interpolate(f, [0, 8], [0, 1], clamp),
        interpolate(f, [TOTAL_FRAMES - musicFadeOut, TOTAL_FRAMES], [1, 0], clamp))} />
      {plan.shots.filter((shot) => shot.sound).map((shot) => (
        <Sequence key={`sound-${shot.id}`} from={Math.max(0, beatToFrame(shot.startBeat) - (shot.soundLead ?? 6))}>
          <Audio src={staticFile(shot.sound)} volume={shot.soundVolume ?? 0.35} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
