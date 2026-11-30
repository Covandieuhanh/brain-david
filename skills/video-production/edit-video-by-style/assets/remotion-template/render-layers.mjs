// Render cảnh thành ProRes 4444 có kênh alpha (export-final.py ghép lên video gốc): node render-layers.mjs [id ...]  (id 'two-sides' = hai bên khung ngang, 'captions' = phụ đề)
import fs from 'node:fs';
import {spawnSync} from 'node:child_process';
import path from 'node:path';
import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import {SCENES} from './src/scenes.js';
import output from './src/output.js';

const out = path.resolve('../media');
fs.mkdirSync(out, {recursive: true});
const only = new Set(process.argv.slice(2));
const FULL_RENDER = only.size === 0;
// CỔNG TỰ CHỌN (19/11/2026, David: "mọi lựa chọn đều phải được tự động setup phù hợp với nội dung của tài nguyên nguồn"):
// Render đầy đủ chạy sau khi bộ soát không còn lỗi P0.
// BO_QUA_SOAT=1 chỉ khi David cho phép.
{
  // tìm ở mọi nơi cài skill (Claude, Codex, repo bộ não), không ghi cố định một AI
  const SOAT = process.env.SOAT_CANH || [process.env.SKILL_DUNG_VIDEO,
    ...['.claude/skills', '.codex/skills', '.agents/skills'].map((d) => path.join(process.env.HOME || '', d, 'edit-video-by-style')),
    path.join(process.env.HOME || '', 'Documents/brain-david/skills/video-production/edit-video-by-style')]
    .filter(Boolean).map((d) => path.join(d, 'scripts/review-scenes.mjs')).find((p) => fs.existsSync(p));
  if (FULL_RENDER && !process.env.BO_QUA_SOAT) {
    if (!SOAT || !fs.existsSync(SOAT)) {
      console.error('DỪNG: thiếu review-scenes.mjs. Cài skill hoặc đặt SOAT_CANH tới script của repo.');
      process.exit(1);
    }
    const r = spawnSync(process.execPath, [SOAT, path.resolve('..')], {stdio: 'inherit'});
    if (r.status !== 0) { console.error('DỪNG: bước soát cảnh chưa đạt hoặc chưa chạy được. Xem ../checks/scene-review.md và thông báo ở trên.'); process.exit(1); }
  }
}
// KHOÁ RENDER (11/11/2026: ghép bản cuối lúc the_cuoi còn đang render → video mất màn kết 20 s): export-final.py thấy khoá thì dừng
const KHOA = path.join(out, '.dang-render'); fs.writeFileSync(KHOA, String(process.pid));
process.on('exit', () => fs.rmSync(KHOA, {force: true}));
// Video gốc cho cảnh cần chiếu lại hình (màn chốt `cta`): public/source.mp4 → media/<source>
import project from './src/projects.js';
{ const lnk = path.resolve('public/source.mp4'); fs.rmSync(lnk, {force: true});
  const src = path.resolve('../media', project.source || 'source-video.mp4');   // liên kết cứng (bundler không chép symlink)
  if (!project.podcast && fs.existsSync(src)) { try { fs.linkSync(fs.realpathSync(src), lnk); } catch { fs.copyFileSync(src, lnk); } } }
