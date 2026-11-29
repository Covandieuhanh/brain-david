#!/usr/bin/env node
// SOÁT CẢNH TRƯỚC KHI RENDER (khối 17, 2026-11-06): đọc kịch bản, báo lỗi đo được — không sửa gì, không render.
//   node review-scenes.mjs <dự án>     → in ra + ghi checks/scene-review.md · mã thoát 1 nếu có P0
// Mỗi lỗi một dòng: t=… · cảnh · vấn đề → cách sửa.
//   P0 hỏng hình / sai nội dung — phải sửa · P1 làm yếu video — nên sửa · P2 tinh chỉnh, giữ có chủ đích được
// Không thay việc xem bằng mắt (checks/stills.jpg, checks/contact-sheet.jpg): chỉ bắt trước những lỗi đo được.
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {docMocTu, ganMoc} from './timestamps-from-speech.mjs';

const P = path.resolve((process.argv[2] || '').replace(/^~/, process.env.HOME));
const SRC = path.join(P, 'motion/src');
if (!process.argv[2] || !fs.existsSync(SRC)) { console.error('cách dùng: review-scenes.mjs <dự án>'); process.exit(2); }
const imp = (f) => import(pathToFileURL(path.join(SRC, f)).href);
const read = (f) => { try { return fs.readFileSync(path.join(SRC, f), 'utf8'); } catch { return ''; } };

let list = [], duration = 0, NGANG = false, CO_NGUOI = false, GIU_HINH_GOC = false, MAT = {}, fps = 0;
if (fs.existsSync(path.join(SRC, 'scenes.js'))) {
  list = (await imp('scenes.js')).SCENES || [];
  const pj = (await imp('projects.js')).default; duration = pj.duration || 0; NGANG = pj.width > pj.height && !pj.podcast;
  fps = pj.fpsNum / (pj.fpsDen || 1);
  CO_NGUOI = !pj.podcast;   // khuôn 1 video: người nói trên hình (podcast chỉ tiếng thì không)
  GIU_HINH_GOC = CO_NGUOI && pj.giuHinhGoc === true;
  try { MAT = (await imp('faces.js')).default || {}; } catch {}
} else if (fs.existsSync(path.join(SRC, 'cut-list.js'))) {   // ghép vlog, highlight người nói: lớp phủ phẳng, không có props
  const e = await imp('cut-list.js');
  list = (e.OVERLAYS || []).map((o, i) => ({id: o.id || `${o.type}-${i + 1}`, ...o}));
  fps = e.FPS;
  duration = e.TOTAL || 0;   // TOTAL của khuôn ghép đã là giây (19/11/2026: chia FPS lần nữa → độ dài sai, giữ cảnh tính sai)
}
let HS = {};
try { HS = JSON.parse(read('profile.json')); } catch {}
const {holdEnds} = await imp('library/hold-scene.js');
const K = HS.canh_minh_hoa || {}, MO_RA = K.mo_ra_s ?? 0.3, NHAN = K.nhan_max_chu ?? Infinity;   // không trần cứng (2026-11-07)

