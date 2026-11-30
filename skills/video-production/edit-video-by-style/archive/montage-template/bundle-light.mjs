// Bundle KHÔNG chép video (18/11/2026 — bản dài 54 phút: bundle chép public 4,7 GB vào thư mục tạm, ổ đầy giữa chừng).
// public tạm chỉ chứa file nhỏ; file > 50 MB (video gốc) được nối cứng (hard link) thẳng vào bản bundle → không tốn thêm ổ.
// Xoá bản bundle sau render chỉ xoá liên kết, file gốc còn nguyên.
import {bundle} from '@remotion/bundler';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

export async function bundleLight(entry) {
  const publicDirectory = path.resolve('public');
  const temporaryDirectory = fs.mkdtempSync(path.join(os.tmpdir(), 'public-light-'));
  const largeFiles = [];
  const walk = (relativeDirectory = '') => {
    for (const directoryEntry of fs.readdirSync(path.join(publicDirectory, relativeDirectory), {withFileTypes: true})) {
      const relativePath = path.join(relativeDirectory, directoryEntry.name);
      if (directoryEntry.isDirectory()) { fs.mkdirSync(path.join(temporaryDirectory, relativePath), {recursive: true}); walk(relativePath); }
      else if (fs.statSync(path.join(publicDirectory, relativePath)).size > 50e6) largeFiles.push(relativePath);
      else fs.copyFileSync(path.join(publicDirectory, relativePath), path.join(temporaryDirectory, relativePath));
    }
  };
  walk();
  const serveUrl = await bundle({entryPoint: path.resolve(entry), publicDir: temporaryDirectory});
  for (const relativePath of largeFiles) {
    const destination = path.join(serveUrl, 'public', relativePath);
    fs.mkdirSync(path.dirname(destination), {recursive: true});
    fs.rmSync(destination, {force: true});
    try { fs.linkSync(path.join(publicDirectory, relativePath), destination); }
    catch { fs.copyFileSync(path.join(publicDirectory, relativePath), destination, fs.constants.COPYFILE_FICLONE); }   // khác ổ: bản sao APFS (không tốn chỗ nếu cùng ổ APFS)
  }
  fs.rmSync(temporaryDirectory, {recursive: true, force: true});
  return serveUrl;
}
