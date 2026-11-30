// PHÔNG NỀN CẢNH TOÀN MÀN HÌNH: mặc định nền của biến thể đang vẽ (design-tokens.js). Cảnh có props.backgroundStyle:
//   'blurred-person'  nền = chính video người nói, làm mờ + tối — đồ hoạ nổi trên người, mạch hình ảnh không đứt (thay vì cắt hẳn sang nền tối)
//   'grain'       nền giấy sáng Sang Huỳnh + hạt nhiễu rất nhẹ (cảnh lắng, trích câu)
// source.jsx bọc mỗi cảnh bằng BackgroundContext; FullShell, Illustration, Diagram gọi <SceneBackground /> thay nền riêng khi có backgroundStyle.
import React, {createContext, useContext} from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile} from 'remotion';
import {COLORS} from './design-tokens';

export const BackgroundContext = createContext({backgroundStyle: null, firstFrame: 0});
export const useBackground = () => useContext(BackgroundContext);
const GRAIN = `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.22 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;

export const SceneBackground = ({glow = true}) => {
  const {backgroundStyle, firstFrame} = useBackground();
  return (
    <>
      <AbsoluteFill style={{background: COLORS.background}} />
      {backgroundStyle === 'blurred-person' && (
        <AbsoluteFill style={{overflow: 'hidden'}}>
          <OffthreadVideo src={staticFile('source.mp4')} trimBefore={firstFrame} muted
            style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(28px) brightness(0.42) saturate(0.8)', transform: 'scale(1.08)'}} />
        </AbsoluteFill>
      )}
      {glow && <AbsoluteFill style={{background: `radial-gradient(circle at 45% 38%, rgba(${COLORS.accentRgb},${backgroundStyle === 'blurred-person' ? 0.1 : COLORS.paper ? 0 : 0.16}), transparent 60%)`}} />}
      {backgroundStyle === 'grain' && <AbsoluteFill style={{backgroundImage: GRAIN, opacity: 0.6, mixBlendMode: 'overlay'}} />}
    </>
  );
};
