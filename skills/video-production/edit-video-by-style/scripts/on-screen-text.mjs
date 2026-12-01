#!/usr/bin/env node
// BẢNG TỰ SỬA CHỮ (khối 03 + 07, 2026-11-06): David sửa chữ / số trên màn hình và phụ đề trong một file chữ, không cần Claude.
//   node on-screen-text.mjs export <dự án>            → <dự án>/on-screen-text.txt (kèm bản gốc .on-screen-text.json để nhận biết thay đổi)
//   node on-screen-text.mjs apply <dự án> [--render]   → ghi phần đã sửa vào scenes.js / captions.js, báo cảnh cần render lại
//                                                   --render: render lại đúng các cảnh đó + xuất lại final-video.mp4
// An toàn: sao lưu vào checks/before-text-fix/ trước khi ghi · chữ vừa bị sửa ở cả bảng lẫn kịch bản → KHÔNG ghi, liệt kê để hỏi ·
// ghi xong đọc thử lại kịch bản, lỗi thì trả bản cũ · không đoán khi không xác định được chỗ cần sửa.
// Chưa làm: dự án ghép (cut-list.js / plan.json) — sửa qua Claude.
import fs from 'node:fs';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath, pathToFileURL} from 'node:url';

const [command, projectArgument] = process.argv.slice(2);
const projectDirectory = path.resolve((projectArgument || '').replace(/^~/, process.env.HOME));
const sourceDirectory = path.join(projectDirectory, 'motion/src');
const FILES = {scenes: path.join(sourceDirectory, 'scenes.js'), captions: path.join(sourceDirectory, 'captions.js'), sheet: path.join(projectDirectory, 'on-screen-text.txt'), base: path.join(projectDirectory, '.on-screen-text.json'), pending: path.join(projectDirectory, '.on-screen-text.pending.json')};
if (!['export', 'apply'].includes(command) || !projectArgument || !fs.existsSync(FILES.scenes)) {
  console.error('cách dùng: on-screen-text.mjs export|apply <dự án> [--render] (dự án có motion/src/scenes.js)');
  process.exit(2);
}
const freshImport = async (file) => import(pathToFileURL(file).href + '?t=' + Date.now());

const SKIPPED_KEYS = new Set(['id', 'type', 'icon', 'photo', 'mode', 'position', 'kind', 'credit', 'src', 'place', 'clip']);
const NUMBER_KEYS = new Set(['to', 'value', 'fillTo', 'total']);
const hasLetter = (text) => /[\p{L}\p{N}]/u.test(text);
// Mọi giá trị trong một cảnh theo đúng thứ tự viết: strings = mọi chuỗi (để đếm vị trí), edit = phần được sửa
const walk = (object, prefix, output) => {
  for (const [key, value] of Object.entries(object)) {
    const keyPath = prefix ? `${prefix}.${key}` : key;
    if (typeof value === 'string') { output.strings.push(value); if (!SKIPPED_KEYS.has(key) && hasLetter(value)) output.edit.push({path: keyPath, value}); }
    else if (typeof value === 'number') { if (NUMBER_KEYS.has(key)) output.edit.push({path: keyPath, value, isNumber: true, key}); }
    else if (value && typeof value === 'object') walk(value, keyPath, output);
  }
  return output;
};
const show = (value) => String(value).replace(/\\/g, '\\\\').replace(/\n/g, '\\n');
const unescapeText = (text) => text.replace(/\\(n|\\)/g, (_, character) => (character === 'n' ? '\n' : '\\'));
const minutesSeconds = (seconds) => `${Math.floor(seconds / 60)}:${String(Math.floor(seconds % 60)).padStart(2, '0')}`;

async function collect() {
  const scenesFile = await freshImport(FILES.scenes);
  const rows = [];
  (scenesFile.SCENES || []).forEach((scene) => {
    walk({...(scene.props || {})}, '', {strings: [], edit: []}).edit.forEach((entry) =>
      rows.push({region: 'scene', owner: scene.id, start: scene.start, type: scene.type, ...entry}));
  });
  (scenesFile.TOPICS || []).forEach((topic, index) => { if (topic.text) rows.push({region: 'topics', owner: `TOPICS`, index, start: topic.at, path: 'text', value: topic.text}); });
  const captions = fs.existsSync(FILES.captions) ? (await freshImport(FILES.captions)).default || [] : [];
  captions.forEach((caption, index) => rows.push({region: 'captions', owner: 'captions', index, start: caption.start, path: 'text', value: caption.text}));
  return rows;
}

