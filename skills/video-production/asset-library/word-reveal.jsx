// CHỮ HIỆN TỪNG TỪ (khối 07 · luật ở motion.js): một dòng chữ hiện theo kiểu 'mo' | 'muc' | 'dong', không dịch chỗ — chữ đã vào
// là đứng yên. Giữ '\n' (xuống dòng theo cụm nghĩa) và khoảng trắng; style của dòng (font, cỡ, màu) do nơi gọi đặt như cũ.
// TỪ NHẤN theo bộ nhận diện Sang Huỳnh: `*từ*` hoặc `*cụm từ*` → cùng font chữ to (HEAD) đậm, màu nhấn, gạch chân màu nhấn. Mỗi cụm tối đa MỘT chỗ nhấn. Chữ vẫn nguyên văn — dấu * chỉ đánh dấu, không hiện.
import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {tu} from './motion';
import {C, HEAD} from './design-tokens';

// màu và font đọc lúc vẽ (không lúc nạp mã) để theo biến thể của cảnh
export const nhanStyle = () => ({fontFamily: HEAD, fontWeight: 800, color: C.accent, textDecorationLine: 'underline', textDecorationColor: C.accent,
  textDecorationThickness: '0.08em', textUnderlineOffset: '0.14em'});
export const boSao = (t) => String(t ?? '').replace(/\*/g, '');

export const ChuHien = ({text = '', a = 0, kieu = 'mo', style}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  let i = 0, nhan = false;
  return (
    <span style={style}>
      {String(text).split(/(\s+)/).map((w, j) => {
        if (/^\s*$/.test(w)) return w;
        const mo = w.startsWith('*'), dong = w.replace(/[.,!?;:…"'”)]+$/, '').endsWith('*');
        if (mo) nhan = true;
        const st = nhan ? nhanStyle() : null;
        if (dong) nhan = false;
        return <span key={j} style={{display: 'inline-block', whiteSpace: 'pre', ...st, ...tu(f, a, i++, fps, kieu)}}>{w.replace(/\*/g, '')}</span>;
      })}
    </span>
  );
};
