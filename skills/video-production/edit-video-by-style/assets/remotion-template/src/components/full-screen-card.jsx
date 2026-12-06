// THẺ TOÀN CẢNH (người dùng chốt 2026-11-02): mọi ô thẻ (`card`) không còn đặt nhỏ trên video mà thành một màn hình toàn cảnh —
// hình động của loại thẻ (số chạy, danh sách tick, đồng hồ, biểu đồ, biểu tượng vẽ…) to ở giữa + NGUYÊN VĂN câu người nói (`quote`)
// bên dưới: đầy đủ ý, đúng từng chữ (chỉ sửa chính tả Whisper), KHÔNG tóm tắt. `**từ**` trong quote = tô màu nhấn.
// Mỗi cảnh 4–8 s quanh ý chính (mặt người nói vẫn hiện ~60% video). TỐI GIẢN: một ý · một hình · một câu — có quote thì khung
// thẻ chỉ còn hình động + nhãn, và phụ đề tạm ẩn (captions.jsx) vì câu to giữa màn chính là phụ đề. Podcast: thẻ vẫn ở giữa sân khấu (không dùng file này).
import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, COLORS, SAFE, SAFE_WIDTH, ease, relativeFrame} from '../theme';
import {Card, CardInline} from './overlay';
import {FullShell} from './full-screen';

const TOP = 250, BOTTOM = 1250;   // nội dung toàn cảnh: dưới thanh trên của nền tảng, trên dải phụ đề

export const Quote = ({text, start, at}) => {
  const frame = useCurrentFrame();
  const plain = text.replace(/\*\*/g, '');
  const size = plain.length <= 60 ? 58 : plain.length <= 110 ? 50 : plain.length <= 170 ? 44 : 38;
  const appearFrame = at != null ? relativeFrame(at, start) : 8;
  // tách theo **…**: phần nhấn tô màu; từng từ hiện nối tiếp nhanh (2 khung/từ)
  const parts = text.split(/(\*\*[^*]+\*\*)/).filter(Boolean);
  let wordIndex = 0;
  return (
    <div style={{width: SAFE_WIDTH, fontFamily: BODY, fontWeight: 700, fontSize: size, lineHeight: 1.36, color: COLORS.text, textWrap: 'balance'}}>
      {parts.map((part, i) => {
        const isEmphasis = part.startsWith('**');
        const words = part.replace(/\*\*/g, '').split(/(\s+)/).map((word, j) => {
          if (/^\s+$/.test(word)) return word;
          const wordOpacity = ease(frame, appearFrame + (wordIndex++) * 2, appearFrame + wordIndex * 2 + 6);
          return <span key={`${i}-${j}`} style={{opacity: 0.15 + 0.85 * wordOpacity, color: isEmphasis ? COLORS.accent : COLORS.text}}>{word}</span>;
        });
        // cụm nhấn ngắn (≤ 24 ký tự) không bị xuống dòng giữa chừng ("23 | giờ 22 phút")
        return isEmphasis && part.length <= 28 ? <span key={i} style={{whiteSpace: 'nowrap'}}>{words}</span> : words;
      })}
    </div>
  );
};

import PROFILE from '../profile.json';
// 2 trạng thái: bỏ câu trích dài (phụ đề đã chạy bên dưới) — thẻ chỉ còn hình động + nhãn ngắn
export const CardFull = ({start, quote: quoteText, quoteAt, ...cardProps}) => { const quote = PROFILE.two_states ? null : quoteText;
  // khung ngang: thẻ rộng khoảng 60 % bề ngang, đặt giữa theo cả hai chiều, để thẻ không thành một dải dài trống bên phải
  const {width, height} = useVideoConfig(), isLandscape = width > height;
  const area = isLandscape ? {left: width * 0.2, width: width * 0.6, top: height * 0.12, height: height * 0.76} : {left: SAFE.left, width: SAFE_WIDTH, top: TOP, height: BOTTOM - TOP};
  return (
  <FullShell>
    <div style={{position: 'absolute', ...area, display: 'flex',
      flexDirection: 'column', justifyContent: 'center', gap: 56}}>
      {/* có quote → khung thẻ tối giản: chỉ hình động + nhãn (bỏ tiêu đề/dòng phụ lặp lại câu); variant 'quote' không có hình → bỏ khung */}
      {!(quote && cardProps.variant === 'quote' && !cardProps.icon) && (
        <CardInline.Provider value={quote ? 'min' : true}><Card start={start} {...cardProps} /></CardInline.Provider>
      )}
      {quote && <Quote text={quote} start={start} at={quoteAt} />}
    </div>
  </FullShell>
); };
