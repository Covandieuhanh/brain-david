"""Bỏ hook đã gãy: lệnh hook nào nhắc tới một script mà tệp đó không còn (đổi tên, xoá, thư mục repo đổi tên) thì bỏ; bỏ cả lệnh trùng trong cùng sự kiện.
Bộ cài hook (install-hooks.py, codex/install-codex.py) gọi trước khi ghi hook mới, nên đổi tên hay xoá script không để lại hook gãy
(hook gãy chặn mọi công cụ của AI; bài học lá A11, 29/11/2026)."""
import os, re


def bo_hook_gay(hooks, repo):
    repo = os.path.realpath(repo)
    # đường dẫn trong repo, hoặc mọi đường dẫn tuyệt đối tới một script (.py .sh .mjs .js): cả khi thư mục repo đã đổi tên
    mau = re.compile(re.escape(repo) + r'/[^\s"\';|&]+|(?<![\w.~-])/(?:[^\s"\';|&]+/)+[^\s"\';|&/]+\.(?:py|sh|mjs|js)(?![\w])')
    for su_kien, ds in list(hooks.items()):
        da_co = set()
        for g in ds:
            giu = []
            for h in g.get('hooks', []):
                c = h.get('command', '')
                if any(not os.path.exists(m.group(0)) for m in mau.finditer(c)) or c in da_co:
                    continue
                da_co.add(c); giu.append(h)
            g['hooks'] = giu
        hooks[su_kien] = [g for g in ds if g.get('hooks')]
    return hooks
