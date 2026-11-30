"""Bỏ hook đã gãy: lệnh hook nào nhắc tới một script mà tệp đó không còn (đổi tên, xoá, thư mục repo đổi tên) thì bỏ; bỏ cả lệnh trùng trong cùng sự kiện.
Bộ cài hook (install-hooks.py, codex/install-codex.py) gọi trước khi ghi hook mới, nên đổi tên hay xoá script không để lại hook gãy
(hook gãy chặn mọi công cụ của AI; bài học quy trình đặt tên và đổi tên (mã A11), 29/11/2026)."""
import os, re

PATH_TERMINATORS = r'\s"\'`;|&()<>,'   # ký tự kết thúc một đường dẫn trong dòng lệnh


def _script_path_pattern(repo):
    roots = sorted({os.path.abspath(repo), os.path.realpath(repo)}, key=len, reverse=True)
    inside_repository = '|'.join(re.escape(root) + rf'/[^{PATH_TERMINATORS}]+' for root in roots)
    absolute_path = rf'(?<![\w.~$-])/(?:[^{PATH_TERMINATORS}]+/)+[^{PATH_TERMINATORS}/]+\.(?:py|sh|mjs|js)(?![\w])'
    return re.compile(inside_repository + '|' + absolute_path)


def remove_broken_hooks(hooks, repo):
    pattern = _script_path_pattern(repo)
    for event, groups in list(hooks.items()):
        seen = set()
        for group in groups:
            kept = []
            for hook in group.get('hooks', []):
                command = hook.get('command', '')
                key = (group.get('matcher', ''), command)
                paths = [match.group(0) for match in pattern.finditer(command) if '*' not in match.group(0) and '$' not in match.group(0)]
                if any(not os.path.exists(x) for x in paths) or (command and key in seen):
                    continue
                seen.add(key); kept.append(hook)
            group['hooks'] = kept
        hooks[event] = [group for group in groups if group.get('hooks')]
    return hooks
