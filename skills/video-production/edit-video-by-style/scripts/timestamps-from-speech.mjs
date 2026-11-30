// Mốc chuyển động trên lưới khung hình, lấy từ bản chép lời từng từ đã đối chiếu với tiếng.
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

const toMilliseconds = (text) => {
  const [hours, minutes, seconds, milliseconds] = text.split(/[:,.]/).map(Number);
  return ((hours * 60 + minutes) * 60 + seconds) * 1000 + milliseconds;
};
const tokens = (text) => text.normalize('NFC').toLocaleLowerCase('vi')
  .match(/[\p{L}\p{N}]+/gu) || [];

export function readWordTimestamps(subtitleText) {
  return subtitleText.trim().split(/\r?\n[ \t]*\r?\n/).flatMap((block) => {
    const match = block.match(/(\d\d:\d\d:\d\d[,.]\d{3})\s*-->\s*(\d\d:\d\d:\d\d[,.]\d{3})[^\r\n]*\r?\n([\s\S]*)/);
    if (!match) return [];
    const words = tokens(match[3]);
    if (words.length > 1) throw new Error('Cần SRT từng từ. Gặp một mục chứa nhiều từ: ' + match[3].trim());
    return words.map((text) => ({text, start: toMilliseconds(match[1]), end: toMilliseconds(match[2])}));
  });
}

export function alignTimestamp(words, {phrase: targetPhrase, fromSeconds, toSeconds, edge = 'start', offset = 0}, fps) {
  if (!Number.isFinite(fps) || fps <= 0 || !Number.isFinite(offset) ||
    !Number.isFinite(fromSeconds) || !Number.isFinite(toSeconds) || toSeconds <= fromSeconds ||
    !['start', 'end'].includes(edge) || typeof targetPhrase !== 'string') {
    throw new Error('Sai khai báo cụm lời, khoảng tìm hoặc FPS');
  }
  const phrase = tokens(targetPhrase);
  if (!phrase.length) throw new Error('Cụm lời trống');
  const matches = words.flatMap((word, i) => {
    const last = words[i + phrase.length - 1];
    if (!last || word.start < fromSeconds * 1000 - 0.01 || last.end > toSeconds * 1000 + 0.01 ||
      !phrase.every((text, j) => words[i + j]?.text === text)) return [];
    return [edge === 'end' ? last.end : word.start];
  });
  if (matches.length !== 1) throw new Error(`“${targetPhrase}” có ${matches.length} kết quả, cần đúng một kết quả trong đoạn đã chọn`);
  const speechSeconds = matches[0] / 1000 - offset;
  if (speechSeconds < 0) throw new Error('Cụm lời nằm trước đầu đoạn dựng');
  const frame = Math.ceil(speechSeconds * fps - 1e-8);
  return {speechSeconds, frame, at: frame / fps};
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  try {
    const [subtitlePath, requestPath] = process.argv.slice(2);
    if (!subtitlePath || !requestPath) throw new Error('Cách dùng: node timestamps-from-speech.mjs word-timestamps.srt timestamp-request.json');
    const config = JSON.parse(fs.readFileSync(requestPath, 'utf8'));
    const words = readWordTimestamps(fs.readFileSync(subtitlePath, 'utf8'));
    const results = config.timestamps.map((request) => ({...request, ...alignTimestamp(words, request, config.fps)}));
    console.log(JSON.stringify(results, null, 2));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
