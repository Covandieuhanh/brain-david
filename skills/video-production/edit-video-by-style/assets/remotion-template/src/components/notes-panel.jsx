// BẢNG GHI CHÚ CHẠY (khối 07, David chốt 11/11/2026): video dày thông tin (cuộc gọi, hướng dẫn, giải thích dài) — một bảng luôn hiện
// ở phần khung trống, như có người ghi chép hộ người xem: tên phần đang nói + các ý chính cộng dồn theo lời (ý mới sáng cam, ý cũ mờ dần,
// đầy bảng thì ý cũ nhất trôi ra). Chữ viết gọn nhưng trọn ý, chỉ nói điều người nói đã nói (luật video đúng lời David, shared-rules mục 1). Nằm trong lớp phụ đề (không thêm lớp render).
// Cảnh motion graphic đang hiện → bảng nhường (mỗi lúc một chỗ chữ). Dữ liệu scenes.js:
//   export const NOTES = [{section: 'Tự ra quyết định', at: 0, points: [{text: 'một tuần đào tạo từ A đến Z', at: 12.4}, …]}, …];
//   export const NOTES_BOX = {x: .6, y: .11, width: .35, height: .55};   // tuỳ chọn (0–1); có khung chủ thể (frames.js) thì tự đặt cạnh khung
import React from 'react';
import {useCurrentFrame} from 'remotion';
import {BODY, COLORS, HEAD, ease} from '../theme';
import {secondsToFrames} from '../scenes';
import project from '../projects.js';

export const notesPanelBox = (FRAME, customBox, captionTop) => {
  const width = project.width, height = project.height;
  if (customBox) return {x: customBox.x * width, y: customBox.y * height, width: customBox.width * width, height: customBox.height * height};
  if (FRAME) {
    const gap = width * 0.035, x = FRAME.side === 'right' ? width * 0.05 : (FRAME.x + FRAME.width) * width + gap;
    const boxWidth = FRAME.side === 'right' ? FRAME.x * width - gap - width * 0.05 : width * 0.95 - x;
    return {x, y: FRAME.y * height, width: boxWidth, height: captionTop - FRAME.y * height - height * 0.03};
  }
  return {x: width * 0.6, y: height * 0.11, width: width * 0.35, height: height * 0.55};
};

export const NotesPanel = ({data, box, visibility}) => {
  const frame = useCurrentFrame();
  const sectionIndex = data.reduce((found, item, i) => (frame >= secondsToFrames(item.at) ? i : found), -1);
  if (sectionIndex < 0 || visibility <= 0.01) return null;
  const section = data[sectionIndex], headingProgress = ease(frame, secondsToFrames(section.at), secondsToFrames(section.at) + 12);
  const textSize = Math.max(30, Math.min(50, box.width / 21));   // cỡ chữ theo bề rộng bảng (11/11/2026: 36 quá nhỏ, bảng trống nửa dưới)
  const maxItems = Math.max(3, Math.floor((box.height - textSize * 4.6) / (textSize * 2.9)));   // số ý vừa bảng (ý dài 2 dòng)
  const shown = (section.points || []).filter((item) => frame >= secondsToFrames(item.at));
  const visibleItems = shown.slice(-maxItems), newestIndex = shown.length - 1;
  return (
    <div style={{position: 'absolute', left: box.x, top: box.y, width: box.width, opacity: visibility, display: 'flex', flexDirection: 'column', gap: textSize * 0.5}}>
      <div style={{opacity: headingProgress, transform: `translateY(${(1 - headingProgress) * 10}px)`}}>
        <div style={{fontFamily: HEAD, fontWeight: 700, fontSize: textSize * 0.78, letterSpacing: '0.14em', color: COLORS.accent}}>
          {data.length > 1 ? `PHẦN ${sectionIndex + 1}/${data.length}` : 'GHI CHÚ'}</div>
        <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: textSize * 1.7, lineHeight: 1.08, paddingTop: '0.08em', color: COLORS.text,
          textTransform: 'uppercase', textWrap: 'balance'}}>{section.section}</div>
        <div style={{height: 3, width: box.width * 0.18 * headingProgress, background: COLORS.accent, marginTop: textSize * 0.45, borderRadius: 2}} />
      </div>
      {visibleItems.map((item, i) => {
        const itemIndex = shown.length - visibleItems.length + i, appear = ease(frame, secondsToFrames(item.at), secondsToFrames(item.at) + 9), isNewest = itemIndex === newestIndex;
        return (
          <div key={item.at} style={{display: 'flex', gap: textSize * 0.5, alignItems: 'flex-start', opacity: appear * (isNewest ? 1 : 0.62),
            transform: `translateX(${(1 - appear) * 18}px)`}}>
            <div style={{flex: 'none', width: textSize * 0.36, height: textSize * 0.36, borderRadius: '50%', marginTop: textSize * 0.48,
              background: isNewest ? COLORS.accent : COLORS.dim}} />
            <div style={{fontFamily: BODY, fontWeight: isNewest ? 600 : 500, fontSize: textSize, lineHeight: 1.32, color: isNewest ? COLORS.text : COLORS.muted}}>{item.text}</div>
          </div>
        );
      })}
    </div>
  );
};
