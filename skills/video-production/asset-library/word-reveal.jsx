// CHỮ HIỆN TỪNG TỪ (khối 07 · luật ở motion.js): một dòng chữ hiện đặc theo kiểu 'rise' | 'ink' | 'line'; chữ đã vào
// trượt ngắn rồi đứng yên, không mờ nhoè. Giữ '\n' (xuống dòng theo cụm nghĩa) và khoảng trắng; style của dòng (font, cỡ, màu) do nơi gọi đặt như cũ.
// TỪ NHẤN theo bộ nhận diện Sang Huỳnh: `*từ*` hoặc `*cụm từ*` → cùng font chữ to (HEAD) đậm, màu nhấn, gạch chân màu nhấn. Mỗi cụm tối đa MỘT chỗ nhấn. Chữ không đổi — dấu * chỉ đánh dấu, không hiện.
import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {wordStyle} from './motion';
import {COLORS, HEAD} from './design-tokens';

// màu và font đọc lúc vẽ (không lúc nạp mã) để theo biến thể của cảnh
export const emphasisStyle = () => ({fontFamily: HEAD, fontWeight: 800, color: COLORS.accent, textDecorationLine: 'underline', textDecorationColor: COLORS.accent,
  textDecorationThickness: '0.08em', textUnderlineOffset: '0.14em'});
export const stripAsterisks = (text) => String(text ?? '').replace(/\*/g, '');

export const WordReveal = ({text = '', startFrame = 0, variant = 'rise', style}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  let i = 0, inEmphasis = false;
  return (
    <span style={style}>
      {String(text).split(/(\s+)/).map((word, j) => {
        if (/^\s*$/.test(word)) return word;
        const opensEmphasis = word.startsWith('*'), closesEmphasis = word.replace(/[.,!?;:…"'”)]+$/, '').endsWith('*');
        if (opensEmphasis) inEmphasis = true;
        const emphasisCss = inEmphasis ? emphasisStyle() : null;
        if (closesEmphasis) inEmphasis = false;
        return <span key={j} style={{display: 'inline-block', whiteSpace: 'pre', ...emphasisCss, ...wordStyle(frame, startFrame, i++, fps, variant)}}>{word.replace(/\*/g, '')}</span>;
      })}
    </span>
  );
};