const serveUrl = await bundle({entryPoint: path.resolve('src/entry.jsx')});
for (const s of SCENES) {
  if (only.size && !only.has(s.id)) continue;
  // TIEP=1 node render-layers.mjs: bỏ qua cảnh đã có .mov (chạy tiếp sau khi một cảnh lỗi) — 2026-11-08
  if (process.env.TIEP && fs.existsSync(path.join(out, `${s.id}.mov`))) continue;
  // cảnh chiếu lại video gốc (ô người, màn chốt): đọc khung từ file gốc lớn → ít luồng hơn để không quá hạn chờ
  const vid = s.type === 'cta' || (s.type === 'bocuc' && (s.props?.kieu ?? 'person-box') === 'person-box')
    || (s.type === 've' && ['SoVang', 'SoiSang', 'GoLenh', 'NguoiTrongThe', 'HangThe', 'HaiThe', 'TheDocToi'].includes(s.props?.ve));   // cảnh mẫu Sang Huỳnh có chiếu video gốc
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: s.id});
  const t0 = Date.now();
  await renderMedia({serveUrl, composition, codec: 'prores', proResProfile: '4444', pixelFormat: 'yuva444p10le',
    imageFormat: 'png', concurrency: vid ? 2 : 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: path.join(out, `${s.id}.mov`)});
  console.log(`${s.id} ${composition.durationInFrames} khung ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
// Phụ đề chạy suốt video, nền trong suốt → captions.mov (export-final.py đè lên trên cùng)
const caps = (await import('./src/captions.js')).default;
if (caps.length && (!only.size || only.has('captions'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'captions'});
  const t0 = Date.now();
  await renderMedia({serveUrl, composition, codec: 'prores', proResProfile: '4444', pixelFormat: 'yuva444p10le',
    imageFormat: 'png', concurrency: 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: path.join(out, 'captions.mov')});
  console.log(`captions ${composition.durationInFrames} khung ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
// Màn hình bìa (COVER) 1 s, nền đặc → cover.mp4; export-final.py ghép trước video
const {COVER} = await import('./src/scenes.js');
if (COVER && (!only.size || only.has('bia'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'bia'});
  await renderMedia({serveUrl, composition, codec: 'h264', crf: 14, concurrency: 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: path.join(out, 'cover.mp4')});
  console.log(`bia ${composition.durationInFrames} khung`);
}
// Highlight podcast: thẻ cuối (highlights.js → endcard), nền đặc → end-card.mp4; export-final.py ghép SAU video
const HLD = (await import('./src/highlights.js')).default;
const {ENDCARD_ON} = await import('./src/end-screen.js');   // highlight podcast hoặc thẻ cuối nhận diện (mọi video có chủ đề)
{ const f = path.join(out, 'end-card.mp4'); if (!ENDCARD_ON) fs.rmSync(f, {force: true});
  else if (!only.size || only.has('end-card')) {
    const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'end-card'});
    await renderMedia({serveUrl, composition, codec: 'h264', crf: 14, concurrency: 4, timeoutInMilliseconds: 240000, muted: true, outputLocation: f});
    console.log(`end-card ${composition.durationInFrames} khung`);
  } }
// Podcast: sân khấu nền chạy suốt video, nền đặc → H.264 (podcast-background.py ghép tiếng → source-video.mp4)
// (project đã import ở đầu file)
if (project.podcast && (!only.size || only.has('nen'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'nen'});
  const t0 = Date.now();
  await renderMedia({serveUrl, composition, codec: 'h264', crf: 18, concurrency: 4, timeoutInMilliseconds: 240000, muted: true,
    outputLocation: path.join(out, 'background.mp4')});
  console.log(`nen ${composition.durationInFrames} khung ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
// Chế độ pillar: hai bên khung chạy suốt video, nền đặc → H.264 (nhẹ, không cần alpha); column-background.py ghép video vào giữa
if (output?.layout === 'pillar' && (!only.size || only.has('two-sides'))) {
  const composition = await selectComposition({serveUrl, timeoutInMilliseconds: 60000, id: 'two-sides'});
  const t0 = Date.now();
  await renderMedia({serveUrl, composition, codec: 'h264', crf: 16, concurrency: 4, timeoutInMilliseconds: 240000, muted: true,
    outputLocation: path.join(out, 'two-sides.mp4')});
  console.log(`two-sides ${composition.durationInFrames} khung ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}

// Dọn bản bundle tạm (chép cả public/ — không dọn thì đầy ổ, 2026-11-04)
fs.rmSync(serveUrl, {recursive: true, force: true});
