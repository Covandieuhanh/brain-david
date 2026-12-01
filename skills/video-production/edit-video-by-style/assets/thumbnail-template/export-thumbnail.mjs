// node thumbnail/export-thumbnail.mjs '<props JSON>' <ảnh ra .png> — chạy trong <dự án>/motion (dùng node_modules của dự án)
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';

const templateDirectory = path.dirname(fileURLToPath(import.meta.url));
const [json, outputPath] = process.argv.slice(2);
const inputProps = JSON.parse(json);
// public riêng (chỉ ảnh nền) — không để bundler chép cả public/ của dự án (clip video nặng)
const serveUrl = await bundle({entryPoint: path.join(templateDirectory, 'entry.jsx'), publicDir: path.join(templateDirectory, 'public')});
const composition = await selectComposition({serveUrl, id: 'thumbnail', inputProps});
await renderStill({serveUrl, composition, frame: 0, output: path.resolve(outputPath), imageFormat: 'png', inputProps});
fs.rmSync(serveUrl, {recursive: true, force: true});
console.log('Đã xuất xong thumbnail:', outputPath);
