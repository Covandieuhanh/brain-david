#!/usr/bin/env python3
"""Trang theo dõi tiến độ của một dự án có phiếu việc, dùng trong quy trình xây ứng dụng web theo đúng lõi David yêu cầu (mã C5).
Cách chạy: python3 -I automation/app-build/progress-viewer.py <thư mục dự án> [cổng, mặc định 8791; cổng bận thì tự thử 20 cổng kế tiếp]
Trang đọc trực tiếp phiếu việc (checks/work-ticket.json) và các tệp Markdown trong thư mục dự án mỗi lần tải,
tự làm mới sau 10 giây, nên David thấy ngay phần AI vừa làm. Chỉ nghe ở 127.0.0.1, chỉ dùng thư viện chuẩn."""
import html, json, re, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

if len(sys.argv) < 2 or not Path(sys.argv[1]).expanduser().is_dir():
    sys.exit('Cách chạy: python3 -I progress-viewer.py <thư mục dự án> [cổng]')
PROJECT = Path(sys.argv[1]).expanduser().resolve()
BRAIN = Path(__file__).resolve().parents[2]
PROJECT_NAME = html.escape(PROJECT.name)
def documents():
    """Liệt kê tệp Markdown của dự án mỗi lần tải trang, nên tệp mới hiện ngay."""
    return sorted(p.relative_to(PROJECT).as_posix() for p in list(PROJECT.glob('*.md')) + list(PROJECT.glob('documents/*.md')))
STATUS_LABELS = {'passed': ('Xong', 'done'), 'skipped': ('Bỏ qua có lý do', 'done')}


def inline(text):
    text = html.escape(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', text)
    return text


def markdown_to_html(source):
    """Đổi Markdown đơn giản (tiêu đề, bảng, danh sách, trích dẫn, đoạn) sang HTML."""
    output, table_rows, list_items, list_tag = [], [], [], None

    def flush():
        nonlocal table_rows, list_items, list_tag
        if table_rows:
            head, *body = table_rows
            output.append('<table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
                          + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in row) + '</tr>' for row in body) + '</tbody></table>')
            table_rows = []
        if list_items:
            output.append(f'<{list_tag}>' + ''.join(f'<li>{inline(item)}</li>' for item in list_items) + f'</{list_tag}>')
            list_items, list_tag = [], None

    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith('|'):
            cells = [cell.strip() for cell in stripped.strip('|').split('|')]
            if not all(re.fullmatch(r':?-{3,}:?', cell) for cell in cells):
                table_rows.append(cells)
            continue
        ordered = re.match(r'^\d+\.\s+(.*)', stripped)
        bullet = re.match(r'^[-*]\s+(.*)', stripped)
        if ordered or bullet:
            tag = 'ol' if ordered else 'ul'
            if list_tag and list_tag != tag:
                flush()
            list_tag = tag
            list_items.append((ordered or bullet).group(1))
            continue
        flush()
        heading = re.match(r'^(#{1,4})\s+(.*)', stripped)
        if heading:
            level = len(heading.group(1)) + 1
            output.append(f'<h{level}>{inline(heading.group(2))}</h{level}>')
        elif stripped.startswith('>'):
            output.append(f'<blockquote>{inline(stripped.lstrip("> "))}</blockquote>')
        elif stripped == '---':
            output.append('<hr>')
        elif stripped:
            output.append(f'<p>{inline(stripped)}</p>')
    flush()
    return '\n'.join(output)


def ticket_section():
    ticket_file = PROJECT / 'checks' / 'work-ticket.json'
    if not ticket_file.exists():
        return '<p>Chưa có phiếu việc.</p>', 0, 0
    ticket = json.loads(ticket_file.read_text(encoding='utf-8'))
    leaf_file = BRAIN / 'automation' / 'work-ticket' / 'leaves' / f"{ticket.get('leaf', 'ROOT')}.json"
    order = []
    if leaf_file.exists():
        leaf = json.loads(leaf_file.read_text(encoding='utf-8'))
        order = [(step.get('id'), step.get('name', step.get('id'))) for step in leaf.get('steps', [])]
    if not order:
        order = [(key, key) for key in ticket.get('steps', {})]
    rows, finished = [], 0
    for number, (step_id, title) in enumerate(order, 1):
        state = ticket.get('steps', {}).get(step_id, {})
        label, css = STATUS_LABELS.get(state.get('status'), ('Chưa làm', 'todo'))
        if css == 'done':
            finished += 1
        when = time.strftime('%H:%M %d/%m', time.localtime(state['timestamp'])) if state.get('timestamp') else ''
        note = inline(state.get('note', '') or '')
        rows.append(f'<tr class="{css}"><td>{number}</td><td>{inline(title)}</td><td><span class="badge {css}">{label}</span></td>'
                    f'<td>{when}</td><td class="note">{note}</td></tr>')
    table = ('<table class="ticket"><thead><tr><th>#</th><th>Bước</th><th>Trạng thái</th><th>Lúc</th><th>Ghi chú</th></tr></thead><tbody>'
             + ''.join(rows) + '</tbody></table>')
    return table, finished, len(order)


