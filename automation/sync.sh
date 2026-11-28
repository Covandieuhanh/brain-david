#!/bin/bash
# Đồng bộ 2 chiều bộ não giữa máy này và GitHub.
# Trên máy đã cài (install-brain.sh), ~/.claude/david.md, CLAUDE.md, skills, bộ nhớ và sổ danh mục là LỐI TẮT trỏ vào repo này,
# nên máy và repo là một bản. Lệnh này chỉ còn việc kéo bản mới từ GitHub về và đẩy thay đổi trên máy lên.
#
# HAI REPO, MỘT THƯ MỤC (David 20/11/2026: "trên github chỉ còn những cái có thể dùng chung"):
#   - bo-nao-david (công khai, .git): phần dùng chung — mọi máy kéo / đẩy.
#   - bo-nao-david-mac (riêng tư, .git-mac, chỉ Mac chính): đúng các đường dẫn trong automation/mac-only-list.txt
#     (bot Telegram, lịch tự chạy, trang xem kết quả, lưu trữ…). File vẫn nằm đúng chỗ cũ, nên bot và lịch không phải cài lại.
#   Máy không có .git-mac (máy chỉ dựng video) chỉ đồng bộ repo công khai.
#
# Dùng:
#   bash automation/sync.sh          kéo về rồi đẩy lên (2 chiều) — mặc định
#   bash automation/sync.sh --push   như trên (giữ tên cũ "cập nhật não")
#   bash automation/sync.sh --keo    chỉ kéo bản mới từ GitHub về (đầu phiên)
set -uo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"
CHE_DO="${1:---push}"
DS_RIENG="$REPO/automation/mac-only-list.txt"
RIENG=(); while IFS= read -r l; do RIENG+=("$l"); done < <(grep -v '^#' "$DS_RIENG" 2>/dev/null | sed '/^[[:space:]]*$/d; s|/$||')   # bash 3 của Mac không có mapfile
CO_RIENG=0; [ -d "$REPO/.git-mac" ] && CO_RIENG=1
gr() { git --git-dir="$REPO/.git-mac" --work-tree="$REPO" "$@"; }   # lệnh git cho repo riêng
gc() { git "$@"; }                                                   # lệnh git cho repo công khai

# Repo công khai luôn bỏ qua phần riêng (ghi vào .git/info/exclude — chỉ trên máy, không lên GitHub)
loai_tru_rieng() {
  local ex="$REPO/.git/info/exclude" tam
  mkdir -p "$(dirname "$ex")"; tam=$(mktemp)
  sed '/# >>> mac-only-list/,/# <<< mac-only-list/d' "$ex" 2>/dev/null > "$tam"
  { echo "# >>> mac-only-list (tự sinh từ automation/mac-only-list.txt — không sửa thủ công)"
    for p in "${RIENG[@]}"; do echo "/$p"; done
    echo "# <<< mac-only-list"; } >> "$tam"
  mv "$tam" "$ex"
}

