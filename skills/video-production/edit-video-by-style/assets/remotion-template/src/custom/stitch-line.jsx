// ĐƯỜNG MAY — tấm trong chỗ trống thật của khung, không che người nói. Hai kiểu còn dùng (hình mẫu The Diary Of A CEO),
// vẽ theo bộ nhận diện chung (asset-library/design-tokens.js):
//   thẻ tên  : {ten_the: {nhan?, ten: {text, at}, vai?: {text, at}}} → tên to + vai trò, lúc người nói tự giới thiệu
//   câu đắt  : {cau: {text, at}}                                 → một câu chữ to theo lời, một từ `*nhấn*`
// Các kiểu tự chế khác (dải chương, nút khâu, bộ vét, thẻ lật, gạch thay, số mốc, mảnh ghép, lời nhắc, khuôn áo) đã xoá; video cũ dựng lại từ lịch sử git.
// Hiệu ứng vào / ra (custom/effects.jsx): truot · lat-3d · xoay-3d · mo-man · phong · nhoe; quet = giây vệt sáng quét qua tấm.
// o = {x, y, w, h} phần khung 0–1, neo góc trên trái. scenes.js: {type: 've', props: {ve: 'DuongMay', o, giuPhuDe: true, …}}
import React from 'react';
import {AbsoluteFill, Easing, useCurrentFrame, useVideoConfig} from 'remotion';
import {BODY, C, HEAD, ease, rel} from '../theme';
import {ChuHien} from '../library/word-reveal';
import {kieuChu} from '../library/motion';
import {vaoRaKieu, QuetSang} from './effects';

const O_MAC_DINH = {x: 0.305, y: 0.075, w: 0.41, h: 0.18};
const dai = (t) => Math.max(1, ...String(t ?? '').replace(/\*/g, '').split('\n').map((l) => l.length));
// Cỡ chữ lớn nhất để chữ vừa ô rộng `r` cao `c`, được xuống tối đa `toiDa` dòng (ngắt ở dấu cách). Tính một dòng thì ô hẹp ở khung ngang
// cho chữ quá nhỏ (lỗi bản xem 27/11/2026: chữ 14–24 px). he = bề ngang một ký tự theo em, du = khoảng đệm theo em, cd = chiều cao dòng.
const coChu = (t, r, c, {toiDa = 2, he = 0.52, du = 0.6, cd = 1.12} = {}) => {
  const tu = String(t ?? '').replace(/\*/g, '').split(/\s+/).filter(Boolean);
  let tot = 0;
  for (let k = 1; k <= Math.min(toiDa, Math.max(1, tu.length)); k++) {
    const dong = k === 1 ? dai(t) : Math.ceil(dai(t) / k) + Math.max(...tu.map((x) => x.length)) * 0.5;   // ngắt ở từ nên dòng dài hơn chia đều
    tot = Math.max(tot, Math.min(c / (k * cd), r / (dong * he + du)));
  }
  return tot;
};
const tien = (f, a, n = 22) => ease(f, a, a + n, 0, 1, Easing.out(Easing.exp));   // tiến độ vẽ 0..1

// Nền tấm: tối, có hạt (nền hạt — kiểu "giấy ảnh"), không làm mờ hình phía sau. v = vaoRaKieu (hiệu ứng vào / ra của cảnh)
const Tam = ({w, h, r, children, v, quet}) => (
  <div style={v.boc}><div style={v.khoi}>
    <div style={{position: 'absolute', inset: 0, borderRadius: r, overflow: 'hidden',
      background: `linear-gradient(180deg, rgba(${C.theRgb},0.93), rgba(${C.theRgb},0.88))`, border: `1.5px solid rgba(${C.sangRgb},0.09)`,
      boxShadow: `0 18px 50px rgba(${C.bongRgb},0.45)`}}>
      <svg width={w} height={h} style={{position: 'absolute', inset: 0, opacity: 0.09, mixBlendMode: 'screen'}}>
        <filter id="hat"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" /></filter>
        <rect width={w} height={h} filter="url(#hat)" />
      </svg>
    </div>
    {children}
    {quet != null && <QuetSang a={quet} w={w} h={h} r={r} />}
  </div></div>
);