const keyOf = (row) => `${row.region}|${row.owner}|${row.index ?? ''}|${row.path}`;

if (command === 'export') {
  const rows = await collect();
  const output = ['# CHỮ TRÊN MÀN HÌNH — chỉ sửa phần sau dấu | rồi lưu file. Không đổi số ở đầu dòng. \\n = xuống dòng.',
    '# Xong chạy lệnh "apply" (khối 03). Chữ phụ đề giữ đúng lời đã nói; số thì chỉ ghi số.', ''];
  const base = {};
  let group = null, count = 0;
  for (const row of rows) {
    const heading = row.region === 'scene' ? `## ${row.owner} · ${minutesSeconds(row.start)} · ${row.type}` : row.region === 'topics' ? '## Ý đang bàn (podcast)' : '## Phụ đề';
    if (heading !== group) { if (group) output.push(''); output.push(heading); group = heading; }
    count += 1;
    const id = String(count).padStart(3, '0');
    output.push(`${id}${row.region === 'scene' ? '' : ` (${minutesSeconds(row.start)})`} | ${show(row.value)}`);
    base[id] = {key: keyOf(row), region: row.region, owner: row.owner, index: row.index, path: row.path, value: row.value, isNumber: !!row.isNumber, numberKey: row.key};
  }
  fs.writeFileSync(FILES.sheet, output.join('\n') + '\n');
  fs.writeFileSync(FILES.base, JSON.stringify(base, null, 1));
  console.log(`${FILES.sheet} (${count} dòng)`);
  process.exit(0);
}

// ---------- apply ----------
if (!fs.existsSync(FILES.sheet) || !fs.existsSync(FILES.base)) { console.error('Chưa có bảng: chạy "export" trước.'); process.exit(2); }
const base = JSON.parse(fs.readFileSync(FILES.base, 'utf8'));
const edits = [], lost = [];
const seen = new Set();
for (const line of fs.readFileSync(FILES.sheet, 'utf8').split('\n')) {
  const match = /^(\d{3})(?: \([^)]*\))? \| ?(.*)$/.exec(line);
  if (!match) continue;
  seen.add(match[1]);
  const baseEntry = base[match[1]];
  if (!baseEntry) { lost.push(`dòng ${match[1]} không có trong bản gốc`); continue; }
  const value = unescapeText(match[2].trimEnd());
  if (baseEntry.isNumber) {
    const number = Number(value.replace(',', '.'));
    if (!Number.isFinite(number)) { lost.push(`dòng ${match[1]}: "${value}" không phải số`); continue; }
    if (number !== baseEntry.value) edits.push({...baseEntry, id: match[1], next: number});
  } else if (value !== baseEntry.value) {
    if (!value.trim()) { lost.push(`dòng ${match[1]}: đang để trống (muốn bỏ chữ này thì nhờ Claude)`); continue; }
    edits.push({...baseEntry, id: match[1], next: value});
  }
}
for (const id of Object.keys(base)) if (!seen.has(id)) lost.push(`dòng ${id} đã bị xoá khỏi bảng`);
if (lost.length) { console.log('Chưa ghi gì vì bảng có chỗ chưa ổn:'); lost.forEach((problem) => console.log(`- ${problem}`)); process.exit(1); }
const WANTS_RENDER = process.argv.includes('--render');
const SCRIPT_DIRECTORY = path.dirname(fileURLToPath(import.meta.url));
const pending = () => { try { return JSON.parse(fs.readFileSync(FILES.pending, 'utf8')); } catch { return []; } };
// Render các cảnh đang chờ (kể cả từ lần "apply" trước chưa render) rồi xuất lại bản cuối
const renderNow = (sceneIds) => {
  const environment = {...process.env, PATH: `/opt/homebrew/bin:${path.dirname(process.execPath)}:${process.env.PATH}`};
  const renderResult = spawnSync(process.execPath, ['render-layers.mjs', ...sceneIds], {cwd: path.join(projectDirectory, 'motion'), stdio: 'inherit', env: environment});
  if (renderResult.status) process.exit(renderResult.status);
  const exportResult = spawnSync('python3', ['-I', path.join(SCRIPT_DIRECTORY, 'export-final.py'), projectDirectory], {stdio: 'inherit', env: environment});
  if (exportResult.status) process.exit(exportResult.status);
  fs.rmSync(FILES.pending, {force: true});
  console.log(`Xong: ${path.join(projectDirectory, 'final-video.mp4')}`);
};
if (!edits.length) {
  const pendingIds = pending();
  if (WANTS_RENDER && pendingIds.length) { console.log(`Bảng không đổi thêm. Render các cảnh đang chờ: ${pendingIds.join(' ')}`); renderNow(pendingIds); }
  else console.log(pendingIds.length ? `Bảng không đổi thêm. Còn chờ render: ${pendingIds.join(' ')}` : 'Bảng không có thay đổi.');
  process.exit(0);
}

