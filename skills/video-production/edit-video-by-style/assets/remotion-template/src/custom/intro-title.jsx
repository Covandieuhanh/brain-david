// INTRO RIÊNG CỦA VIDEO (khối 06, khung ba đoạn): mọi video từ 1 phút có intro 3–6 giây phủ trên ba đến năm cảnh câm đẹp nhất.
// Chữ chỉ có tên "TRAINER DAVID CƯỜNG", một dòng, cỡ nhỏ, không cố định một chỗ: tự đọc vị trí mặt (faces.js) và đặt vào vùng trống lớn nhất quanh mặt (trên, dưới, trái hoặc phải), không bao giờ che mặt (David 01/12/2026: "hiển thị chữ ở chỗ nào cũng được nhưng phải phù hợp để không bị che mặt"); một lớp tối mềm sau chữ giúp đọc rõ trên mọi cảnh.
// Học từ intro của các kênh hình mẫu (Jessie Luong xem 01/12/2026 trên ba video: intro là đoạn ghép cảnh điện ảnh có nhạc, không đặt chữ lên hình; The Diary Of A CEO, Mel Robbins Podcast, Ali Abdaal): hình là nhân vật chính, chữ là một dòng tên khoảng 5,5 % chiều cao khung ở giữa màn hình (David 01/12/2026: "cần chữ kích thước to hơn"),
// hiệu ứng nằm ở nhịp cắt cảnh. Nhịp: hai dải đen điện ảnh trượt vào → mỗi lần đổi cảnh chớp sáng và một vệt sáng ấm quét chéo →
// chữ giãn rộng rồi khít lại, vạch màu nhấn chạy từ giữa ra, vệt sáng lướt qua chữ → dải đen rút ra, nhường nội dung chính.
// props: title (chữ màu nhấn, mặc định "TRAINER"), big (tên, mặc định "DAVID CƯỜNG"), titleAt (giây kể từ đầu intro khi chữ vào),
//        cuts: giây đổi cảnh tính từ đầu intro (mặc định chia đều bốn cảnh). eyebrow, bigAt giữ để dự án cũ vẫn chạy, không dùng.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {COLORS, HEAD} from '../library/design-tokens';
import {EASE, toFrames, progress} from '../library/motion';
import FACES from '../faces.js';

// Chọn chỗ đặt chữ tránh mặt: vùng mặt là hợp mọi người trong cảnh cộng đệm; so bốn vùng trống (trên, dưới, trái, phải)
// trong phần khung giữa hai dải đen, chỉ nhận vùng chứa vừa dòng chữ, rồi lấy vùng rộng rãi nhất. Không có dữ liệu mặt thì đặt giữa khung.
const chooseTextPlace = (face, textWidth, textHeight, frameWidth, frameHeight, barHeight) => {
  const people = face?.people?.length ? face.people : face ? [face] : [];
  if (!people.length) return {x: frameWidth / 2, y: frameHeight / 2};
  const padding = 0.04;
  const faceLeft = Math.max(0, Math.min(...people.map((person) => person.left ?? person.centerX - person.width / 2)) - padding) * frameWidth;
  const faceRight = Math.min(1, Math.max(...people.map((person) => person.right ?? person.centerX + person.width / 2)) + padding) * frameWidth;
  const faceTop = Math.max(0, Math.min(...people.map((person) => person.top ?? person.centerY - person.height / 2)) - padding) * frameHeight;
  const faceBottom = Math.min(1, Math.max(...people.map((person) => person.bottom ?? person.centerY + person.height / 2)) + padding) * frameHeight;
  const top = barHeight, bottom = frameHeight - barHeight, edge = frameWidth * 0.04;
  const candidates = [
    {width: frameWidth - 2 * edge, height: faceTop - top, x: frameWidth / 2, y: (top + faceTop) / 2},
    {width: frameWidth - 2 * edge, height: bottom - faceBottom, x: frameWidth / 2, y: (faceBottom + bottom) / 2},
    {width: faceLeft - edge, height: bottom - top, x: (edge + faceLeft) / 2, y: (top + bottom) / 2},
    {width: frameWidth - edge - faceRight, height: bottom - top, x: (faceRight + frameWidth - edge) / 2, y: (top + bottom) / 2},
  ].filter((place) => place.width >= textWidth && place.height >= textHeight);
  if (!candidates.length) return {x: frameWidth / 2, y: (faceBottom + bottom) / 2};
  // vùng tốt nhất: dư nhiều nhất theo chiều chật hơn
  const room = (place) => Math.min(place.width / textWidth, place.height / textHeight);
  return candidates.sort((first, second) => room(second) - room(first))[0];
};

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};

