// Intro thương hiệu — bản 7, 23/11/2026 (bản xuất ngày đó mang chữ DAVID TRẦN; khuôn đổi sang DAVID CƯỜNG ngày 03/12/2026), khung ngang 1920×1080, 12,65 giây (cả 2 giây nhạc nhỏ dần ở cuối).
// Độ dài theo hình mẫu: thẻ thương hiệu của kênh lớn 4–11 giây (Mel Robbins khoảng 5, Tony Robbins khoảng 5, Vietcetera
// "10.000 hours" khoảng 10), đặt sau đoạn mở đầu hút người xem. Chỉ 9 cảnh đẹp và ấn tượng nhất, 1 cảnh nhấn (quay chậm, lóe sáng).
// Thay cảnh về sau: sửa scene-list.txt (giữ tên đoạn) rồi cắt lại, không cần sửa code.
// Nhạc: "This Is Everything" — Josh Woodward (CC BY 3.0), trọn câu "And life is all you know, and when it flashed before my eyes,
// I realized, this is everything" (1:58,354–2:11,004); 156,6 BPM, phách 0,3831 s; nhạc nhỏ dần 2 giây sau chữ "everything"
// để nối mềm sang âm thanh chính của video.
import React, { useEffect, useState } from 'react';
import {
  AbsoluteFill, Audio, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, staticFile,
  useCurrentFrame, Easing,
} from 'remotion';
import '@fontsource/barlow-condensed/800.css';

const COLORS = { text: '#F4F4F5', accent: '#D97757' }   // màu cam của logo Claude theo bộ nhận diện chung (05/12/2026);
const HEAD = '"Barlow Condensed", sans-serif';
const WIDTH = 1920;
const BEAT = 0.3831 * 30; // khung hình mỗi phách
const beatFrame = (beat) => Math.round(beat * BEAT);
export const TOTAL_FRAMES = 380; // 12,65 giây
const NAME_BEAT = 23; // phách hiện tên: chữ "This"
const TRANSITION_FRAMES = 12; // độ dài một lần chuyển cảnh (khung hình), một nửa nằm mỗi bên điểm cắt

// [đoạn, phách đầu, phách cuối, chuyển động trong cảnh, kiểu chuyển VÀO cảnh này, nhấn?]
// Kiểu chuyển: bright = tan cảnh qua vệt sáng ấm · zoom = phóng xuyên có nhòe · slide / slideReverse = lướt ngang có nhòe
//   diagonal-wipe = quét chéo mép mềm có đường sáng · blur = mở nét dần (cảnh cũ nhòe tan, cảnh mới nét lại) · ring = mở tròn mềm từ giữa
//   rotate = xoay phóng nhẹ có nhòe · white-flash = lóe trắng ấm (chỉ cho cảnh nhấn)
const SHOTS = [
  ['e01', 0, 3, 'push', null],          // phòng đào tạo, cảnh toàn
  ['e02', 3, 5, 'drift', 'blur'],         // viết sổ
  ['e03', 5, 7, 'push', 'slide'],        // phòng thu talk show
  ['e04', 7, 9, 'push', 'ring'],        // bắt tay ký kết
  ['e05', 9, 11, 'drift', 'rotate'],      // đứng bảng, vest cam
  ['e06', 11, 15, 'close-up', 'white-flash', true], // CẢNH NHẤN: hội trường lớn, "flashed before my eyes" — quay chậm, đẩy vào
  ['e07', 15, 17, 'drift', 'zoom'],     // chia sẻ ở quán
  ['e08', 17, 19, 'push', 'diagonal-wipe'],       // trò chuyện phòng khách
  ['h1', 19, NAME_BEAT, 'push', 'bright'],      // cảnh chào cuối trên du thuyền, "I realized"
];

const ease = Easing.inOut(Easing.cubic);
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' };
const hasTransition = (style) => style && style !== 'cut';