// Kịch bản có bị sửa từ lúc xuất bảng không?
const now = Object.fromEntries((await collect()).map((row) => [keyOf(row), row.value]));
const conflicts = edits.filter((edit) => now[edit.key] !== edit.value);
if (conflicts.length) {
  console.log('Chưa ghi gì: những chữ này đã đổi trong kịch bản sau khi xuất bảng. Hỏi David giữ bản nào, hoặc xuất lại bảng:');
  conflicts.forEach((conflict) => console.log(`- dòng ${conflict.id}: bảng "${conflict.next}" · kịch bản "${now[conflict.key] ?? '(không còn)'}"`));
  process.exit(1);
}

// Tìm và thay đúng literal trong mã nguồn
const LITERAL_PATTERN = /'(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*"|`(?:[^`\\]|\\.)*`/g;
const decodeLiteral = (literal) => literal.slice(1, -1).replace(/\\(.)/g, (_, character) => ({n: '\n', t: '\t'}[character] ?? character));
const encodeLiteral = (value, quote) => quote + value.replace(/\\/g, '\\\\').replace(new RegExp(quote, 'g'), `\\${quote}`).replace(/\n/g, '\\n') + quote;
const literals = (source, from, to) => [...source.slice(from, to).matchAll(LITERAL_PATTERN)].map((match) => ({i: from + match.index, raw: match[0], val: decodeLiteral(match[0])}));

