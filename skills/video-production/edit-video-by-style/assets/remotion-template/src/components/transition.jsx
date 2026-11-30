// Chuyển cảnh HIGHLIGHT (skill cut-highlights): ở mỗi mối nhảy sang đoạn khác của tập gốc, ~0,4 s "tua nhanh" —
// tối dần, vệt sáng quét ngang, biểu tượng ⏩ (⏪ khi đoạn kế nằm TRƯỚC trong tập gốc) + mốc phút của đoạn kế trong tập gốc. Người xem thấy ngay đây là đoạn
// trích từ video dài. Vẽ trong lớp phụ đề (trên cùng). Dữ liệu: highlights.js (jumps). Tiếng "vút tua": export-final.py.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import HIGHLIGHTS from '../highlights.js';
import {COLORS, HEAD} from '../theme';

const minutesSeconds = (totalSeconds) => `${Math.floor(totalSeconds / 60)}:${String(Math.floor(totalSeconds % 60)).padStart(2, '0')}`;
// vệt quét: vị trí dọc, dày, dài, lệch pha — cố định để mọi lần render giống nhau
const STREAKS = Array.from({length: 16}, (_, i) => ({y: (i * 137) % 100, height: 2 + (i * 7) % 6, width: 18 + (i * 29) % 40, phase: (i * 0.37) % 1}));

export const Rewind = () => {
  const frame = useCurrentFrame();
  const {fps, width: frameWidth, height: frameHeight} = useVideoConfig();
  const seconds = frame / fps;
  const jump = HIGHLIGHTS?.jumps?.find((x) => seconds >= x.at && seconds < x.at + x.duration);
  if (!jump) return null;
  const progress = (seconds - jump.at) / jump.duration;                      // 0 → 1 trong khoảng chuyển
  const opacity = Math.sin(Math.PI * progress);                   // hiện nhanh, tắt nhanh
  const chipSize = Math.min(54, Math.round(frameWidth * 0.05));
  const back = jump.sourceTo < jump.sourceFrom;               // nhảy lùi trong tập gốc → tua lùi
  const soft = jump.tone === 'calm';                    // tông lắng: tối dần, không vệt quét, chip viền cam (không tiếng vút — export-final.py)
  return (
    <AbsoluteFill style={{background: `rgba(10,10,12,${(soft ? 0.78 : 0.62) * opacity})`}}>
      {!soft && STREAKS.map((streak, i) => {
        const position = ((progress * 2.2 + streak.phase) % 1.4) - 0.4;      // quét trái → phải (tua tới), phải → trái (tua lùi)
        const x = back ? 1 - position - streak.width / 100 : position;
        return <div key={i} style={{position: 'absolute', top: `${streak.y}%`, left: `${x * 100}%`, width: `${streak.width}%`, height: streak.height,
          borderRadius: streak.height, opacity: 0.55 * opacity, background: `linear-gradient(90deg, transparent, ${i % 3 ? COLORS.text : COLORS.accent})`}} />;
      })}
      <div style={{position: 'absolute', left: 0, right: 0, top: frameHeight * 0.42, display: 'flex', justifyContent: 'center',
        opacity: Math.min(1, opacity * (soft ? 1.2 : 1.6)), transform: soft ? 'none' : `translateX(${(back ? 0.5 - progress : progress - 0.5) * 60}px) scale(${0.92 + 0.12 * opacity})`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: chipSize * 0.5, padding: `${chipSize * 0.3}px ${chipSize * 0.6}px`, borderRadius: chipSize,
          background: soft ? 'rgba(24,24,28,0.9)' : COLORS.accent, border: soft ? `2px solid ${COLORS.accent}` : 'none',
          boxShadow: soft ? 'none' : `0 0 60px rgba(${COLORS.accentRgb},0.55)`}}>
          <svg width={chipSize * 1.3} height={chipSize} viewBox="0 0 26 20" fill={soft ? COLORS.accent : COLORS.background} style={{transform: back ? 'scaleX(-1)' : 'none'}}>
            <path d="M1 1 L12 10 L1 19 Z M13 1 L24 10 L13 19 Z" /></svg>
          <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: chipSize * 1.25, lineHeight: 1, color: soft ? COLORS.text : COLORS.background, fontVariantNumeric: 'tabular-nums'}}>
            {minutesSeconds(jump.sourceTo)}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
