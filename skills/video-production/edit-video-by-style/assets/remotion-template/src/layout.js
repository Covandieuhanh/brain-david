// Bố cục khung xuất. Mọi cảnh luôn được THIẾT KẾ trên khung video gốc (toạ độ dọc 1080×1920 như các component),
// Place đặt chúng vào khung xuất. Chế độ pillar (gốc dọc → xuất ngang 16:9):
//   cột giữa = video dọc thu về cao bằng khung; trái = chủ đề + từ khoá đang nói; phải = danh sách ý (two-sides.jsx)
//   lớp phủ (thẻ, chữ to, tên) → thu nhỏ dải lớp phủ dọc vào ô SLOT ở cột trái
//   cảnh toàn màn hình, phụ đề → thay/đè video ở cột giữa (hai bên vẫn chạy); muốn phủ kín khung ngang thì viết component bản ngang
import React from 'react';
import {AbsoluteFill} from 'remotion';
import output from './output.js';
import project from './projects.js';
import {COLORS, SAFE, SAFE_WIDTH} from './theme';
import {IS_PODCAST, PODCAST_FRAME} from './podcast-frame';
import CAPTIONS from './captions.js';
import PLACEMENT from './position.js';
import HIGHLIGHTS from './highlights.js';
import PROFILE from './profile.json';
import {TIMELINE_BAR_ON} from './progress-bar';
// 2 TRẠNG THÁI (hồ sơ two_states, David chốt 2026-11-04): A = người + phụ đề, B = cảnh toàn màn hình + phụ đề. Lớp chữ không
// toàn màn hình (kinetic, lower, listItem…) KHÔNG được đè lên người → tự vẽ toàn màn hình. Ngoại lệ: thẻ tít mở đầu (hook) và
// ĐIỂM NHẤN TRÊN NGƯỜI 'emphasis' (07/11/2026: làm tối viền, chữ / biểu tượng cạnh mặt — emphasis.jsx tự tránh mặt, vẽ cả khung).
export const TWO = !!PROFILE.two_states && !project.podcast;
export const TWO_KEEP = new Set(['hook', 'emphasis', 'layout']);   // 'layout' tự sắp người + nội dung (layout.jsx)
//   // 'emphasis' = điểm nhấn trên người (David chốt 2026-11-07): được đè lên người, không che mặt

export const PILLAR = output?.layout === 'pillar';
export const OUT = PILLAR ? {width: output.width, height: output.height} : {width: project.width, height: project.height};
export const FULL = new Set(['illustration', 'diagram', 'montage', 'recap', 'converge', 'master', 'generations', 'build', 'action', ...(project.podcast ? [] : ['card', 'callToAction'])]);   // thẻ toàn cảnh (trừ podcast)   // loại cảnh toàn màn hình (thêm loại mới vào đây)

// Cột giữa ghép chồng lên nền ngang nên nằm trong khung bo tròn góc, cách mép trên dưới một lề (David 05/12/2026: "trích xuất hình ảnh
// hay video để ghép chồng lên nhau thì nên cho vào khung có bo tròn các góc"). column-background.py và check-face-coverage.py dùng cùng tỉ lệ.
export const COLUMN_MARGIN = PILLAR ? Math.round(OUT.height * 0.03) : 0, COLUMN_RADIUS = PILLAR ? Math.round(OUT.height * 0.03) : 0;
const columnHeight = OUT.height - 2 * COLUMN_MARGIN;
const centerWidth = Math.round(project.width * columnHeight / project.height / 2) * 2;
const padding = Math.round(OUT.width * 0.05), gap = Math.round(OUT.width * 0.021);
// Vị trí cột video dọc (khoá `column` trong output.js: 'center' mặc định, 'left' hoặc 'right'). Đặt cột sát một bên thì phần còn lại
// thành một vùng liền AREA, rộng gấp đôi mỗi bên khi cột ở giữa, để có nhiều chỗ làm hiệu ứng và chuyển động (David 05/12/2026:
// "có thể đưa video dọc về 2 bên để có nhiều không gian làm motion và hiệu ứng hơn"). column-background.py và check-face-coverage.py dùng cùng công thức.
export const COLUMN_SIDE = PILLAR && ['left', 'right'].includes(output.column) ? output.column : 'center';
const columnX = COLUMN_SIDE === 'left' ? padding : COLUMN_SIDE === 'right' ? OUT.width - padding - centerWidth : Math.round((OUT.width - centerWidth) / 2);
export const CENTER = {x: columnX, y: COLUMN_MARGIN, width: centerWidth, height: columnHeight, radius: COLUMN_RADIUS};
export const AREA = COLUMN_SIDE === 'center' ? null
  : {x: COLUMN_SIDE === 'left' ? columnX + centerWidth + 2 * gap : padding, width: OUT.width - centerWidth - 2 * padding - 2 * gap};