let scenesSource = fs.readFileSync(FILES.scenes, 'utf8');
let captionsSource = fs.existsSync(FILES.captions) ? fs.readFileSync(FILES.captions, 'utf8') : '';
const failed = [];
const scenesModule = await freshImport(FILES.scenes);
const blockOf = (source, sceneId) => {
  const pattern = new RegExp(`\\bid:\\s*['"\`]${sceneId.replace(/[-/\\^$*+?.()|[\]{}]/g, '\\$&')}['"\`]`);
  const match = pattern.exec(source);
  if (!match) return null;
  const remaining = source.slice(match.index + match[0].length);
  const nextId = /\bid:\s*['"`]/.exec(remaining), closing = /\n\];/.exec(remaining);
  const span = Math.min(nextId ? nextId.index : Infinity, closing ? closing.index : Infinity);
  return span === Infinity ? null : [match.index, match.index + match[0].length + span];
};
const getByPath = (object, keyPath) => keyPath.split('.').reduce((value, key) => (value == null ? value : value[key]), object);

// thay từ cuối file lên đầu để không lệch vị trí
const plan = {sceneEdits: [], captionEdits: []};
for (const edit of edits) {
  if (edit.region === 'captions') {
    const start = captionsSource.indexOf('export default');
    const texts = [...captionsSource.slice(start).matchAll(/\b(?:text):\s*('(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*"|\x60(?:[^\x60\\]|\\.)*\x60)/g)];
    const match = texts[edit.index];
    if (!match || decodeLiteral(match[1]) !== edit.value) { failed.push(edit); continue; }
    plan.captionEdits.push({i: start + match.index + match[0].length - match[1].length, characterCount: match[1].length, text: encodeLiteral(edit.next, match[1][0])});
  } else if (edit.region === 'topics') {
    const topicsStart = scenesSource.search(/export const TOPICS\s*=\s*\[/), topicsEnd = topicsStart < 0 ? -1 : scenesSource.indexOf('\n];', topicsStart);
    if (topicsStart < 0 || topicsEnd < 0) { failed.push(edit); continue; }
    const same = literals(scenesSource, topicsStart, topicsEnd).filter((literal) => literal.val === edit.value);
    if (same.length !== 1) { failed.push(edit); continue; }
    plan.sceneEdits.push({i: same[0].i, characterCount: same[0].raw.length, text: encodeLiteral(edit.next, same[0].raw[0])});
  } else {
    const scene = (scenesModule.SCENES || []).find((item) => item.id === edit.owner), block = blockOf(scenesSource, edit.owner);
    if (!scene || !block) { failed.push(edit); continue; }
    if (edit.isNumber) {
      const hits = [...scenesSource.slice(...block).matchAll(new RegExp(`\\b${edit.numberKey}:\\s*${String(edit.value).replace('.', '\\.')}\\b`, 'g'))];
      if (hits.length !== 1) { failed.push(edit); continue; }
      const hit = hits[0], prefixLength = hit[0].length - String(edit.value).length;
      plan.sceneEdits.push({i: block[0] + hit.index + prefixLength, characterCount: String(edit.value).length, text: String(edit.next)});
      continue;
    }
    const matchingLiterals = literals(scenesSource, ...block).slice(1).filter((literal) => literal.val === edit.value);   // bỏ literal id
    if (matchingLiterals.length === 1) { plan.sceneEdits.push({i: matchingLiterals[0].i, characterCount: matchingLiterals[0].raw.length, text: encodeLiteral(edit.next, matchingLiterals[0].raw[0])}); continue; }
    // cùng chữ nhiều chỗ: lấy theo thứ tự viết, chỉ khi số lần khớp đúng với dữ liệu
    const walked = walk({...(scene.props || {})}, '', {strings: [], edit: []});
    const samePaths = walked.edit.filter((entry) => entry.value === edit.value).map((entry) => entry.path);
    const position = samePaths.indexOf(edit.path), totalCount = walked.strings.filter((text) => text === edit.value).length;
    if (matchingLiterals.length && matchingLiterals.length === totalCount && totalCount === samePaths.length && position >= 0) plan.sceneEdits.push({i: matchingLiterals[position].i, characterCount: matchingLiterals[position].raw.length, text: encodeLiteral(edit.next, matchingLiterals[position].raw[0])});
    else failed.push(edit);
  }
}
if (failed.length) {
  console.log('Chưa ghi gì: không xác định chắc được chỗ sửa của những dòng này (nhờ Claude sửa):');
  failed.forEach((edit) => console.log(`- dòng ${edit.id} (${edit.owner}): "${edit.value}"`));
  process.exit(1);
}
const patch = (source, operations) => [...operations].sort((first, second) => second.i - first.i).reduce((text, operation) => text.slice(0, operation.i) + operation.text + text.slice(operation.i + operation.characterCount), source);

// Sao lưu → ghi → đọc thử
const backupDirectory = path.join(projectDirectory, 'checks/before-text-fix');
fs.mkdirSync(backupDirectory, {recursive: true});
fs.copyFileSync(FILES.scenes, path.join(backupDirectory, 'scenes.js'));
if (captionsSource) fs.copyFileSync(FILES.captions, path.join(backupDirectory, 'captions.js'));
const scenesBefore = scenesSource, captionsBefore = captionsSource;
if (plan.sceneEdits.length) fs.writeFileSync(FILES.scenes, patch(scenesSource, plan.sceneEdits));
if (plan.captionEdits.length) fs.writeFileSync(FILES.captions, patch(captionsSource, plan.captionEdits));

let failure = null;
const after = await collect().catch((error) => { failure = error.message; return []; });
if (!failure) {
  const valueByKey = Object.fromEntries(after.map((row) => [keyOf(row), row.value]));
  const wrong = edits.filter((edit) => valueByKey[edit.key] !== edit.next);
  if (wrong.length) failure = `dòng ${wrong.map((edit) => edit.id).join(', ')} không ra đúng chữ đã sửa`;
}
if (failure) {
  fs.writeFileSync(FILES.scenes, scenesBefore); if (captionsBefore) fs.writeFileSync(FILES.captions, captionsBefore);
  console.log(`Đã trả lại bản cũ vì đọc thử không đạt: ${failure}`);
  process.exit(1);
}
// Bản gốc mới: bảng và kịch bản khớp nhau
for (const edit of edits) base[edit.id].value = edit.next;
fs.writeFileSync(FILES.base, JSON.stringify(base, null, 1));

const ids = [...new Set([...pending(), ...edits.map((edit) => (edit.region === 'captions' ? 'captions' : edit.region === 'topics' ? 'background' : edit.owner))])];
fs.writeFileSync(FILES.pending, JSON.stringify(ids));
console.log(`Đã ghi ${edits.length} chỗ. Bản trước khi sửa: ${backupDirectory}`);
edits.forEach((edit) => console.log(`- ${edit.owner}: "${edit.value}" → "${edit.next}"`));
console.log(`Cần render lại: ${ids.join(' ')}`);

spawnSync(process.execPath, [path.join(SCRIPT_DIRECTORY, 'review-scenes.mjs'), projectDirectory], {stdio: 'inherit'});

if (WANTS_RENDER) renderNow(ids);
else console.log(`Khi sẵn sàng xuất lại: node on-screen-text.mjs apply "${projectDirectory}" --render (hoặc nhờ Claude). Nên chụp thử nếu chữ dài hơn trước.`);