// Mỗi cảnh là một lớp: chuyển động bên trong + hiệu ứng lúc vào (lớp trên) và lúc ra (lớp dưới)
const Layer = ({ src, duration, cameraMove, enterStyle, exitStyle, leadIn, i, emphasized }) => {
  const frame = useCurrentFrame();
  const localFrame = frame - leadIn;
  const progress = interpolate(localFrame, [0, duration], [0, 1], clamp);
  let scale = 1, x = 0;
  if (cameraMove === 'push') scale = interpolate(progress, [0, 1], [1.03, 1.11], { easing: Easing.inOut(Easing.sin) });
  if (cameraMove === 'drift') { scale = 1.09; x = interpolate(progress, [0, 1], i % 2 ? [-30, 30] : [30, -30]); }
  if (cameraMove === 'close-up') scale = interpolate(progress, [0, 1], [1.0, 1.22], { easing: Easing.out(Easing.quad) });

  let opacity = 1, blur = 0, translateX = 0, transitionScale = 1, rotation = 0, brightness = 0, mask;
  if (hasTransition(enterStyle)) {
    const transitionProgress = ease(Math.min(1, Math.max(0, frame / TRANSITION_FRAMES)));
    if (enterStyle === 'bright') { opacity = transitionProgress; brightness = (1 - transitionProgress) * 0.7; }
    if (enterStyle === 'zoom') { opacity = Math.min(1, transitionProgress * 1.8); transitionScale *= 1.28 - 0.28 * transitionProgress; blur = 14 * (1 - transitionProgress); }
    if (enterStyle === 'slide') { opacity = Math.min(1, transitionProgress * 2); translateX = (1 - transitionProgress) * WIDTH * 0.55; blur = 16 * (1 - transitionProgress); }
    if (enterStyle === 'slideReverse') { opacity = Math.min(1, transitionProgress * 2); translateX = -(1 - transitionProgress) * WIDTH * 0.55; blur = 16 * (1 - transitionProgress); }
    if (enterStyle === 'diagonal-wipe') { const maskPosition = -25 + 150 * transitionProgress; mask = `linear-gradient(115deg, #000 ${maskPosition - 22}%, rgba(0,0,0,0) ${maskPosition}%)`; transitionScale *= 1.06 - 0.06 * transitionProgress; }
    if (enterStyle === 'blur') { opacity = transitionProgress; blur = 22 * (1 - transitionProgress); transitionScale *= 1.04 - 0.04 * transitionProgress; }
    if (enterStyle === 'ring') { const radius = 140 * transitionProgress; mask = `radial-gradient(circle at 50% 50%, #000 ${Math.max(0, radius - 18)}%, rgba(0,0,0,0) ${radius}%)`; transitionScale *= 1.08 - 0.08 * transitionProgress; }
    if (enterStyle === 'rotate') { opacity = Math.min(1, transitionProgress * 1.6); rotation = (1 - transitionProgress) * -7; transitionScale *= 1.22 - 0.22 * transitionProgress; blur = 12 * (1 - transitionProgress); }
    if (enterStyle === 'white-flash') { opacity = Math.min(1, transitionProgress * 2.2); brightness = (1 - transitionProgress) * 1.0; transitionScale *= 1.12 - 0.12 * transitionProgress; }
  }
  const totalLength = leadIn + duration + (hasTransition(exitStyle) ? TRANSITION_FRAMES / 2 : 0);
  if (hasTransition(exitStyle)) {
    const exitProgress = ease(Math.min(1, Math.max(0, (frame - (totalLength - TRANSITION_FRAMES)) / TRANSITION_FRAMES)));
    if (exitStyle === 'zoom') { transitionScale *= 1 + 0.3 * exitProgress; blur = Math.max(blur, 14 * exitProgress); }
    if (exitStyle === 'slide') { translateX += -exitProgress * WIDTH * 0.4; blur = Math.max(blur, 16 * exitProgress); }
    if (exitStyle === 'slideReverse') { translateX += exitProgress * WIDTH * 0.4; blur = Math.max(blur, 16 * exitProgress); }
    if (exitStyle === 'bright') brightness = Math.max(brightness, exitProgress * 0.5);
    if (exitStyle === 'diagonal-wipe' || exitStyle === 'ring') transitionScale *= 1 + 0.04 * exitProgress;
    if (exitStyle === 'blur') blur = Math.max(blur, 22 * exitProgress);
    if (exitStyle === 'rotate') { rotation += exitProgress * 6; transitionScale *= 1 + 0.2 * exitProgress; blur = Math.max(blur, 12 * exitProgress); }
    if (exitStyle === 'white-flash') brightness = Math.max(brightness, exitProgress * 0.9);
  }
  return (
    <AbsoluteFill style={{ overflow: 'hidden', opacity, WebkitMaskImage: mask, maskImage: mask }}>
      <OffthreadVideo src={staticFile(`scenes/${src}.mp4`)} startFrom={Math.max(0, 9 - leadIn)} muted
        playbackRate={emphasized ? 0.6 : 1}
        style={{
          width: '100%', height: '100%', objectFit: 'cover',
          transform: `translateX(${x + translateX}px) scale(${scale * transitionScale}) rotate(${rotation}deg)`,
          filter: blur > 0.3 ? `blur(${blur}px)` : undefined,
        }} />
      <AbsoluteFill style={{ background: '#fff1e2', opacity: brightness * 0.65, mixBlendMode: 'screen' }} />
    </AbsoluteFill>
  );
};