def page():
    table, finished, total = ticket_section()
    percent = round(finished * 100 / total) if total else 0
    tabs, panels = [], []
    for index, name in enumerate(documents()):
        path = PROJECT / name
        if not path.exists():
            continue
        updated = time.strftime('%H:%M %d/%m', time.localtime(path.stat().st_mtime))
        tabs.append(f'<button onclick="show({index})" id="tab{index}">{html.escape(name)}<small>sửa lúc {updated}</small></button>')
        panels.append(f'<section class="doc" id="doc{index}">{markdown_to_html(path.read_text(encoding="utf-8"))}</section>')
    return f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Theo dõi: {PROJECT_NAME}</title>
<style>
body{{margin:0;font-family:-apple-system,"Segoe UI",Roboto,sans-serif;background:#f4f6f9;color:#1c2430;line-height:1.55}}
header{{background:#13233a;color:#fff;padding:18px 28px}} header h1{{margin:0;font-size:22px}} header p{{margin:4px 0 0;opacity:.8;font-size:14px}}
main{{max-width:1180px;margin:0 auto;padding:20px}} .card{{background:#fff;border-radius:10px;padding:18px 22px;margin-bottom:18px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.bar{{height:12px;background:#e3e8ef;border-radius:6px;overflow:hidden}} .bar div{{height:100%;background:#1f8a5b;width:{percent}%}}
table{{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0}} th,td{{border:1px solid #dde3ea;padding:7px 9px;text-align:left;vertical-align:top}} th{{background:#eef2f7}}
.ticket td.note{{font-size:12.5px;color:#4a5566;max-width:520px}} .badge{{padding:2px 8px;border-radius:10px;font-size:12px;white-space:nowrap}}
.badge.done{{background:#d8f1e4;color:#14633f}} .badge.todo{{background:#eceff3;color:#5b6575}}
.tabs{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}} .tabs button{{border:1px solid #c9d2dd;background:#fff;border-radius:8px;padding:8px 12px;cursor:pointer;font-size:14px;text-align:left}}
.tabs button small{{display:block;color:#7a8596;font-size:11px}} .tabs button.active{{background:#13233a;color:#fff}} .tabs button.active small{{color:#c8d3e3}}
.doc{{display:none}} .doc.active{{display:block}} blockquote{{border-left:4px solid #c9d2dd;margin:8px 0;padding:4px 12px;color:#4a5566;background:#f8fafc}}
code{{background:#eef2f7;padding:1px 4px;border-radius:4px;font-size:90%}} h2{{font-size:21px}} h3{{font-size:17px;margin-top:22px}}
</style></head><body>
<header><h1>{PROJECT_NAME}: theo dõi tiến độ</h1><p>Trang tự làm mới sau 10 giây · lần tải {time.strftime("%H:%M:%S %d/%m/%Y")}</p></header>
<main>
<div class="card"><h2 style="margin-top:0">Phiếu việc: {finished}/{total} bước xong ({percent}%)</h2><div class="bar"><div></div></div>{table}</div>
<div class="card"><h2 style="margin-top:0">Tài liệu của dự án</h2><div class="tabs">{"".join(tabs)}</div>{"".join(panels)}</div>
</main>
<script>
function show(i){{document.querySelectorAll('.doc').forEach(e=>e.classList.remove('active'));document.querySelectorAll('.tabs button').forEach(e=>e.classList.remove('active'));
var d=document.getElementById('doc'+i),t=document.getElementById('tab'+i);if(d){{d.classList.add('active');t.classList.add('active');localStorage.setItem('tab',i);}}}}
show(+(localStorage.getItem('tab')||0));
var y=+(sessionStorage.getItem('y')||0);window.scrollTo(0,y);
setTimeout(function(){{sessionStorage.setItem('y',window.scrollY);location.reload();}},10000);
</script></body></html>'''


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split('?')[0] not in ('/', '/index.html'):
            self.send_error(404)
            return
        body = page().encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *arguments):
        pass


if __name__ == '__main__':
    first_port = int(sys.argv[2]) if len(sys.argv) > 2 else 8791
    # Cổng đã có trang khác chạy thì thử lần lượt 20 cổng kế tiếp, để không dừng vì cổng bận.
    for port in range(first_port, first_port + 20):
        try:
            server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
            break
        except OSError:
            continue
    else:
        sys.exit(f'Không mở được cổng nào từ {first_port} tới {first_port + 19}')
    print(f'Trang theo dõi chạy ở http://127.0.0.1:{port}', flush=True)
    server.serve_forever()