export const DuongMay = ({sceneId, start, o = O_MAC_DINH, cau, ten_the, vao = 'truot', ra = 'nhoe', quet}) => {
  const f = useCurrentFrame();
  const {durationInFrames: d, width: W, height: H} = useVideoConfig();
  const kc = kieuChu(sceneId);
  const v = vaoRaKieu(f, d, {vao, ra});
  const qA = quet != null ? rel(quet, start) : null;          // khung bắt đầu vệt sáng quét qua tấm
  const x = o.x * W, y = o.y * H, w = o.w * W, h = o.h * H;
  const box = {position: 'absolute', left: x, top: y, width: w, height: h};

  const pad = h * 0.16, r = h * 0.14;

  // ── thẻ tên + vai trò (tên + vai trò ngay lần đầu người nói tự giới thiệu, ngắn, một lần):
  //    {ten_the: {nhan?, ten: {text, at}, vai: {text, at}}} — chữ nguyên văn lúc người nói tự nói tên / việc đang làm
  if (ten_the) {
    const aT = rel(ten_the.ten.at, start), aV = ten_the.vai ? rel(ten_the.vai.at, start) : Infinity;
    const doc = w < h * 3.2;                                    // ô hẹp (khung dọc): vai trò xuống dưới tên, không đặt bên phải
    const fsT = Math.min(h * (doc ? 0.26 : 0.36), (w * (doc ? 0.8 : 0.5)) / (dai(ten_the.ten.text) * 0.56 + 0.4));
    const pV = f >= aV ? tien(f, aV, 16) : 0;
    return (
      <AbsoluteFill>
        <div style={box}>
          <Tam w={w} h={h} r={r} v={v} quet={qA}>
            <div style={{position: 'absolute', left: pad * 1.3, top: 0, bottom: 0, display: 'flex', alignItems: 'center', gap: pad * 0.9}}>
              <div style={{width: 5, height: h * 0.56, borderRadius: 3, background: C.accent, transform: `scaleY(${tien(f, aT - 6, 14)})`}} />
              <div>
                {ten_the.nhan && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: h * 0.095, letterSpacing: 3, color: C.accent, textTransform: 'uppercase'}}>
                  <ChuHien text={ten_the.nhan} a={2} kieu={kc} /></div>}
                {f >= aT - 1 && <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: fsT, lineHeight: 1.05, color: C.text, textTransform: 'uppercase', letterSpacing: 2}}>
                  <ChuHien text={ten_the.ten.text} a={aT} kieu={kc} /></div>}
                {doc && ten_the.vai && f >= aV - 1 && <div style={{fontFamily: BODY, fontWeight: 700, fontSize: Math.min(h * 0.11, fsT * 0.5), lineHeight: 1.2,
                  color: C.muted, marginTop: h * 0.03, opacity: pV, transform: `translateY(${(1 - pV) * 10}px)`}}>
                  <ChuHien text={ten_the.vai.text} a={aV} kieu={kc} /></div>}
              </div>
            </div>
            {!doc && ten_the.vai && f >= aV - 1 && <div style={{position: 'absolute', right: pad * 1.3, top: 0, bottom: 0, display: 'flex', alignItems: 'center',
              opacity: pV, transform: `translateX(${(1 - pV) * 20}px)`}}>
              <div style={{fontFamily: BODY, fontWeight: 700, fontSize: h * 0.13, lineHeight: 1.2, color: C.muted, textAlign: 'right', whiteSpace: 'pre-line'}}>
                <ChuHien text={ten_the.vai.text} a={aV} kieu={kc} /></div></div>}
          </Tam>
        </div>
      </AbsoluteFill>
    );
  }


  // ── câu đắt (một câu đắt chữ to theo lời, một từ nhấn đổi màu): chữ to giữa tấm
  if (cau) {
    const fsC = Math.min(h * 0.3, coChu(cau.text, w - pad * 2.4, h - pad * 2, {toiDa: 3, he: 0.5, du: 0.4}));
    return (
      <AbsoluteFill>
        <div style={box}>
          <Tam w={w} h={h} r={r} v={v} quet={qA}>
            <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', padding: `0 ${pad * 1.2}px`,
              fontFamily: HEAD, fontWeight: 800, fontSize: fsC, lineHeight: 1.1, color: C.text, textTransform: 'uppercase', textAlign: 'center', whiteSpace: 'pre-line'}}>
              <ChuHien text={cau.text} a={rel(cau.at, start)} kieu={kc} /></div>
          </Tam>
        </div>
      </AbsoluteFill>
    );
  }

  return null;
};
