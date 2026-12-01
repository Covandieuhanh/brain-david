// Render bản cuối có tiếng rồi chuẩn hoá âm lượng mạng xã hội: node export-show.mjs → ../final-video.mp4
// Một đoạn (xem thử intro…): node export-show.mjs <từ giây> <đến giây> <tên.mp4> → ../<tên.mp4>
import {execFileSync, spawnSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {bundleLight} from './bundle-light.mjs';
import {renderMedia, selectComposition} from '@remotion/renderer';

const [fromSeconds, toSeconds, name] = process.argv.slice(2);
const rawOutput = path.resolve(name ? `../checks/raw-export-${name}` : '../checks/raw-export.mp4');
const outputPath = path.resolve(`../${name || 'final-video.mp4'}`);
fs.mkdirSync(path.dirname(rawOutput), {recursive: true});
const FULL_RENDER = fromSeconds === undefined;
// Thư mục skill edit-video-by-style: tìm ở mọi nơi cài (Claude, Codex, repo bộ não), không ghi cố định một AI
const SKILL_DIRECTORY = [process.env.VIDEO_SKILL_DIRECTORY,
  ...['.claude/skills', '.codex/skills', '.agents/skills'].map((directory) => path.join(process.env.HOME || '', directory, 'edit-video-by-style')),
  path.join(process.env.HOME || '', 'Documents/brain-david/skills/video-production/edit-video-by-style')]
  .find((directory) => directory && fs.existsSync(path.join(directory, 'scripts/review-scenes.mjs')));
if (!SKILL_DIRECTORY) { console.error('DỪNG: không tìm thấy skill edit-video-by-style (đặt VIDEO_SKILL_DIRECTORY tới thư mục skill trong repo).'); process.exit(1); }
// CỔNG TỰ CHỌN (19/11/2026, David: "mọi lựa chọn đều phải được tự động setup phù hợp với nội dung của tài nguyên nguồn"):
// Render đầy đủ chạy sau khi bộ soát không còn lỗi P0.
// SKIP_SCENE_REVIEW=1 chỉ khi David cho phép.
{
  const REVIEW_SCRIPT = process.env.SCENE_REVIEW_SCRIPT || path.join(SKILL_DIRECTORY, 'scripts/review-scenes.mjs');
  if (FULL_RENDER && !process.env.SKIP_SCENE_REVIEW) {
    if (!REVIEW_SCRIPT || !fs.existsSync(REVIEW_SCRIPT)) {
      console.error('DỪNG: thiếu review-scenes.mjs. Cài skill hoặc đặt SCENE_REVIEW_SCRIPT tới script của repo.');
      process.exit(1);
    }
    const reviewResult = spawnSync(process.execPath, [REVIEW_SCRIPT, path.resolve('..'), '--official'], {stdio: 'inherit'});
    if (reviewResult.status !== 0) { console.error('DỪNG: bước soát cảnh chưa đạt hoặc chưa chạy được. Xem ../checks/scene-review.md và thông báo ở trên.'); process.exit(1); }
  }
}
const serveUrl = await bundleLight('src/entry.jsx');   // không chép video vào thư mục tạm (bundle-light.mjs)
const composition = await selectComposition({serveUrl, id: 'show'});
const renderStart = Date.now();
let lastPercent = -1;
await renderMedia({serveUrl, composition, codec: 'h264', crf: 18, audioCodec: 'aac', audioBitrate: '256k', concurrency: 3, ...(fromSeconds !== undefined ? {frameRange: [Math.round(Number(fromSeconds) * composition.fps), Math.round(Number(toSeconds) * composition.fps) - 1]} : {}), timeoutInMilliseconds: 120000, offthreadVideoThreads: 2,
  outputLocation: rawOutput,
  onProgress: ({progress}) => { const percent = Math.floor(progress * 10) * 10; if (percent !== lastPercent) { lastPercent = percent; process.stdout.write(`${percent}% `); } }});
console.log(`\nrender ${((Date.now() - renderStart) / 1000).toFixed(0)}s`);
// Hiệu ứng + nhạc dễ làm chạm 0 dB. loudnorm MỘT lượt rồi nén AAC cho đỉnh thật −1,0 dB, vượt chuẩn −1,5 (AI bắt ở kiểm cuối vlog
// 10/11/2026) → đo độ to bản thô, tăng đúng mức còn thiếu tới −14 LUFS, chặn đỉnh ở 192 kHz (≈ đỉnh thật) tại −2 dB; lệch nhỏ còn lại
// do normalize-loudness.py chỉnh. +0,6 dB bù phần limiter ăn bớt.
const ffmpegPath = fs.existsSync('/opt/homebrew/bin/ffmpeg') ? '/opt/homebrew/bin/ffmpeg' : 'ffmpeg';
const loudnessReport = spawnSync(ffmpegPath, ['-hide_banner', '-nostats', '-i', rawOutput, '-map', '0:a', '-af', 'ebur128', '-f', 'null', '-'], {encoding: 'utf8'}).stderr;
const integratedLoudness = Number([...loudnessReport.matchAll(/I:\s+(-?[\d.]+) LUFS/g)].pop()?.[1] ?? -14);
const gain = (-14 - integratedLoudness + 0.6).toFixed(2);
execFileSync(ffmpegPath, ['-v', 'error', '-y', '-i', rawOutput, '-c:v', 'copy', '-af',
  `volume=${gain}dB,aresample=192000,alimiter=limit=0.79:level=disabled:attack=5:release=60,aresample=48000`,
  '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', outputPath]);
// Chuẩn âm lượng chung (khối 09): lệch mục tiêu thì chỉnh cả bài
execFileSync('python3', ['-I', path.join(SKILL_DIRECTORY, 'scripts/normalize-loudness.py'), outputPath], {stdio: 'inherit'});
for (const file of [outputPath + '.before-adjust.mp4', outputPath + '.loudness-adjust.mp4']) fs.rmSync(file, {force: true});
// DẤU XUẤT CHÍNH THỨC (quy trình phiếu việc, mã A10): bản cuối do lệnh xuất của repo làm ra; check-final.py và phiếu việc đối chiếu vân tay
if (FULL_RENDER) {
  const {createHash} = await import('node:crypto');
  const hash = createHash('sha256'); hash.update(fs.readFileSync(outputPath));
  fs.writeFileSync(path.resolve('../checks/export-stamp.json'), JSON.stringify({
    file: 'final-video.mp4', sha256: hash.digest('hex'), timestamp: Date.now() / 1000, command: 'export-show.mjs',
    width: composition.width, height: composition.height, fps: `${composition.fps}/1`, scenes: [], layers: [],
    skip_scene_review: !!process.env.SKIP_SCENE_REVIEW, exported_seconds: Math.round(Number(spawnSync(ffmpegPath.replace(/ffmpeg$/, 'ffprobe'), ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', outputPath], {encoding: 'utf8'}).stdout.trim()) * 100) / 100,
  }, null, 1));
}
console.log('Đã xuất xong video:', outputPath);
// Bản bundle chép CẢ thư mục clip vào thư mục tạm (vlog 48 clip ≈ 4,4 GB/lần) — không dọn thì đầy ổ sau vài chục lần chạy (2026-11-04)
fs.rmSync(serveUrl, {recursive: true, force: true});
