// node thumbnail/export-thumbnail.mjs '<props JSON>' <ảnh ra .png> — chạy trong <dự án>/motion (dùng node_modules của dự án)
// props.vertical = true thì xuất ảnh bìa dọc 1080×1920 (khung "cover-vertical"), không có thì xuất thumbnail ngang 1280×720.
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
const composition = await selectComposition({serveUrl, id: inputProps.vertical ? 'cover-vertical' : 'thumbnail', inputProps});
await renderStill({serveUrl, composition, frame: 0, output: path.resolve(outputPath), imageFormat: 'png', inputProps});
fs.rmSync(serveUrl, {recursive: true, force: true});
console.log(inputProps.vertical ? 'Đã xuất xong ảnh bìa dọc:' : 'Đã xuất xong thumbnail:', outputPath);