// Khi cột nằm một bên, LEFT và RIGHT là hai nửa của vùng liền, nên các thành phần cũ dùng LEFT, RIGHT vẫn chạy đúng.
const half = AREA ? Math.round((AREA.width - gap) / 2) : 0;
export const LEFT = AREA ? {x: AREA.x, width: half} : {x: padding, width: CENTER.x - padding - gap};
export const RIGHT = AREA ? {x: AREA.x + half + gap, width: AREA.width - half - gap} : {x: CENTER.x + centerWidth + gap, width: OUT.width - CENTER.x - centerWidth - gap - padding};
export const TOP = Math.round(OUT.height * 0.09), BOTTOM = Math.round(OUT.height * 0.91);
export const SLOT = {x: LEFT.x, y: Math.round(OUT.height * 0.47), width: LEFT.width};
const BAND_WIDTH = SAFE_WIDTH, BAND_HEIGHT = SAFE.bottom - SAFE.overlayTop;
export const SLOT_HEIGHT = Math.round(BAND_HEIGHT * SLOT.width / BAND_WIDTH);

// Khung dọc (không pillar): lớp phủ (thẻ, chữ to, hook, tên) được THU NHỎ để thấy hình nhiều hơn. Mặc định đặt ngay TRÊN dải
// phụ đề ở đáy vùng an toàn. LUẬT: lớp phủ KHÔNG được che mặt/người nói (người dùng chốt) → vị trí từng cảnh lấy từ
// position.js (scripts/face-position.py dò mặt, chọn chỗ trống: đỉnh, giữa hay đáy; thu nhỏ thêm nếu cần) hoặc `place: {top, scale}`
// đặt tay trong scenes.js. Component vẫn vẽ trên dải gốc (overlayTop → bottom); Place dời/thu cả dải.
export const OVERLAY_SCALE = 0.78;
// dải phụ đề (đáy vùng an toàn); highlight ở video người nói (highlights.js): thanh tập gốc chiếm đáy, phụ đề lên 40 px → dải cao hơn
export const CAPTION_HEIGHT = CAPTIONS.length ? 140 + (TIMELINE_BAR_ON && !IS_PODCAST ? 40 : 0) : 0;   // thanh thời gian chiếm đáy → phụ đề lên
const OVERLAY_BOTTOM = SAFE.bottom - CAPTION_HEIGHT;                           // đáy dải lớp phủ khi đặt mặc định
export const OVERLAY_TOP = Math.round(OVERLAY_BOTTOM - BAND_HEIGHT * OVERLAY_SCALE);  // đỉnh mặc định

const Scaled = ({x, y, scale, children}) => (
  <div style={{position: 'absolute', left: x, top: y, width: project.width, height: project.height,
    transform: `scale(${scale})`, transformOrigin: '0 0'}}>{children}</div>
);

// Podcast (không có hình gốc): lớp phủ phóng/đặt vào vùng giữa sân khấu (podcast-frame.js: PF.ov) — dọc hoặc ngang toàn khung

// Mép chặn cứng: lớp phủ KHÔNG BAO GIỜ tràn xuống dải phụ đề (người dùng chỉ ra: ô hiệu ứng cao quá dải → phụ đề đè lên).
// Đây là lưới an toàn — component vẫn phải tự vừa dải (chụp thử để thấy phần bị cắt).
const Clip = ({height, children}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: '100%', height, overflow: 'hidden'}}>{children}</div>
);