// Đường sáng ấm mảnh chạy dọc mép quét chéo
const EdgeSweep = () => {
  const frame = useCurrentFrame();
  const transitionProgress = ease(Math.min(1, Math.max(0, frame / TRANSITION_FRAMES)));
  const maskPosition = -25 + 150 * transitionProgress - 11;
  const opacity = interpolate(frame, [0, 2, TRANSITION_FRAMES - 2, TRANSITION_FRAMES], [0, 1, 1, 0], clamp);
  return (
    <AbsoluteFill style={{
      mixBlendMode: 'screen', opacity,
      background: `linear-gradient(115deg, rgba(0,0,0,0) ${maskPosition - 4}%, rgba(255,196,140,0.75) ${maskPosition}%, rgba(0,0,0,0) ${maskPosition + 4}%)`,
    }} />
  );
};

// Vòng sáng ấm mảnh chạy theo mép mở tròn
const EdgeRing = () => {
  const frame = useCurrentFrame();
  const transitionProgress = ease(Math.min(1, Math.max(0, frame / TRANSITION_FRAMES)));
  const radius = 140 * transitionProgress - 9;
  const opacity = interpolate(frame, [0, 2, TRANSITION_FRAMES - 2, TRANSITION_FRAMES], [0, 0.9, 0.9, 0], clamp);
  return (
    <AbsoluteFill style={{
      mixBlendMode: 'screen', opacity,
      background: `radial-gradient(circle at 50% 50%, rgba(0,0,0,0) ${radius - 3}%, rgba(255,196,140,0.7) ${radius}%, rgba(0,0,0,0) ${radius + 3}%)`,
    }} />
  );
};

// Vệt sáng ấm lóe qua khung (ánh sáng lọt ống kính)
const LightLeak = ({ strength = 0.85, width = 55 }) => {
  const frame = useCurrentFrame();
  const progress = interpolate(frame, [0, 16], [0, 1], { extrapolateRight: 'clamp' });
  const opacity = interpolate(frame, [0, 4, 16], [0, strength, 0], { extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{
      mixBlendMode: 'screen', opacity,
      background: `radial-gradient(ellipse ${width}% 80% at ${-20 + progress * 140}% 45%, rgba(236,160,128,0.95), rgba(217,119,87,0.45) 40%, rgba(0,0,0,0) 72%)`,
    }} />
  );
};

// Tia sáng tỏa từ giữa cho cảnh nhấn
const LightBurst = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 3, 20], [0, 0.9, 0], clamp);
  const radius = interpolate(frame, [0, 20], [10, 90], clamp);
  return (
    <AbsoluteFill style={{
      mixBlendMode: 'screen', opacity,
      background: `radial-gradient(circle at 50% 45%, rgba(255,240,220,0.95) 0%, rgba(255,160,90,0.55) ${radius * 0.4}%, rgba(0,0,0,0) ${radius}%)`,
    }} />
  );
};

// Hạt phim rất nhẹ cho chất điện ảnh
const FilmGrain = () => {
  const frame = useCurrentFrame();
  const seed = Math.floor(frame / 2);
  return (
    <svg width="1920" height="1080" style={{ position: 'absolute', inset: 0, opacity: 0.07, mixBlendMode: 'overlay' }}>
      <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} /></filter>
      <rect width="100%" height="100%" filter="url(#grain)" />
    </svg>
  );
};

// Hai dải đen trên dưới: khung điện ảnh 2,35:1, mở ra từ giữa lúc bắt đầu
const Letterbox = () => {
  const frame = useCurrentFrame();
  const barHeight = interpolate(frame, [0, 10], [540, 131], { extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  return (
    <>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: barHeight, background: '#000' }} />
      <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: barHeight, background: '#000' }} />
    </>
  );
};

