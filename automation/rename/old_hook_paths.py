"""Đường dẫn cũ mà hook, lịch chạy trên các máy có thể còn gọi (trước lá A11) và tên mới tương ứng.
Bộ cài hook (install-hooks.py, codex/install-codex.py) dùng để đổi lệnh cũ sang đường dẫn mới, giữ nguyên phần còn lại của lệnh
(ví dụ biến môi trường DAVID_NHAT_KY_DIR của kho nhật ký David đã chọn)."""
DUONG_CU = {   # keep-old-name
    '/tu-dong-hoa/dong-bo-hook.sh': '/automation/sync-hook.sh',  # keep-old-name
    '/tu-dong-hoa/dong-bo.sh': '/automation/sync.sh',  # keep-old-name
    '/tu-dong-hoa/nap-bo-nao.sh': '/automation/load-brain.sh',  # keep-old-name
    '/tu-dong-hoa/cai-hook.py': '/automation/install-hooks.py',  # keep-old-name
    '/tu-dong-hoa/cai-dat-bo-nao.sh': '/automation/install-brain.sh',  # keep-old-name
    '/tu-dong-hoa/phieu-viec/nhac-phieu.py': '/automation/work-ticket/ticket-reminder.py',  # keep-old-name
    '/tu-dong-hoa/codex/nap-dau-phien.py': '/automation/codex/session-start-load.py',  # keep-old-name
    '/tu-dong-hoa/hoc-lien-tuc/ghi-tin-hieu.py': '/automation/continuous-learning/record-signals.py',  # keep-old-name
    '/tu-dong-hoa/nhat-ky/ghi.py': '/automation/work-log/record.py',  # keep-old-name
    '/tu-dong-hoa/so-tay/hop-thu-phien.py': '/automation/notebook-bot/session-inbox.py',  # keep-old-name
    '/tu-dong-hoa/so-tay/cong-duyet.py': '/automation/notebook-bot/approval-gate.py',  # keep-old-name
    '/tu-dong-hoa/so-tay/duyet-tu-xa.py': '/automation/notebook-bot/remote-approval.py',  # keep-old-name
}


def doi_hook_cu(hooks):
    """Đổi lệnh hook có đường dẫn cũ sang đường dẫn mới; lệnh cũ không có trong bảng thì bỏ; bỏ lệnh trùng trong cùng sự kiện."""
    for su_kien, ds in list(hooks.items()):
        thay = set()
        for g in ds:
            moi = []
            for h in g.get('hooks', []):
                c = h.get('command', '')
                for a, b in DUONG_CU.items():
                    c = c.replace(a, b)
                if '/tu-dong-hoa/' in c or c in thay:   # keep-old-name
                    continue
                thay.add(c); h['command'] = c; moi.append(h)
            g['hooks'] = moi
        hooks[su_kien] = [g for g in ds if g.get('hooks')]
    return hooks