export const Place = ({type, id, place, children}) => {
  if (!PILLAR) {
    if (FULL.has(type) || type === 'captions' || type === 'emphasis' || type === 'layout' || type === 'drawing' || type === 'sides' || type === 'stage' || type === 'cover' || type === 'endCard' || type === 'wideClip' || type === 'sideClip') return children;
    if (IS_PODCAST) {
      const placement = place || PODCAST_FRAME.overlay;
      const x = PODCAST_FRAME.left - SAFE.left * placement.scale;   // dải lớp phủ canh trái vùng an toàn (ngang: bên phải là vòng micro)
      return <AbsoluteFill><Clip height={PODCAST_FRAME.contentBottom}><Scaled x={x} y={placement.top - SAFE.overlayTop * placement.scale} scale={placement.scale}>{children}</Scaled></Clip></AbsoluteFill>;
    }
    const placement = place || PLACEMENT[id] || {};
    // TỰ CHUYỂN TOÀN MÀN HÌNH (face-position.py: lớp phủ sẽ che mặt / thân trên — David chốt 2026-11-04): nền tối + quầng cam như
    // cảnh toàn màn hình, nội dung dải lớp phủ phóng to đặt giữa khung (phụ đề vẫn chạy ở lớp trên cùng)
    if ((placement.full && placement.full !== false) || (TWO && !TWO_KEEP.has(type) && !place)) {   // đặt tay `place` (ví dụ {full:false} / {top,scale}) = giữ lớp phủ
      const fullScale = Math.min(1.25, (project.width * 0.9) / BAND_WIDTH), bandTop = Math.round(project.height * 0.42 - BAND_HEIGHT * fullScale / 2);
      return (
        <AbsoluteFill style={{background: COLORS.background}}>
          <AbsoluteFill style={{background: `radial-gradient(circle at 50% 42%, rgba(${COLORS.accentRgb},0.2), transparent 60%)`}} />
          <Scaled x={(project.width - BAND_WIDTH * fullScale) / 2 - SAFE.left * fullScale} y={bandTop - SAFE.overlayTop * fullScale} scale={fullScale}>{children}</Scaled>
        </AbsoluteFill>
      );
    }
    const overlayScale = placement.scale || OVERLAY_SCALE, top = placement.top ?? OVERLAY_TOP;
    // Không nền đen mờ sau lớp phủ: thẻ tự có nền sẫm đặc (C.card)
    return (
      <AbsoluteFill>
        <Clip height={OVERLAY_BOTTOM}><Scaled x={SAFE.left * (1 - overlayScale)} y={top - SAFE.overlayTop * overlayScale} scale={overlayScale}>{children}</Scaled></Clip>
      </AbsoluteFill>
    );
  }
  if (type === 'sides' || type === 'stage' || type === 'endCard' || type === 'wideClip' || type === 'sideClip') return children;   // wideClip, sideClip: hình ngang phủ kín khung xuất   // sân khấu podcast: khung dọc riêng, pillar_base ghép vào giữa
  if (FULL.has(type) || type === 'captions' || type === 'emphasis' || type === 'layout' || type === 'drawing') return (
    <AbsoluteFill><div style={{position: 'absolute', left: CENTER.x, top: CENTER.y, width: CENTER.width, height: CENTER.height, borderRadius: CENTER.radius, overflow: 'hidden'}}>
      <Scaled x={0} y={0} scale={CENTER.height / project.height}>{children}</Scaled></div></AbsoluteFill>);
  const scale = SLOT.width / BAND_WIDTH;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: SLOT.x, top: SLOT.y, width: SLOT.width, height: SLOT_HEIGHT, overflow: 'hidden'}}>
        <Scaled x={-SAFE.left * scale} y={-SAFE.overlayTop * scale} scale={scale}>{children}</Scaled>
      </div>
    </AbsoluteFill>
  );
};
