"""Bỏ hook đã gãy: lệnh hook nào nhắc tới một script mà tệp đó không còn (đổi tên, xoá, thư mục repo đổi tên) thì bỏ; bỏ cả lệnh trùng trong cùng sự kiện.
Bộ cài hook (install-hooks.py, codex/install-codex.py) gọi trước khi ghi hook mới, nên đổi tên hay xoá script không để lại hook gãy
(hook gãy chặn mọi công cụ của AI; bài học quy trình đặt tên và đổi tên (mã A11), 29/11/2026)."""
import os, re

KY_TU_NGAT = r'\s"\'`;|&()<>,'   # ký tự kết thúc một đường dẫn trong dòng lệnh


def _mau(repo):
    goc = sorted({os.path.abspath(repo), os.path.realpath(repo)}, key=len, reverse=True)
    trong_repo = '|'.join(re.escape(g) + rf'/[^{KY_TU_NGAT}]+' for g in goc)
    tuyet_doi = rf'(?<![\w.~$-])/(?:[^{KY_TU_NGAT}]+/)+[^{KY_TU_NGAT}/]+\.(?:py|sh|mjs|js)(?![\w])'
    return re.compile(trong_repo + '|' + tuyet_doi)


def bo_hook_gay(hooks, repo):
    mau = _mau(repo)
    for su_kien, ds in list(hooks.items()):
        da_co = set()
        for g in ds:
            giu = []
            for h in g.get('hooks', []):
                c = h.get('command', '')
                khoa = (g.get('matcher', ''), c)
                duong = [m.group(0) for m in mau.finditer(c) if '*' not in m.group(0) and '$' not in m.group(0)]
                if any(not os.path.exists(x) for x in duong) or (c and khoa in da_co):
                    continue
                da_co.add(khoa); giu.append(h)
            g['hooks'] = giu
        hooks[su_kien] = [g for g in ds if g.get('hooks')]
    return hooks