# Tự sửa sau đợt đổi tên sang tiếng Anh (lá A11, 29/11/2026): máy nào còn hook, lối tắt trỏ vào đường dẫn tiếng Việt cũ
# thì tự cài lại một lần (lối tắt tương thích trong tu-dong-hoa/ giữ cho hook cũ chạy được tới lúc này) · keep-old-name
tu_sua_hook() {
  local CL="$HOME/.claude" vai=""
  [ "$(cat "$CL/vai-may" 2>/dev/null)" = chi-video ] && vai="--chi-video"
  if grep -q "/tu-dong-hoa/" "$CL/settings.json" 2>/dev/null || { [ -L "$CL/skills/san-xuat-video" ] && [ ! -e "$CL/skills/video-production" ]; }; then  # keep-old-name
    echo "⚠ Hook hoặc lối tắt còn trỏ vào tên cũ: cài lại bộ não theo tên mới"
    bash "$REPO/automation/install-brain.sh" "$REPO" $vai >/dev/null 2>&1 && echo "✓ Đã cài lại hook và lối tắt theo tên mới" || echo "⚠ Chưa cài lại được: chạy bash $REPO/automation/install-brain.sh"
  fi
  # Lối tắt bộ nhớ của mọi thư mục dự án còn trỏ vào thư mục cũ (co-so-tri-thuc/bo-nho) thì trỏ lại sang knowledge-base/memory · keep-old-name
  for m in "$CL"/projects/*/memory; do
    [ -L "$m" ] && [ ! -e "$m" ] && case "$(readlink "$m")" in *co-so-tri-thuc/bo-nho*) ln -sfn "$REPO/knowledge-base/memory" "$m" && echo "✓ Bộ nhớ: $m";; esac  # keep-old-name
  done
  # Dự án video và kho phiếu việc trên máy này còn tên cũ thì đổi theo bảng (một lần)
  local MV="$HOME/Movies" SO="$HOME/.local/share/phieu-viec" cu=0
  { [ -d "$MV/cho-dang" ] || ls -d "$MV"/tap-* >/dev/null 2>&1; } && cu=1   # keep-old-name
  [ -f "$SO/dang-mo.jsonl" ] && { [ -f "$SO/open-list.jsonl" ] && cat "$SO/dang-mo.jsonl" >> "$SO/open-list.jsonl" && mv "$SO/dang-mo.jsonl" "$SO/dang-mo.jsonl.merged"; cu=1; }   # keep-old-name
  if [ $cu = 1 ]; then
    for d in "$MV" "$SO"; do [ -d "$d" ] && python3 -I "$REPO/automation/rename/rename.py" "$REPO/knowledge-base/rename-table.md" "$d" --apply 2>&1 | tail -1; done
  fi
  if grep -q "/tu-dong-hoa/" "$HOME/.codex/hooks.json" 2>/dev/null; then   # keep-old-name
    python3 -I "$REPO/automation/codex/install-codex.py" >/dev/null 2>&1 && echo "✓ Đã cài lại hook Codex theo tên mới (mở /hooks trong Codex, chọn Trust)"
  fi
  return 0
}

kiem_loi_tat() {
  local CL="$HOME/.claude" thieu=0
  for p in "$CL/david.md" "$CL/CLAUDE.md" "$CL/skills/video-production" "$CL/skills/requirements-gathering" "$CL/skills/browser-control"; do
    [ -L "$p" ] || { echo "⚠ $p không phải lối tắt vào repo — chạy: bash $REPO/automation/install-brain.sh $REPO"; thieu=1; }
  done
  return 0
}

# Nhiều máy cùng đẩy (Mac + các máy dựng video, 20/11/2026): kéo về trước, git tự gộp khi hai máy sửa khác chỗ.
# Hai máy sửa trùng một dòng → huỷ lần gộp (repo về nguyên trạng, không mất bản nào), ghi sổ XUNG_DOT; đầu phiên sau Claude thấy và báo David.
XUNG_DOT="$HOME/.claude/logs/xung-dot-nao.txt"
keo() {   # keo <gc|gr> <tên repo>
  local G=$1 TEN=$2 tep
  $G fetch -q origin || { echo "⚠ Không kết nối được GitHub ($TEN), bỏ qua bước kéo."; return 0; }
  local loi
  if ! loi=$($G pull -q --rebase --autostash origin main 2>&1); then
    tep=$($G diff --name-only --diff-filter=U 2>/dev/null | tr '\n' ' ')
    $G rebase --abort >/dev/null 2>&1
    if [ -z "$tep" ]; then
      # Không có file trùng chỗ: không phải xung đột (git đang bận vì phiên khác cùng chạy, khoá index…). Thử lại một lần;
      # vẫn lỗi thì chỉ cảnh báo nhẹ, lần sau tự kéo (28/11/2026: báo "⛔ xung đột" giả nhiều lần qua bot Sổ nhớ).
      sleep 5
      if loi=$($G pull -q --rebase --autostash origin main 2>&1); then return 0; fi
      tep=$($G diff --name-only --diff-filter=U 2>/dev/null | tr '\n' ' ')
      $G rebase --abort >/dev/null 2>&1
      if [ -z "$tep" ]; then
        mkdir -p "$(dirname "$XUNG_DOT")"
        echo "$(date '+%F %H:%M') kéo $TEN chưa được (không phải xung đột): $(printf '%s' "$loi" | tr '\n' ' ' | cut -c1-200)" >> "$(dirname "$XUNG_DOT")/keo-chua-duoc.txt"
        echo "⚠ Chưa kéo được bản mới của $TEN (git đang bận, không phải xung đột); lần sau tự kéo lại."
        return 0
      fi
    fi
    mkdir -p "$(dirname "$XUNG_DOT")"
    echo "$(date '+%F %H:%M') máy $(hostname -s 2>/dev/null || hostname) và GitHub ($TEN) cùng sửa trùng chỗ: ${tep:-(không rõ file)}. Bản trên máy vẫn giữ nguyên, chưa đẩy." >> "$XUNG_DOT"
    echo "⛔ Xung đột khi kéo về $TEN (hai máy sửa trùng chỗ): ${tep:-xem git status}. Đã huỷ gộp, repo giữ nguyên bản trên máy. Nhờ Claude gộp thủ công rồi chạy lại sync.sh."
    exit 1
  fi
}

day() {   # day <gc|gr> <tên repo> <thông điệp>
  local G=$1 TEN=$2
  if ! $G diff --cached --quiet; then
    $G status --short | grep -v '^??' | tail -30
    $G commit -q -m "$3 $(date '+%F %H:%M')"
  fi
  keo "$G" "$TEN"
  if [ -n "$($G log origin/main..HEAD --oneline 2>/dev/null)" ]; then
    $G push -q origin main && echo "Đã đẩy lên GitHub ($TEN)." || { echo "⚠ Đẩy lên GitHub thất bại ($TEN)."; exit 1; }
  else
    echo "Máy và GitHub đã giống nhau ($TEN)."
  fi
}

loai_tru_rieng
case "$CHE_DO" in
  --keo)
    # Bot Sổ nhớ (có TELEGRAM_STATE_DIR) không dùng nội dung repo và tự dọn phiên 10 phút một lần: không kéo, không báo đồng bộ.
    [ -n "${TELEGRAM_STATE_DIR:-}" ] && exit 0
    [ -s "$XUNG_DOT" ] && { echo "⛔ Lần đồng bộ trước bị xung đột, bộ não máy này CHƯA lên GitHub:"; cat "$XUNG_DOT"; }
    keo gc bo-nao-david
    [ $CO_RIENG = 1 ] && keo gr bo-nao-david-mac
    tu_sua_hook
    if [ -f "$REPO/automation/work-log/install.py" ]; then
      python3 -I "$REPO/automation/work-log/install.py" claude-code --da-cai-bo-nao ||
        echo "⚠ Chưa cài được nhật ký phiên Claude Code."
    fi
    rm -f "$XUNG_DOT"; kiem_loi_tat; echo "Đã kéo bản mới nhất từ GitHub." ;;
  --push|--day|*)
    kiem_loi_tat
    python3 -I "$REPO/automation/scan-secrets.py" "$REPO" || { echo "⛔ Quét thấy bí mật, không đẩy."; exit 1; }
    python3 -I "$REPO/automation/links/check-links.py" || { echo "⛔ Có link gãy (knowledge-base/link-conventions.md), sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/check-process-tree.py" || { echo "⛔ Cây quy trình chưa đạt (process-tree.md mục 2): việc gì cũng phải có lá, điểm duyệt, Xong khi, sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/check-ai-independence.py" || { echo "⛔ Độc lập AI: phần dùng chung phải chạy được trên mọi AI, mọi máy (AGENTS.md mục Nếu bạn không phải Claude Code), sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/root-control-gate.py" || { echo "⛔ Cổng kiểm soát gốc (knowledge-axis.md mục 7): file tầng 0 đổi phải có dòng trong root-evidence-log.md."; exit 1; }
    python3 -I "$REPO/automation/check-two-layer-language.py" || { echo "⛔ Hai lớp ngôn ngữ (lá A11): tên máy đọc tiếng Anh đủ chữ, văn bản tiếng Việt có dấu, không viết tắt; sửa rồi đẩy lại."; exit 1; }
    python3 -I "$REPO/automation/check-wording.py" || true
    # Vòng tuần (continuous-learning Việc 1) quá 7 ngày thì nhắc, không chặn
    VT=$(ls "$REPO/projects/continuous-learning/" 2>/dev/null | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}' | sort | tail -1 | cut -c1-10)
    if [ -n "$VT" ] && [ $(( ( $(date +%s) - $(date -d "$VT" +%s 2>/dev/null || date -j -f %Y-%m-%d "$VT" +%s) ) / 86400 )) -gt 7 ]; then echo "⚠ Vòng tuần gần nhất $VT, đã quá 7 ngày: chạy bash automation/continuous-learning/weekly-cycle.sh"; fi
    # Sổ tay riêng (chỉ trên máy, không lên GitHub): kiểm + sinh chỉ mục, không chặn đẩy.
    [ -d "$HOME/Documents/2-ca-nhan/so-tay" ] && { python3 -I "$REPO/automation/links/check-links.py" --goc "$HOME/Documents/2-ca-nhan/so-tay" || true; }
    gc add -A
    # Chốt chặn: phần riêng không bao giờ lên repo công khai (kể cả khi .git/info/exclude bị mất)
    lot=$(gc diff --cached --name-only --diff-filter=ACMRT | grep -E "^($(printf '%s|' "${RIENG[@]}" | sed 's/|$//; s/\./\\./g'))(/|$)" || true)
    if [ -n "$lot" ]; then gc reset -q -- $lot; echo "⚠ Đã chặn phần riêng Mac khỏi repo công khai: $(echo $lot | head -c 200)"; fi
    day gc bo-nao-david "Cập nhật bộ não"
    if [ $CO_RIENG = 1 ]; then
      co=(); for p in "${RIENG[@]}"; do { [ -e "$p" ] || [ -n "$(gr ls-files -- "$p" | head -1)" ]; } && co+=("$p"); done
      [ ${#co[@]} -gt 0 ] && gr add -A -- "${co[@]}"
      day gr bo-nao-david-mac "Cập nhật phần riêng Mac"
    fi
    rm -f "$XUNG_DOT" ;;
esac