const icons = new Set([...read('library/icons.jsx').matchAll(/^\s*'?([a-zA-Z-]+)'?:\s*[\[(<'`]/gm)].map((m) => m[1]));
const modes = (f) => new Set([...read(f).matchAll(/mode === '([a-z-]+)'/g)].map((m) => m[1]));
const MODES = {illus: new Set(['single', 'flow', 'vs', 'count', 'list']), diagram: modes('library/diagram.jsx')};
const FULL = new Set(['illus', 'diagram', 'action', 'cta', 'card', 'montage', 'recap', 'converge', 'master', 'gens', 'build']);

const DO_HOA_TOAN_KHUNG = new Set(['illus', 'diagram', 'card', 'converge', 'master', 'gens', 'build']);

const words = (t) => String(t ?? '').replace(/\*/g, '').trim().split(/\s+/).filter(Boolean).length;
const need = (t) => 0.5 + 0.3 * words(t);          // đủ đọc: 0,5 s + 0,3 s mỗi từ
const fmt = (t) => (Math.round(t * 10) / 10).toFixed(1).replace('.', ',');
const lines = {P0: [], P1: [], P2: []};
// --official (lệnh xuất chính thức, phiếu việc quy trình phiếu việc (mã A10)): thiếu lập luận bắt buộc của kế hoạch cảnh (chẩn đoán, Thẩm mỹ, Loại,
// Cần · Vì · Làm, Nguồn kho, Yêu cầu) là lỗi chặn P0, không còn là nhắc P1. Xem thử sớm (không cờ) vẫn chỉ nhắc.
const CHINH_THUC = process.argv.includes('--official');
const KE_HOACH_BAT_BUOC = /chưa chẩn đoán|Thẩm mỹ:|"Loại:"|principles\.json|"Cần:|Cần: · Vì: · Làm:|không phải tên nguyên lý|chưa chỉ rõ mẫu|"Yêu cầu:"/;
const bao = (m, t, id, msg, fix) => {
  if (CHINH_THUC && m === 'P1' && KE_HOACH_BAT_BUOC.test(msg)) m = 'P0';
  lines[m].push(`t=${fmt(t)} · ${id} · ${msg} → ${fix}`);
};

const flat = (o) => ({...o, ...(o.props || {})});
const held = Object.fromEntries(holdEnds(list, duration || Infinity, HS).map((s) => [s.id, s]));

let tuTheoLoi;
for (const raw of list) {
  for (const moc of raw.mocLoi || []) {
    try {
      if (typeof moc.truong !== 'string' || !moc.truong) throw new Error('Thiếu trường mốc trong mã cảnh');
      const srt = path.join(P, 'checks/cleanup/word-timestamps.srt');
      tuTheoLoi ??= docMocTu(fs.readFileSync(srt, 'utf8'));
      const {khung, at} = ganMoc(tuTheoLoi, moc, fps);
      const thuc = moc.truong.split('.').reduce((o, k) => o?.[k], raw);
      if (!Number.isFinite(thuc) || Math.round(thuc * fps) !== khung)
        throw new Error(`${moc.truong} phải ở khung ${khung} (${at.toFixed(4)} s) theo “${moc.cum}”`);
      if (at < raw.start || at >= raw.end) throw new Error('Mốc lời nằm ngoài cảnh');
    } catch (error) {
      bao('P0', raw.start, raw.id, error.message, 'đối chiếu tiếng của video đã làm sạch và chạy timestamps-from-speech.mjs');
    }
  }
  const s = flat(raw), end = held[s.id]?.end ?? s.end, last = end - MO_RA;
  if (!(s.end > s.start)) { bao('P0', s.start, s.id, `hết (${s.end}) không sau đầu (${s.start})`, 'sửa mốc cảnh'); continue; }
  if (s.type in MODES && MODES[s.type].size && !MODES[s.type].has(s.mode || (s.type === 'illus' ? 'single' : 'tang')))
    bao('P0', s.start, s.id, `không có kiểu "${s.mode}"`, 'dùng kiểu trong khối 07');
  const items = Array.isArray(s.items) ? s.items.filter((x) => x && typeof x === 'object' && !Array.isArray(x)) : [];
  for (const it of items) {
    if (it.icon && icons.size && !icons.has(it.icon)) bao('P0', it.at ?? s.start, s.id, `không có biểu tượng "${it.icon}"`, 'đổi tên hoặc vẽ thêm ở icons.jsx');
    if (it.at != null && (it.at < s.start - 0.01 || it.at >= last)) bao('P0', it.at, s.id, `"${it.label || it.icon || 'phần tử'}" hiện ngoài cảnh (${fmt(s.start)}–${fmt(last)})`, 'dời mốc at hoặc kéo dài cảnh');
  }
  // màn trống đầu cảnh (11/11/2026: illus flow 63,4 s mà phần tử đầu 67,6 s → 4 s nền tối che người, không chữ)
  const dau = Math.min(...items.map((x) => x.at ?? s.start), s.num ? s.num.at ?? s.start : Infinity);
  if ((s.type === 'illus' || s.type === 'diagram') && items.length && dau - s.start > 1.2)
    bao('P0', s.start, s.id, `màn trống ${fmt(dau - s.start)} s đầu cảnh (phần tử đầu hiện lúc ${fmt(dau)})`, `dời start về ~${fmt(dau - 0.5)}`);
  // kiểu chưa chạy đúng ở khung ngang (11/11/2026, video cuộc gọi): kinetic không hiện, action đẩy câu trích xuống đáy
  // lower (22/11/2026, episode-dji0022-2111): ở khung ngang không hiện gì mà phụ đề vẫn nhường → trống chữ
  if (NGANG && (s.type === 'kinetic' || s.type === 'action' || s.type === 'lower'))
    bao('P0', s.start, s.id, `kiểu "${s.type}" lỗi ở khung ngang`, 'dùng cảnh tự vẽ ở chỗ trống (ve) hoặc bocuc side-card');
  const doHoaToanKhung = DO_HOA_TOAN_KHUNG.has(s.type)
      || (s.type === 'bocuc' && ['chuong', 'progress'].includes(s.kieu))
      || (s.type === 've' && s.hinhGoc === false);
  if (GIU_HINH_GOC && doHoaToanKhung && !String(s.soLieuToanKhung || '').trim())
    bao('P0', s.start, s.id, 'đồ họa che hết hình gốc', 'dùng bocuc beside-person hoặc person-box; nếu phải trình bày số liệu khó, ghi số liệu và lý do ở props.soLieuToanKhung');
  // Các kiểu có thể thay đổi hình gốc cần xem thử, vì tên kiểu không chứng minh mặt bị che.
  if (CO_NGUOI && !s.khong_nguoi && (FULL.has(s.type) || s.phong === 'nguoi-mo' ||
      (s.type === 'bocuc' && ['person-box', 'chuong', 'contents', 'top-bottom', 'circle-box'].includes(s.kieu))))
    bao('P1', s.start, s.id, 'bố cục tác động đến hình gốc', 'xem đầu, giữa, cuối và điểm chuyển cảnh; giữ rõ mặt người đang nói');
  if (NGANG && s.type === 'card' && (s.steps || s.items || []).length > 4)
    bao('P1', s.start, s.id, `thẻ ${(s.steps || s.items).length} dòng tràn ở khung ngang`, 'dùng bocuc side-card / contents');
  if (s.num && typeof s.num.to !== 'number') bao('P0', s.start, s.id, 'con số không phải dạng số', 'ghi num.to là số');

  // đủ thời gian đọc: mỗi chữ tính từ lúc hiện tới lúc bị thay / cảnh mờ
  const mid = s.mode === 'handoff' ? items.slice(1, -1) : s.mode === 'state-change' ? items : [];
  const doc = (txt, a, z) => { if (words(txt) && a < z && z - a + 0.01 < need(txt)) bao('P1', a, s.id, `"${txt}" chỉ hiện ${fmt(z - a)} s, cần ${fmt(need(txt))} s`, 'dời lúc hiện sớm hơn, kéo dài cảnh hoặc rút chữ'); };
  if (mid.length) {
    const sorted = [...mid].sort((a, b) => (a.at ?? s.start) - (b.at ?? s.start));
    sorted.forEach((it, i) => doc(it.label, it.at ?? s.start, i < sorted.length - 1 ? sorted[i + 1].at : last));
  } else for (const it of items) doc(it.label, it.at ?? s.start, last);
  // nhãn tóm tắt: phải kịp đọc (P1). Câu trích chạy theo lời (quote) không tính: người xem đang nghe đúng câu đó.
  // Thẻ tít / màn chốt có độ dài theo hồ sơ riêng (khối 06, 08) → chỉ nhắc P2 khi thiếu hẳn hơn 1 s.
  if (s.label) doc(s.label, s.start, last);
  const big = s.text || (Array.isArray(s.lines) ? s.lines.join(' ') : '');
  if (big && last - s.start + 1 < need(big)) bao('P2', s.start, s.id, `"${big}" chỉ hiện ${fmt(last - s.start)} s, cần ${fmt(need(big))} s`, 'cân nhắc rút chữ');

  if (s.type === 've' && !s.ve) bao('P0', s.start, s.id, 'cảnh tự vẽ thiếu props.ve (tên component trong custom/entry.js)', 'đặt ve: \'TenComponent\'');
  if (s.type === 'nhan' && !(s.text || s.icon || s.zoom > 1 || s.toi)) bao('P0', s.start, s.id, 'điểm nhấn trống (không chữ, biểu tượng, zoom hay làm tối)', 'thêm ít nhất một kiểu');
  // bố cục (layout.jsx): chữ trong thẻ phải hiện trong cảnh; không giới hạn số dòng — tự cân theo khung (dọc: ít thứ cùng lúc)
  if (s.type === 'bocuc') for (const d of [...(s.dong || []), ...((s.noi_dung && s.noi_dung.props && s.noi_dung.props.dong) || [])])
    if (d.at != null && (d.at < s.start - 0.01 || d.at >= s.end)) bao('P0', d.at, s.id, `dòng "${d.text}" hiện ngoài cảnh`, 'dời mốc at hoặc kéo dài cảnh');
  // ít chữ (selection-guide.md bước 4a, 20/11/2026): nhãn mỗi nút sơ đồ / minh hoạ 1–3 chữ nguyên văn
  if (s.type === 'illus' || s.type === 'diagram') for (const it of items)
    if (it.label && words(it.label) > 4) bao('P1', it.at ?? s.start, s.id, `nhãn "${it.label}" ${words(it.label)} chữ — hình nói thay lời thì ít chữ`, 'rút còn 1–3 chữ đắt nhất (nguyên văn)');
  // một chỗ sáng: tầng / cột ≥ 3 mục mà không bật mot_diem → mục sáng cố định, không theo lời
  if (s.type === 'diagram' && (s.mode === 'tang' || s.mode === 'cot') && items.length >= 3 && !s.mot_diem)
    bao('P2', s.start, s.id, `"${s.mode}" ${items.length} mục, chỗ sáng không theo lời`, 'thêm mot_diem: true nếu các mục được nói lần lượt');
  if (s.type === 'illus' && s.label && words(s.label) > NHAN) bao('P1', s.start, s.id, `nhãn "${s.label}" ${words(s.label)} chữ (tối đa ${NHAN})`, 'rút còn cụm đắt nhất');

  // đứng yên quá lâu: phần tử cuối đã hiện + đã đủ đọc mà cảnh còn hơn 3 s
  if ((s.type === 'illus' || s.type === 'diagram') && !s.compact) {   // compact: khuôn dọc có chữ chính chạy theo lời, không đứng yên
    const lastAt = Math.max(s.start, ...items.map((x) => x.at ?? s.start), s.num ? s.num.at + (s.num.dur || 1.2) : 0);
    const texts = [s.label, ...items.map((x) => x.label)].filter(Boolean);
    const rest = last - lastAt - Math.max(0, ...texts.map(need));
    if (rest > 3) bao('P2', lastAt, s.id, `hình đứng yên ${fmt(rest)} s sau khi đọc xong`, 'rút cảnh hoặc thêm phần tử theo lời');
  }
}

// chồng cảnh toàn màn hình
const fulls = list.map(flat).filter((s) => FULL.has(s.type)).sort((a, b) => a.start - b.start);
for (let i = 1; i < fulls.length; i++) if (fulls[i].start < fulls[i - 1].end - 0.01)
  bao('P1', fulls[i].start, fulls[i].id, `chồng lên "${fulls[i - 1].id}" (hết ${fmt(fulls[i - 1].end)})`, 'dời mốc, mỗi lúc một điểm nhìn');
// không hai cảnh cùng kiểu liền nhau (khối 07, 2026-11-10); cảnh vẽ tiếp cùng mạch (tu_buoc) được nối
const kieu = (s) => s.type === 'nhan' ? `nhan:${s.icon ? 'icon' : s.text ? 'text' : s.zoom > 1 ? 'zoom' : 'toi'}`
  : [s.type, s.type === 've' ? s.ve : null, s.mode || s.kieu].filter(Boolean).join(':');   // cảnh tự vẽ: tên component + props.kieu (dạng hình)
// Nhóm theo hình người xem thấy. Đổi nội dung trong cùng ô nhãn không tạo ra cách kể khác.
const nhomThiGiac = (s) => {
  if (s.type === 'nhan' || s.type === 'pow' || (s.type === 've' && s.ve === 'NhanTram')) return 'nhan-canh-nguoi';
  if (s.type === 'bocuc' && s.kieu === 'side-card' && (s.dong || []).length <= 1) return 'nhan-canh-nguoi';
  if (s.type === 've' && s.ve === 'DuongMay') {
    const dang = ['the', 'thay', 'buoc', 'ghep', 'khuon', 'nhac', 'cau', 'ten_the'].find((key) => s[key]);
    return `DuongMay:${dang || (s.nut?.length ? 'nut' : 'chuong')}`;
  }
  return kieu(s);
};
const cachDung = (s) => s.type === 've' && s.ve === 'DuongMay' ? nhomThiGiac(s) : kieu(s);
const CO_DINH = new Set(['hud', 'title', 'pinTitle', 'teaserTag', 'cta', 'hook', 'round', 'outro', 'location', 'action']);
const noiDungThiGiac = list.map(flat).filter((s) => !CO_DINH.has(s.type));
const BO_QUA = new Set(['hook', 'cta', 'action']);   // mở đầu, màn hành động, màn chốt có chỗ cố định
const chuoi = list.map(flat).filter((s) => !BO_QUA.has(s.type)).sort((a, b) => a.start - b.start);
for (let i = 1; i < chuoi.length; i++) {
  const a = chuoi[i - 1], b = chuoi[i];
  if (kieu(a) === kieu(b) && b.tu_buoc == null)
    bao('P2', b.start, b.id, `cùng kiểu "${kieu(b)}" với cảnh liền trước "${a.id}"`, 'đổi kiểu một cảnh, hoặc vẽ tiếp mạch (tu_buoc)');
}
// So kế hoạch và mã cảnh. Thẩm mỹ được quyết định khi xem thử.
{
  let kh = ''; try { kh = fs.readFileSync(path.join(P, 'scene-plan.md'), 'utf8'); } catch {}
  const cd = (kh.split(/^##[ \t]+Chẩn đoán[^\n]*\n/m)[1] || '').split(/^##[ \t]+/m)[0];
  if (!/^##\s*Chẩn đoán/m.test(kh))
    bao('P1', 0, 'scene-plan.md', 'chưa chẩn đoán, chưa tự chọn theo nội dung', 'chạy diagnosis.py rồi ghi mục "## Chẩn đoán" theo layout-design/selection-guide.md');
  else if (!/Thẩm mỹ:/.test(kh))
    bao('P1', 0, 'scene-plan.md', 'chẩn đoán chưa có dòng "Thẩm mỹ:" (nền, kiểu hình, chuyển cảnh, nhạc)', 'selection-guide.md bước 2b');
  // Mục nguồn phải chỉ đúng cảnh, kể cả cảnh chỉ dùng chữ hoặc biểu tượng.
  if (/^##\s*Chẩn đoán/m.test(kh)) {
    const dong = (kh.match(/^\s*Nguồn kho:[ \t]*([^\n]*)/m) || [])[1] || '';
    const nguon = new Map(dong.split(';').flatMap((muc) => {
      const [id, mau] = muc.split('←').map((text) => text.trim());
      return id && mau ? [[id, mau]] : [];
    }));
    for (const s of noiDungThiGiac)
      if (!nguon.has(s.id))
        bao('P1', s.start, s.id, 'chưa chỉ rõ mẫu áp dụng cho cảnh', 'ghi <id> ← <nguồn, mã ca hoặc tên cách đã học> trong dòng Nguồn kho');
  }
  // KHO DÙNG TỰ DO (David 22/11/2026: "không nhất thiết là phải có một cái luật gì đấy gọi là cố định … tận dụng tối đa các cái bộ tài
  // nguyên đã học"): không còn cổng "chỉ dùng khi có dấu hiệu". Chỉ giữ lỗi kỹ thuật của mẫu.
  {
    for (const x of list.map(flat).filter((x) => x.type === 'bocuc' && x.kieu === 'right-or-wrong'))
      if ((x.cap || []).length < 2) bao('P2', x.start, x.id, `"right-or-wrong" chỉ ${(x.cap || []).length} cặp — khuôn lặp đẹp nhất từ 2 cặp`, 'một cặp thì illus vs cũng được');
    let caps = []; try { caps = (await imp('captions.js')).default || []; } catch {}
    for (const c of caps) if ((c.hl || []).filter((h) => h.startsWith('^')).length > 1)
      bao('P1', c.start, 'captions', `dòng "${c.text.slice(0, 40)}…" có ${(c.hl || []).filter((h) => h.startsWith('^')).length} từ khoá to`, 'mỗi dòng tối đa một mục "^"');
  }
  // Cụm nhấn cam của quy trình dựng video tự quay (mã B6) là đầu vào thiết kế cảnh. Một cụm lặp lại cần khớp cả mốc lời.
  if (CO_NGUOI && fs.existsSync(path.join(P, 'checks/motion-plan.json'))) {
    const caps = (await imp('captions.js')).default || [];
    const normalize = (value) => value.normalize('NFC').toLocaleLowerCase('vi').trim().replace(/\s+/g, ' ');
    for (const caption of caps) {
      for (const mark of caption.hl || []) {
        if (/^[+-]/.test(mark)) continue;
        const phrase = normalize(mark.replace(/^\^/, ''));
        if (!phrase || !normalize(caption.text).includes(phrase)) continue;
        const scene = list.find(({start, end, props}) =>
          start < caption.end && end > caption.start &&
          Array.isArray(props?.captionFocus) &&
          props.captionFocus.some((focus) => normalize(focus) === phrase));
        if (!scene)
          bao(CHINH_THUC ? 'P0' : 'P1', caption.start, 'captions',
            `cụm nhấn cam “${phrase}” chưa có cảnh chuyển động cùng mốc`,
            'chọn chuyển động hợp ý và ghi cụm nguyên văn vào props.captionFocus của cảnh');
      }
    }
  }
  // LẬP LUẬN THEO NGƯỜI XEM (layout-design/viewer-needs.md): "Loại:" cho cả video + mỗi cảnh nội dung một dòng
  // "- <id> · Cần: <nguyên lý> · Vì: … · Làm: …". Tên hợp lệ đọc từ layout-design/principles.json (một nguồn cho người và máy).
  {
    let NL = {loai: {}, nguyen_ly: {}};
    try { NL = JSON.parse(fs.readFileSync(new URL('../../layout-design/principles.json', import.meta.url), 'utf8')); } catch {}
    const quyetDinh = new Map([...cd.matchAll(/^[-*]?[ \t]*([^\s·]+)[ \t]*·[ \t]*Lựa chọn:[ \t]*(.+?)[ \t]*·[ \t]*Ứng viên khác:[ \t]*(.+?)[ \t]*·[ \t]*Vì sao chọn:[ \t]*(.+)$/gm)]
      .map((m) => [m[1], m.slice(2)]));
    for (const s of noiDungThiGiac) {
      const thucTe = cachDung(s);
      const d = quyetDinh.get(s.id);
      if (d && d[0].trim() !== thucTe)
        bao('P0', s.start, s.id, `kế hoạch chọn "${d[0]}" nhưng mã cảnh đang dùng "${thucTe}"`, 'đồng bộ kế hoạch và mã cảnh');
    }
    const norm = (t) => t.normalize('NFC').toLowerCase().trim();
    const loaiDong = cd.match(/^\s*Loại:\s*(.+)$/m);
    if (/^##\s*Chẩn đoán/m.test(kh)) {
      if (!loaiDong) bao('P1', 0, 'scene-plan.md', `chẩn đoán chưa có dòng "Loại:" (loại nội dung cả video)`, 'layout-design/viewer-needs.md mục 1');
      else if (!Object.keys(NL.loai).some((k) => loaiDong[1].includes(k))) bao('P1', 0, 'scene-plan.md', `"Loại: ${loaiDong[1].slice(0, 40)}" không có trong principles.json`, `dùng một trong: ${Object.keys(NL.loai).join(', ')}`);
    }
    const BO = new Set(['hud', 'title', 'pinTitle', 'teaserTag', 'cta', 'hook', 'round', 'outro', 'location', 'lower', 'endcard', 'cover', 'captions', 'sides', 'stage']);
    const noiDung = list.map(flat).filter((x) => !BO.has(x.type));
    const dongCan = [...cd.matchAll(/^\s*[-*]?\s*([^\s·]+)\s*·\s*Cần:\s*([^·\n]+)/gm)].map((m) => ({id: m[1], can: m[2]}));
    const tenNL = Object.keys(NL.nguyen_ly).map(norm);
    if (noiDung.length && !dongCan.length) bao('P1', 0, 'scene-plan.md', `${noiDung.length} cảnh nội dung mà không dòng "Cần:" nào — chưa lập luận người xem cần gì`, 'mỗi cảnh: "- <id> · Cần: <nguyên lý> · Vì: … · Làm: …" (viewer-needs.md mục 4)');
    else for (const x of noiDung) {
      const d = dongCan.find((c) => c.id === x.id);
      if (!d) { bao('P1', x.start, x.id, 'cảnh chưa có dòng "Cần: · Vì: · Làm:"', 'ghi cái khó của người xem và nguyên lý giải nó'); continue; }
      if (!d.can.split(/[+,/]/).map(norm).some((t) => tenNL.includes(t))) bao('P1', x.start, x.id, `"Cần: ${d.can.trim()}" không phải tên nguyên lý`, 'dùng đúng tên ở viewer-needs.md mục 2–3');
    }
    // yêu cầu người dùng (selection-guide.md bước 0b)
    let yc = ''; try { yc = fs.readFileSync(path.join(P, 'request.md'), 'utf8'); } catch {}
    const ycThat = yc.replace(/<!--[\s\S]*?-->/g, '').split('\n').filter((l) => l.trim() && !/^\s*[#>]/.test(l)).length;
    if (ycThat && !/^\s*Yêu cầu:/m.test(cd)) bao('P1', 0, 'scene-plan.md', 'request.md có yêu cầu mà Chẩn đoán chưa có dòng "Yêu cầu:"', 'selection-guide.md bước 0b');
    // ảnh được gọi phải có trong public/images (thiếu là hỏng hình)
    const anh = new Set(); const tim = (o) => { if (o && typeof o === 'object') for (const [k, v] of Object.entries(o)) { if (k === 'photo' && typeof v === 'string') anh.add(v); else tim(v); } };
    tim(list);
    for (const a of anh) if (!fs.existsSync(path.join(P, 'motion/public/images', a))) bao('P0', 0, 'ảnh', `"${a}" không có trong motion/public/images`, 'chép ảnh (added-images/) vào public/images hoặc sửa tên');
  }
  // Đối chiếu lịch sử khi phiên dựng có yêu cầu. Không lấy độ mới làm tiêu chí chọn cảnh.
  // TẬN DỤNG KHO, ĐỔI HIỆU ỨNG (David 22/11/2026: "học nhiều mà không thấy ứng dụng được thì phí quá" — rồi: không cần luật cố định,
  // dùng tự do, đa dạng mà gọn): nhắc (P1, không chặn) khi video gần như lặp lại các kiểu của 3 tập gần nhất trong ~/Movies.
  if (process.env.THU_MUC_DOI_CHIEU_CANH) {
    const kieuVe = nhomThiGiac;
    const cur = new Set(list.map(flat).filter((x) => !CO_DINH.has(x.type)).map(kieuVe));
    const goc = process.env.THU_MUC_DOI_CHIEU_CANH, cu = [];
    const quet = (d, sau) => { try { for (const n of fs.readdirSync(d)) {
      const f = path.join(d, n, ...sau, 'motion/src/scenes.js');
      if (fs.existsSync(f) && path.resolve(path.join(d, n, ...sau)) !== P && !/^episode-thu-/.test(n)) cu.push([fs.statSync(f).mtimeMs, f]); } } catch {} };
    quet(goc, ['2-full-version']); quet(path.join(goc, 'vlog'), []);
    const ba = cu.sort((a, b) => b[0] - a[0]).slice(0, 3), daDung = new Set();
    for (const [, f] of ba) try { for (const s of ((await import(pathToFileURL(f).href)).SCENES || []).map(flat)) if (!CO_DINH.has(s.type)) daDung.add(kieuVe(s)); } catch {}
    const moi = [...cur].filter((k) => !daDung.has(k));
    if (ba.length && cur.size && !moi.length)
      bao('P2', 0, 'cả video', `chỉ ${moi.length} kiểu khác ${ba.length} tập gần nhất (${moi.join(', ') || 'không có'}) — video sẽ trông giống các tập trước`,
        'đổi hiệu ứng / chuyển cảnh bằng kiểu khác trong kho (layout-design/layout.md, custom/ của khuôn) hoặc tự viết, giữ gọn');
  }
}
// mở đầu 3 giây
if (false && list.length && !list.map(flat).some((s) => s.start <= 0.5 && ['hook', 'chips', 'pow', 'kinetic'].includes(s.type)))
  bao('P2', 0, 'mở đầu', 'không có thẻ tít trong 0,5 s đầu', 'kiểm tra khối 06 (đoạn ghép mở vlog / teaser podcast thì bỏ qua)');

const tong = lines.P0.length + lines.P1.length + lines.P2.length;
const out = [`# Soát cảnh — ${list.length} cảnh · P0 ${lines.P0.length} · P1 ${lines.P1.length} · P2 ${lines.P2.length}`];
for (const m of ['P0', 'P1', 'P2']) if (lines[m].length) out.push(`\n## ${m}`, ...lines[m].map((x) => `- ${x}`));
if (noiDungThiGiac.length) out.push('\n## Cách thể hiện trong mã', ...noiDungThiGiac.map((s) =>
  `- ${s.id} · ${cachDung(s)} · nhóm hình: ${nhomThiGiac(s)}`));
if (!tong) out.push('Không thấy lỗi đo được. Vẫn cần xem checks/stills.jpg bằng mắt.');
fs.mkdirSync(path.join(P, 'checks'), {recursive: true});
fs.writeFileSync(path.join(P, 'checks/scene-review.md'), out.join('\n') + '\n');
console.log(out.join('\n'));
process.exitCode = lines.P0.length ? 1 : 0;