// Chốt tên: nền đen, chữ giãn rộng rồi khép dần, hai vạch cam mảnh mở từ giữa, vệt sáng quét qua chữ;
// cuối cùng tên mờ dần cùng lúc nhạc nhỏ dần (khoảng 1,7 giây) để nối mềm sang nội dung chính
const NameReveal = () => {
  const frame = useCurrentFrame();
  const duration = TOTAL_FRAMES - beatFrame(NAME_BEAT);
  const chop = interpolate(frame, [0, 4], [0.55, 0], { extrapolateRight: 'clamp' });
  const reveal = interpolate(frame, [1, 12], [0, 1], { extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  const spacing = interpolate(frame, [0, duration], [0.62, 0.3], { easing: Easing.out(Easing.cubic) });
  const ruleLine = interpolate(frame, [6, 22], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const sweep = interpolate(frame, [16, 40], [-30, 130], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const fadeOut = interpolate(frame, [duration - 52, duration], [1, 0], { ...clamp, easing: Easing.inOut(Easing.sin) });
  const RuleLine = ({ y }) => (
    <div style={{ position: 'absolute', left: '50%', top: y, height: 3, width: 820 * ruleLine, transform: 'translateX(-50%)', background: COLORS.accent }} />
  );
  return (
    <AbsoluteFill style={{ background: 'radial-gradient(ellipse 60% 55% at 50% 50%, #1f130d 0%, #070605 60%, #000 100%)', opacity: fadeOut }}>
      <RuleLine y={540 - 118} />
      <RuleLine y={540 + 115} />
      <div style={{
        position: 'absolute', left: 0, right: 0, top: 540 - 95, textAlign: 'center', opacity: reveal,
        fontFamily: HEAD, fontWeight: 800, fontSize: 168, lineHeight: '190px',
        letterSpacing: `${spacing}em`, paddingLeft: `${spacing}em`, transform: `scale(${0.96 + 0.04 * reveal})`,
        backgroundImage: `linear-gradient(100deg, ${COLORS.text} ${sweep - 12}%, #fff3e6 ${sweep}%, ${COLORS.text} ${sweep + 12}%)`,
        WebkitBackgroundClip: 'text', backgroundClip: 'text', WebkitTextFillColor: 'transparent',
      }}>DAVID CƯỜNG</div>
      <AbsoluteFill style={{ background: '#fff4ea', opacity: chop }} />
    </AbsoluteFill>
  );
};

export const Intro = () => {
  const frame = useCurrentFrame();
  const [renderHandle] = useState(() => delayRender('phông chữ'));
  useEffect(() => {
    document.fonts.load(`800 100px "Barlow Condensed"`, 'DAVID CƯỜNG').then(() => continueRender(renderHandle));
  }, [renderHandle]);
  const openingFade = interpolate(frame, [0, 8], [1, 0], { extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      {SHOTS.map(([src, startBeat, endBeat, cameraMove, enter, emphasized], i) => {
        const exit = i + 1 < SHOTS.length ? SHOTS[i + 1][4] : null;
        const leadIn = hasTransition(enter) ? TRANSITION_FRAMES / 2 : 0;
        const leadOut = hasTransition(exit) ? TRANSITION_FRAMES / 2 : 0;
        const startFrame = beatFrame(startBeat) - leadIn;
        return (
          <Sequence key={src} from={startFrame} durationInFrames={beatFrame(endBeat) + leadOut - startFrame}>
            <Layer src={src} duration={beatFrame(endBeat) - beatFrame(startBeat)} cameraMove={cameraMove} enterStyle={enter} exitStyle={exit} leadIn={leadIn} i={i} emphasized={emphasized} />
          </Sequence>
        );
      })}
      {SHOTS.filter((shot) => shot[4] === 'bright').map(([src, startBeat]) => (
        <Sequence key={`light-leak-${src}`} from={beatFrame(startBeat) - 8} durationInFrames={18}><LightLeak strength={0.7} /></Sequence>
      ))}
      {SHOTS.filter((shot) => shot[4] === 'diagonal-wipe').map(([src, startBeat]) => (
        <Sequence key={`edge-sweep-${src}`} from={beatFrame(startBeat) - TRANSITION_FRAMES / 2} durationInFrames={TRANSITION_FRAMES}><EdgeSweep /></Sequence>
      ))}
      {SHOTS.filter((shot) => shot[4] === 'ring').map(([src, startBeat]) => (
        <Sequence key={`edge-ring-${src}`} from={beatFrame(startBeat) - TRANSITION_FRAMES / 2} durationInFrames={TRANSITION_FRAMES}><EdgeRing /></Sequence>
      ))}
      {SHOTS.filter((shot) => shot[5]).map(([src, startBeat]) => (
        <Sequence key={`light-burst-${src}`} from={beatFrame(startBeat) - 3} durationInFrames={22}><LightBurst /></Sequence>
      ))}
      <Sequence from={0} durationInFrames={18}><LightLeak /></Sequence>
      <Sequence from={0} durationInFrames={beatFrame(NAME_BEAT)}>
        <FilmGrain />
        <Letterbox />
      </Sequence>
      <AbsoluteFill style={{ background: '#000', opacity: openingFade }} />
      <Sequence from={beatFrame(NAME_BEAT)}>
        <NameReveal />
      </Sequence>
      <Audio src={staticFile('intro-music.wav')} />
      <Sequence from={beatFrame(NAME_BEAT)}>
        <Audio src={staticFile('sting.wav')} volume={0.3} />
      </Sequence>
    </AbsoluteFill>
  );
};
