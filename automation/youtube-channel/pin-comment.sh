#!/usr/bin/env bash
# Đăng và ghim bình luận của kênh cho một video YouTube đã công khai (kênh "4 phút mỗi ngày cùng David Cường").
# Câu bình luận lấy nguyên văn mục "## Bình luận ghim" trong publishing.md của gói đăng David đã duyệt.
# Dùng hồ sơ Chrome đăng bài ~/.cache/david-mxh-chrome (David tự đăng nhập; script không chạm mật khẩu hay mã xác thực).
#
# Cách dùng:
#   bash automation/youtube-channel/pin-comment.sh <mã video> <đường dẫn publishing.md> <thư mục ảnh chụp> [--dry-run]
# --dry-run: chỉ mở trang, đọc câu bình luận, kiểm video đã công khai và có ô bình luận; không đăng.
# Mã thoát: 0 đạt · 2 video chưa công khai hoặc chưa có ô bình luận (chạy lại sau) · 3 cần David đăng nhập · 1 lỗi khác.
set -euo pipefail
video_id="${1:?thiếu mã video}"; publishing_file="${2:?thiếu publishing.md}"; screenshot_dir="${3:?thiếu thư mục ảnh chụp}"; mode="${4:-}"
command -v playwright-cli >/dev/null || { for candidate in "$HOME"/.nvm/versions/node/*/bin; do [ -x "$candidate/playwright-cli" ] && PATH="$candidate:$PATH"; done; }
command -v playwright-cli >/dev/null || { echo "Thiếu playwright-cli (npm install -g @playwright/cli)"; exit 1; }
mkdir -p "$screenshot_dir"
comment_text=$(python3 -I - "$publishing_file" <<'PY'
import sys
text = open(sys.argv[1], encoding="utf-8").read()
part = text.split("## Bình luận ghim\n", 1)
if len(part) < 2: sys.exit("publishing.md không có mục '## Bình luận ghim'")
print(part[1].split("\n## ", 1)[0].strip())
PY
)
[ -n "$comment_text" ] || { echo "Câu bình luận ghim trống"; exit 1; }
work_dir=$(mktemp -d); cd "$work_dir"
session="mxh"
open_browser() {
  playwright-cli -s="$session" goto "https://www.youtube.com/watch?v=$video_id" >/dev/null 2>&1 \
  || playwright-cli -s="$session" open "https://www.youtube.com/watch?v=$video_id" --browser=chrome --headed --persistent --profile="$HOME/.cache/david-mxh-chrome" >/dev/null 2>&1
}
open_browser
comment_json=$(python3 -I -c 'import json,sys; print(json.dumps(sys.argv[1]))' "$comment_text")
dry_flag=false; [ "$mode" = "--dry-run" ] && dry_flag=true
cat > code.js <<JS
async page => {
  const comment = $comment_json; const dryRun = $dry_flag;
  await page.waitForTimeout(4000);
  if (await page.getByRole('link', {name: /Đăng nhập|Sign in/}).first().isVisible().catch(() => false)) return 'need-login';
  const body = await page.locator('body').innerText();
  if (/Video riêng tư|Private video|công chiếu|Premieres/i.test(body) && !(await page.locator('#comments').count())) return 'not-public';
  await page.mouse.wheel(0, 700); await page.waitForTimeout(3000);
  const box = page.locator('#placeholder-area, #simplebox-placeholder').first();
  if (!(await box.isVisible().catch(() => false))) return 'not-public';
  const existing = await page.locator('ytd-comment-thread-renderer #content-text').allInnerTexts();
  if (existing.some(text => text.trim() === comment)) {
    if (dryRun) return 'already-posted';
  }
  if (dryRun) return 'ready';
  if (!existing.some(text => text.trim() === comment)) {
    await box.click(); await page.waitForTimeout(800);
    const editor = page.locator('#contenteditable-root').first();
    await editor.click(); await page.keyboard.insertText(comment); await page.waitForTimeout(500);
    await page.locator('#submit-button').first().click(); await page.waitForTimeout(4000);
  }
  const thread = page.locator('ytd-comment-thread-renderer').filter({hasText: comment.slice(0, 40)}).first();
  await thread.scrollIntoViewIfNeeded();
  if (await thread.getByText(/Đã ghim|Pinned/).count()) return 'pinned';
  await thread.locator('#action-menu button').first().click(); await page.waitForTimeout(800);
  await page.getByRole('option', {name: /Ghim|Pin/}).first().click().catch(async () => { await page.getByText(/^(Ghim|Pin)$/).first().click(); });
  await page.waitForTimeout(1000);
  const confirm = page.getByRole('button', {name: /^(Ghim|Pin)$/}).last();
  if (await confirm.isVisible().catch(() => false)) await confirm.click();
  await page.waitForTimeout(3000);
  return 'pinned';
}
JS
result=$(playwright-cli -s="$session" run-code "$(cat code.js)" 2>&1 | sed -n 's/^"\(.*\)"$/\1/p' | head -1)
stamp=$(date +%Y%m%d-%H%M)
playwright-cli -s="$session" screenshot --filename="$screenshot_dir/pin-comment-$stamp.png" >/dev/null 2>&1 || true
cd / && rm -rf "$work_dir"
case "$result" in
  pinned) echo "Đã đăng và ghim bình luận cho video $video_id; ảnh chụp: $screenshot_dir/pin-comment-$stamp.png"; exit 0;;
  ready|already-posted) echo "Thử khô đạt ($result): video $video_id có ô bình luận; câu sẽ đăng: $comment_text"; exit 0;;
  not-public) echo "Video $video_id chưa công khai hoặc chưa có ô bình luận; chạy lại sau."; exit 2;;
  need-login) echo "Hồ sơ Chrome đăng bài chưa đăng nhập: nhờ David đăng nhập."; exit 3;;
  *) echo "Không rõ kết quả ($result); xem ảnh chụp $screenshot_dir/pin-comment-$stamp.png"; exit 1;;
esac
