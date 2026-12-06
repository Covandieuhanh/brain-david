// INTRO RIÊNG CỦA VIDEO (khối 06, khung ba đoạn): mọi video từ 1 phút có intro 3–6 giây phủ trên ba đến năm cảnh câm đẹp nhất, nhạc tăng khoảng 10 dB.
// Chữ chỉ có tên "TRAINER • DAVID CƯỜNG", một dòng, không cố định một chỗ: tự đọc vị trí mặt (faces.js) và đặt vào vùng trống lớn nhất quanh mặt (trên, dưới, trái hoặc phải), không bao giờ che mặt (David 01/12/2026: "hiển thị chữ ở chỗ nào cũng được nhưng phải phù hợp để không bị che mặt").
// Học từ intro của các kênh hình mẫu (Jessie Luong xem 01/12/2026: intro là đoạn ghép cảnh điện ảnh có nhạc; The Diary Of A CEO, Mel Robbins Podcast, Ali Abdaal): hình là nhân vật chính, chữ là một dòng tên khoảng 5,5 % chiều cao khung (David 01/12/2026: "cần chữ kích thước to hơn"),
// hiệu ứng nằm ở nhịp cắt cảnh: cảnh đổi bằng cắt thẳng đúng phách nhạc (mốc cuts), không chớp sáng, không vệt sáng.
// Chuyển động theo bộ luật trong library/motion.js (viết lại 06/12/2026, David duyệt: không mờ dần, không mờ nhoè, bo góc mềm):
// hai dải đen điện ảnh trượt vào trong 8 khung → thẻ tên nền đặc bo tròn mở rộng từ giữa trong 8 khung → chữ TRAINER trượt lên trong khe, chấm cam nảy, tên trượt lên sau 4 khung
// → vạch cam vẽ từ giữa ra → cuối intro thẻ tên trượt xuống và tắt trong 5 khung, dải đen rút ra, nhường nội dung chính.
// props: title (chữ màu nhấn, mặc định "TRAINER"), big (tên, mặc định "DAVID CƯỜNG"), titleAt (giây kể từ đầu intro khi thẻ tên vào),
//        cuts: giây đổi cảnh tính từ đầu intro (mặc định chia đều bốn cảnh; chỉ dùng để chữ vào ngay sau một lần cắt nếu titleAt không ghi). eyebrow, bigAt giữ để dự án cũ vẫn chạy, không dùng.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {COLORS, HEAD} from '../library/design-tokens';
import {EASE, toFrames, progress, reveal, leave, solid, cardShadow} from '../library/motion';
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

export const IntroTitle = ({sceneId, title = 'TRAINER', big = 'DAVID CƯỜNG', titleAt = 0.35}) => {
  const frame = useCurrentFrame(); const {fps, width: frameWidth, height: frameHeight, durationInFrames: duration} = useVideoConfig();
  const isLandscape = frameWidth > frameHeight, shortSide = Math.min(frameWidth, frameHeight);
  // dải đen điện ảnh: cao 9 % (ngang) hoặc 7 % (dọc) mỗi dải, trượt vào trong 8 khung đầu, rút ra trong 6 khung cuối
  const barHeight = frameHeight * (isLandscape ? 0.09 : 0.07);
  const barOffset = barHeight * (1 - progress(frame, 0, 8, EASE.enter) + progress(frame, duration - 6, 6, EASE.exit));
  const fontSize = Math.round(Math.min(frameHeight * (isLandscape ? 0.055 : 0.034), frameWidth * 0.05));
  const letterSpacing = fontSize * 0.12;
  const textStyle = {fontFamily: HEAD, fontWeight: 700, fontSize, lineHeight: 1.25, letterSpacing, whiteSpace: 'nowrap', paddingTop: '0.12em', display: 'inline-block'};
  // bề rộng thẻ tên ước tính (chữ đậm khoảng 0,68 cỡ chữ mỗi ký tự cộng giãn chữ, chấm giữa và lề trong của thẻ)
  const textWidth = (title.length + big.length) * fontSize * (0.68 + 0.12) + fontSize * 3.4;
  const textHeight = fontSize * 2.6;
  const place = chooseTextPlace(FACES[sceneId], textWidth, textHeight, frameWidth, frameHeight, barHeight);
  const start = toFrames(titleAt, fps);
  // thẻ tên: hiện đặc rồi mở rộng từ giữa (bề rộng khe tăng từ 30 % lên đủ) trong 8 khung; ra nhanh hơn vào: trượt xuống và tắt trong 5 khung
  const open = progress(frame, start, 8, EASE.enter);
  const exitTravel = progress(frame, duration - 7, 5, EASE.exit);
  const cardOpacity = Math.min(solid(frame, start), leave(frame, duration - 2, 5));
  // chữ trượt lên trong khe của thẻ (khe che phần chữ chưa tới), từng cụm cách nhau 4 khung; vạch cam vẽ từ giữa ra sau khi tên đứng
  const word = (delay) => ({...textStyle, ...reveal(frame, start + delay, {distance: fontSize * 0.9, direction: 'up'})});
  const ruleProgress = progress(frame, start + 12, 10, EASE.enter);
  const dotStyle = {display: 'inline-block', width: fontSize * 0.28, height: fontSize * 0.28, borderRadius: '50%', margin: `0 ${fontSize * 0.55}px`, verticalAlign: '0.22em', background: COLORS.accent,
    ...reveal(frame, start + 6, {kind: 'pop'})};
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* hai dải đen điện ảnh, màu đặc */}
      <div style={{position: 'absolute', left: 0, right: 0, top: -barOffset, height: barHeight, background: '#0b0b0d'}} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: -barOffset, height: barHeight, background: '#0b0b0d'}} />
      {/* thẻ tên nền đặc bo tròn ở vùng trống quanh mặt, bóng mềm lệch xuống, không phát sáng */}
      <div style={{position: 'absolute', left: place.x, top: place.y, opacity: cardOpacity,
        transform: `translate(-50%, -50%) translateY(${(exitTravel * fontSize * 0.6).toFixed(2)}px)`, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        <div style={{background: 'rgba(17,17,17,0.86)', borderRadius: fontSize * 0.9, boxShadow: cardShadow(shortSide),
          padding: `${fontSize * 0.35}px ${fontSize * 0.9}px`, overflow: 'hidden', clipPath: `inset(0 ${((1 - open) * 35).toFixed(2)}% round ${fontSize * 0.9}px)`}}>
          <div style={{display: 'flex', alignItems: 'center', overflow: 'hidden'}}>
            <span style={{...word(2), color: COLORS.accent}}>{title}</span>
            <span style={dotStyle} />
            <span style={{...word(6), color: '#fff'}}>{big}</span>
          </div>
        </div>
        <div style={{width: fontSize * 7 * ruleProgress, height: Math.max(3, fontSize * 0.08), borderRadius: fontSize, background: COLORS.accent, marginTop: fontSize * 0.28}} />
      </div>
    </AbsoluteFill>
  );
};