export const IntroTitle = ({sceneId, title = 'TRAINER', big = 'DAVID CƯỜNG', titleAt = 0.35, cuts}) => {
  const frame = useCurrentFrame(); const {fps, width: frameWidth, height: frameHeight, durationInFrames: duration} = useVideoConfig();
  const frameAt = (seconds) => toFrames(seconds, fps);
  const totalSeconds = duration / fps;
  const cutTimes = cuts ?? [1, 2, 3].map((i) => (totalSeconds * i) / 4);
  const isLandscape = frameWidth > frameHeight;
  // dải đen điện ảnh: cao 9 % (ngang) hoặc 7 % (dọc) mỗi dải, vào trong 12 khung đầu, rút ra trong 10 khung cuối
  const barHeight = frameHeight * (isLandscape ? 0.09 : 0.07);
  const barIn = progress(frame, 0, 12, EASE.enter);
  const barOut = interpolate(frame, [duration - 10, duration], [0, 1], {...clamp, easing: EASE.exit});
  const barOffset = barHeight * (1 - barIn + barOut);
  // chớp sáng ở đầu intro và ở mỗi lần đổi cảnh
  const flash = [0, ...cutTimes].reduce((sum, seconds) => sum + interpolate(frame, [frameAt(seconds) - 1, frameAt(seconds), frameAt(seconds) + 7], [0, seconds === 0 ? 0.55 : 0.4, 0], clamp), 0);
  // vệt sáng ấm (màu nhấn) quét chéo qua khung sau mỗi lần đổi cảnh
  const leaks = [0, ...cutTimes].map((seconds) => interpolate(frame, [frameAt(seconds), frameAt(seconds) + 22], [-0.4, 1.4], clamp));
  // chữ: giãn rộng rồi khít lại, mờ thành rõ
  const textProgress = progress(frame, frameAt(titleAt), 26, EASE.enter);
  const ruleProgress = progress(frame, frameAt(titleAt) + 8, 18, EASE.enter);
  const sweep = interpolate(frame, [frameAt(titleAt) + 26, frameAt(titleAt) + 48], [-0.3, 1.3], clamp);
  const textExit = interpolate(frame, [duration - 12, duration - 2], [1, 0], clamp);
  const fontSize = Math.round(Math.min(frameHeight * (isLandscape ? 0.055 : 0.034), frameWidth * 0.05));
  const letterSpacing = fontSize * (0.18 + 0.5 * (1 - textProgress));
  const textStyle = {fontFamily: HEAD, fontWeight: 700, fontSize, lineHeight: 1.25, letterSpacing, whiteSpace: 'nowrap', paddingTop: '0.12em'};
  // bề rộng dòng chữ ước tính (chữ đậm khoảng 0,68 cỡ chữ mỗi ký tự cộng giãn chữ và dấu chấm giữa)
  const textWidth = (title.length + big.length) * fontSize * (0.68 + 0.18) + fontSize * 1.4;
  const textHeight = fontSize * 2.2;
  const place = chooseTextPlace(FACES[sceneId], textWidth, textHeight, frameWidth, frameHeight, barHeight);
  const dotStyle = {display: 'inline-block', width: fontSize * 0.28, height: fontSize * 0.28, borderRadius: '50%', margin: `0 ${fontSize * 0.55}px`, verticalAlign: '0.22em'};
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* viền tối nhẹ quanh khung cho chất điện ảnh, giữa khung để nguyên hình */}
      <AbsoluteFill style={{opacity: barIn * (1 - barOut), background: 'radial-gradient(ellipse 85% 75% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.38) 100%)'}} />
      {leaks.map((position, i) => position > -0.4 && position < 1.4 && (
        <AbsoluteFill key={i} style={{mixBlendMode: 'screen', opacity: 0.55 * Math.sin(Math.PI * (position + 0.4) / 1.8),
          background: `linear-gradient(115deg, transparent ${position * 100 - 30}%, rgba(${COLORS.accentRgb},0.55) ${position * 100 - 8}%, rgba(255,226,180,0.6) ${position * 100}%, rgba(${COLORS.accentRgb},0.4) ${position * 100 + 8}%, transparent ${position * 100 + 30}%)`}} />
      ))}
      <AbsoluteFill style={{background: '#fff', opacity: Math.min(0.6, flash)}} />
      {/* hai dải đen điện ảnh */}
      <div style={{position: 'absolute', left: 0, right: 0, top: -barOffset, height: barHeight, background: '#0b0b0d'}} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: -barOffset, height: barHeight, background: '#0b0b0d'}} />
      {/* lớp tối mềm hình elip sau chữ để chữ nhỏ vẫn đọc rõ trên mọi cảnh */}
      <AbsoluteFill style={{opacity: textProgress * textExit * 0.8, background: `radial-gradient(ellipse ${fontSize * 16}px ${fontSize * 3.2}px at ${place.x}px ${place.y}px, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0.25) 55%, rgba(0,0,0,0) 100%)`}} />
      {/* chữ ký một dòng ở vùng trống quanh mặt */}
      <div style={{position: 'absolute', left: place.x, top: place.y, transform: 'translate(-50%, -50%)', display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        <div style={{position: 'relative', opacity: textProgress * textExit, filter: textProgress < 1 ? `blur(${(1 - textProgress) * 6}px)` : undefined,
          textShadow: '0 2px 12px rgba(0,0,0,0.55)'}}>
          <div style={textStyle}><span style={{color: COLORS.accent}}>{title}</span><span style={{...dotStyle, background: COLORS.accent}} /><span style={{color: '#fff'}}>{big}</span></div>
          {/* vệt sáng lướt qua chữ */}
          <div style={{...textStyle, position: 'absolute', inset: 0, color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text', textShadow: 'none',
            backgroundImage: `linear-gradient(105deg, transparent ${sweep * 100 - 10}%, rgba(255,255,255,0.95) ${sweep * 100}%, transparent ${sweep * 100 + 10}%)`}}>
            <span>{title}</span><span style={dotStyle} /><span>{big}</span></div>
        </div>
        <div style={{width: fontSize * 7 * ruleProgress, height: Math.max(2, fontSize * 0.06), borderRadius: 2, background: COLORS.accent, marginTop: fontSize * 0.18,
          opacity: textExit}} />
      </div>
    </AbsoluteFill>
  );
};
