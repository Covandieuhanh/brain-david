#!/usr/bin/env python3
"""Máy chủ của trang thiết kế giải pháp: khách kể vấn đề, trang gợi ý ba giải pháp trong chín giải pháp theo chín số.

Chạy: python3 -I server.py [--host 127.0.0.1] [--port 8794] [--allowed-host <tên miền>] [--leads-file <tệp ngoài repo>]
Trên Windows: py -3 -I server.py … (cách cài lịch tự chạy ở run-windows.bat và install-windows.ps1).
- GET /            trang index.html
- GET /app.js      mã JavaScript của trang (tách riêng để chính sách bảo mật nội dung chặn mọi mã nội tuyến)
- GET /questions   chín câu chọn nhanh
- POST /recommend  nhận JSON {"text", "choices"}, trả ba giải pháp hoặc câu hỏi thêm; không lưu gì
- POST /lead       nhận JSON {"name", "contact", "problem", "need", "solutions", "consent"}, lưu một dòng vào tệp dữ liệu khách ngoài repo
- GET /health      trả "ok" để kiểm máy chủ còn chạy
Bảo vệ giống trang Từ trường số: thời hạn mỗi kết nối, trần số kết nối, giới hạn số yêu cầu mỗi phút theo địa chỉ, giới hạn kích thước phần thân, kiểm kiểu từng trường.
Không ghi nội dung khách nhập vào nhật ký. Dữ liệu khách để lại chỉ nằm ở tệp ngoài repo (mặc định ~/Documents/1-career/solution-designer/data/leads.jsonl), quyền đọc chỉ chủ máy.
Chỉ dùng thư viện chuẩn của Python.
"""
import argparse
import collections
import ipaddress
import json
import os
import re
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scoring import InputError, questions, recommend  # noqa: E402

FOLDER = Path(__file__).resolve().parent
STATIC_FILES = {
    '/': ((FOLDER / 'index.html').read_bytes(), 'text/html; charset=utf-8'),
    '/index.html': ((FOLDER / 'index.html').read_bytes(), 'text/html; charset=utf-8'),
    '/app.js': ((FOLDER / 'app.js').read_bytes(), 'text/javascript; charset=utf-8'),
    # Hoạ tiết mặt trống đồng Ngọc Lũ (bản vẽ của Ebaychatter0 trên Wikimedia Commons, giấy phép CC BY-SA 3.0), chỉ giữ độ trong để trang tự tô màu.
    '/drum-face.webp': ((FOLDER / 'drum-face.webp').read_bytes(), 'image/webp'),
    '/questions': (json.dumps(questions(), ensure_ascii=False).encode('utf-8'), 'application/json; charset=utf-8'),
}
LEADS_FILE = (Path.home() / 'Documents' / '1-career' / 'solution-designer' / 'data' / 'leads.jsonl').resolve()
LEADS_PER_MINUTE = 3
LEADS_PER_DAY = 200
ALLOWED_HOSTS = {'127.0.0.1:8794', 'localhost:8794'}
lead_day_counter = {'day': '', 'count': 0}
LEADS_FILE_MAXIMUM_BYTES = 5_000_000
leads_lock = threading.Lock()
MAXIMUM_BODY_BYTES = 12288  # đủ cho vấn đề 1500 ký tự và nhu cầu bổ sung 500 ký tự tiếng Việt có dấu
MAXIMUM_CONNECTIONS = 32
READ_TIMEOUT_SECONDS = 10
CONNECTION_DEADLINE_SECONDS = 20
ALL_REQUESTS_PER_MINUTE = 1200
PAGE_REQUESTS_PER_MINUTE = 120
KNOWN_METHODS = {'GET', 'HEAD', 'POST'}
REQUESTS_PER_MINUTE = 30
TRACKED_ADDRESSES = 5000
# Ký tự điều khiển, ký tự tách dòng ngầm (NEL, U+2028, U+2029) và ký tự đổi hướng chữ: thay bằng dấu cách.
CONTROL_CHARACTERS = re.compile('[\x00-\x1f\x7f-\x9f\u2028\u2029\u202a-\u202e\u2066-\u2069\ud800-\udfff]')
SECURITY_HEADERS = {
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'DENY',
    'Referrer-Policy': 'no-referrer',
    'Permissions-Policy': 'camera=(), microphone=(), geolocation=()',
    'Strict-Transport-Security': 'max-age=31536000',
    'Content-Security-Policy': ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
                                "font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; "
                                "form-action 'self'; base-uri 'none'; frame-ancestors 'none'; object-src 'none'"),
}


class RateLimiter:
    """Đếm số lần gọi trong 60 giây theo địa chỉ, an toàn giữa các luồng, dung lượng cố định."""

    def __init__(self, limit, capacity):
        self.limit = limit
        self.capacity = capacity
        self.lock = threading.Lock()
        self.records = collections.OrderedDict()

    def allow(self, address):
        now = time.monotonic()
        with self.lock:
            times = self.records.pop(address, None)
            if times is None:
                times = collections.deque(maxlen=self.limit)
            while times and now - times[0] >= 60:
                times.popleft()
            allowed = len(times) < self.limit
            if allowed:
                times.append(now)
            self.records[address] = times
            while len(self.records) > self.capacity:
                self.records.popitem(last=False)  # bỏ địa chỉ cũ nhất, không xoá cả bộ đếm
            return allowed


rate_limiter = RateLimiter(REQUESTS_PER_MINUTE, TRACKED_ADDRESSES)
# Mọi tuyến: giới hạn theo địa chỉ trước, để một nguồn không ăn hết trần tổng của cả trang.
page_limiter = RateLimiter(PAGE_REQUESTS_PER_MINUTE, TRACKED_ADDRESSES)
# Trần tổng cho mọi yêu cầu của cả máy chủ: vẫn giữ tải khi kẻ gọi đổi nhiều địa chỉ làm bảng theo địa chỉ bị đẩy ra.
total_limiter = RateLimiter(ALL_REQUESTS_PER_MINUTE, 1)


def normalize_address(text):
    """Chuẩn hoá địa chỉ IP; giá trị không phải địa chỉ hợp lệ gom chung một nhãn để không làm phình bảng."""
    try:
        address = ipaddress.ip_address(text.strip())
    except ValueError:
        return 'invalid-address'
    if address.version == 6:
        return str(ipaddress.ip_network(f'{address}/64', strict=False))  # gom theo khối /64 như nhà mạng cấp
    return str(address)


class LimitedServer(ThreadingHTTPServer):
    """Máy chủ đa luồng có trần số kết nối cùng lúc; vượt trần thì đóng kết nối mới ngay."""
    daemon_threads = True

    def __init__(self, *arguments, **keyword_arguments):
        super().__init__(*arguments, **keyword_arguments)
        self.slots = threading.BoundedSemaphore(MAXIMUM_CONNECTIONS)

    def process_request(self, request, client_address):
        if not self.slots.acquire(blocking=False):
            self.shutdown_request(request)
            return
        super().process_request(request, client_address)

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            self.slots.release()


def clean_text(value, maximum, message, required=True):
    """Chuỗi một dòng, bỏ ký tự điều khiển, cắt khoảng trắng; rỗng khi bắt buộc hoặc quá dài thì báo lỗi."""
    if not isinstance(value, str):
        raise InputError(message)
    value = CONTROL_CHARACTERS.sub(' ', value).strip()
    if (required and not value) or len(value) > maximum:
        raise InputError(message)
    return value


lead_limiter = RateLimiter(LEADS_PER_MINUTE, TRACKED_ADDRESSES)


def save_lead(data):
    """Kiểm từng trường rồi nối một dòng JSON vào tệp dữ liệu khách; tệp chỉ chủ máy đọc được."""
    if data.get('consent') is not True:
        raise InputError('Vui lòng xác nhận đồng ý lưu thông tin theo nội dung bên trên để gửi yêu cầu tư vấn.')
    name = clean_text(data.get('name'), 80, 'Vui lòng nhập họ tên (tối đa 80 ký tự).')
    contact = clean_text(data.get('contact'), 80, 'Vui lòng nhập số điện thoại, Zalo hoặc email (tối đa 80 ký tự).')
    problem = clean_text(data.get('problem', ''), 1500, 'Vấn đề đã chia sẻ dài quá 1500 ký tự.', required=False)
    need = clean_text(data.get('need', ''), 500, 'Nhu cầu bổ sung dài quá 500 ký tự.', required=False)
    solutions = data.get('solutions', [])
    if (not isinstance(solutions, list) or len(solutions) > 3
            or any(isinstance(item, bool) or not isinstance(item, int) or not 1 <= item <= 9 for item in solutions)):
        raise InputError('Yêu cầu không hợp lệ.')
    record = {'time': time.strftime('%Y-%m-%d %H:%M:%S'), 'name': name, 'contact': contact, 'problem': problem, 'need': need, 'solutions': solutions}
    with leads_lock:
        today = time.strftime('%Y-%m-%d')
        if lead_day_counter['day'] != today:
            lead_day_counter.update(day=today, count=0)
        if lead_day_counter['count'] >= LEADS_PER_DAY:
            raise InputError('Hệ thống đã đạt giới hạn đăng ký trong ngày. Vui lòng thử lại vào ngày mai.')
        LEADS_FILE.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        os.chmod(LEADS_FILE.parent, 0o700)
        if LEADS_FILE.exists() and LEADS_FILE.stat().st_size > LEADS_FILE_MAXIMUM_BYTES:
            raise InputError('Hệ thống đang bận. Vui lòng thử lại sau.')
        lead_day_counter['count'] += 1
        descriptor = os.open(LEADS_FILE, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        with os.fdopen(descriptor, 'a', encoding='utf-8', newline='\n') as file:
            file.write(json.dumps(record, ensure_ascii=True) + '\n')  # chỉ ký tự ASCII: không ký tự nào cắt dòng ngầm


class Handler(BaseHTTPRequestHandler):
    server_version = 'solution-designer'
    sys_version = ''
    timeout = READ_TIMEOUT_SECONDS  # thời hạn đọc tiêu đề và phần thân của mỗi kết nối
    route_name = 'không khớp tuyến'

    def setup(self):
        super().setup()
        # Thời hạn tuyệt đối cho cả kết nối: quá hạn thì đóng socket, kể cả khi kẻ gọi gửi nhỏ giọt từng byte.
        self.deadline = threading.Timer(CONNECTION_DEADLINE_SECONDS, self.close_connection_now)
        self.deadline.daemon = True
        self.deadline.start()

    def close_connection_now(self):
        try:
            self.connection.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass

    def finish(self):
        self.deadline.cancel()
        try:
            super().finish()
        except OSError:
            pass

    def handle_one_request(self):
        try:
            super().handle_one_request()
        except (OSError, ValueError):
            self.close_connection = True

    def end_headers(self):
        # Mọi phản hồi, kể cả phản hồi lỗi do thư viện tự tạo, đều mang tiêu đề bảo mật.
        if not getattr(self, 'security_headers_sent', False):
            self.security_headers_sent = True
            for name, value in SECURITY_HEADERS.items():
                self.send_header(name, value)
        super().end_headers()

    def send_response(self, *arguments, **keyword_arguments):
        self.security_headers_sent = False
        super().send_response(*arguments, **keyword_arguments)

    def parse_request(self):
        if not super().parse_request():
            return False
        if self.headers.defects:  # khối tiêu đề sai cú pháp: không xử lý tiếp
            self.refuse(400, 'Yêu cầu không hợp lệ.')
            return False
        if not page_limiter.allow(self.caller_address()):
            self.refuse(429, 'Số lượt truy cập trong một phút đã vượt giới hạn. Vui lòng thử lại sau ít phút.')
            return False
        if not total_limiter.allow('all'):
            self.refuse(503, 'Trang đang quá tải. Vui lòng thử lại sau ít phút.')
            return False
        return True

    def refuse(self, status, message):
        body = json.dumps({'error': message}, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Retry-After', '60')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Connection', 'close')
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)
        self.close_connection = True

    def log_message(self, format_text, *arguments):
        # Chỉ ghi tên tuyến cố định và mã trả về; không ghi đường dẫn do người gọi gửi hay nội dung nhập.
        status = arguments[1] if len(arguments) > 1 else ''
        method = self.command if self.command in KNOWN_METHODS else 'phương thức khác'
        sys.stderr.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")} {method} {self.route_name} {status}\n')

    def log_error(self, format_text, *arguments):
        sys.stderr.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")} lỗi kết nối\n')

    def caller_address(self):
        # Chỉ tin địa chỉ do Cloudflare Tunnel chuyển tới khi kết nối đến từ chính máy này (nơi cloudflared chạy).
        if self.client_address[0] == '127.0.0.1' and self.headers.get('CF-Connecting-IP'):
            return normalize_address(self.headers.get('CF-Connecting-IP')[:64])
        return normalize_address(self.client_address[0])

    def send(self, status, body, content_type):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

    def send_json(self, status, data):
        self.send(status, json.dumps(data, ensure_ascii=False).encode('utf-8'), 'application/json; charset=utf-8')

    def do_GET(self):
        path = self.path.split('?')[0]
        if path in STATIC_FILES:
            self.route_name = path
            body, content_type = STATIC_FILES[path]
            self.send(200, body, content_type)
        elif path == '/health':
            self.route_name = '/health'
            self.send(200, b'ok', 'text/plain; charset=utf-8')
        else:
            self.send(404, 'Không có trang này.'.encode('utf-8'), 'text/plain; charset=utf-8')

    do_HEAD = do_GET

    def do_POST(self):
        path = self.path.split('?')[0]
        if path not in ('/recommend', '/lead'):
            self.send_json(404, {'error': 'Không có trang này.'})
            return
        self.route_name = path
        # Chỉ nhận dữ liệu JSON từ chính trang này: trình duyệt phải hỏi trước khi gửi kiểu JSON từ trang khác, và máy chủ không cho phép.
        content_type = (self.headers.get('Content-Type') or '').split(';')[0].strip().lower()
        host = (self.headers.get('Host') or '').strip().lower()
        origin = self.headers.get('Origin')
        # Tên miền công khai (đi qua đường hầm) bắt buộc có Origin khớp đúng địa chỉ HTTPS; trên máy thì Origin có thể vắng.
        local_host = host in {f'127.0.0.1:{self.server.server_address[1]}', f'localhost:{self.server.server_address[1]}'}
        allowed_origins = {'http://' + host, 'https://' + host} if local_host else {'https://' + host}
        if (content_type != 'application/json' or host not in ALLOWED_HOSTS
                or (origin is None and not local_host)
                or (origin is not None and origin.strip().lower() not in allowed_origins)):
            self.send_json(403, {'error': 'Yêu cầu không hợp lệ.'})
            return
        limiter = lead_limiter if path == '/lead' else rate_limiter
        if not limiter.allow(self.caller_address()):
            self.refuse(429, 'Số lượt gửi trong một phút đã vượt giới hạn. Vui lòng thử lại sau ít phút.')
            return
        # Ranh giới phần thân phải rõ ràng: đúng một Content-Length chỉ gồm chữ số ASCII, không có Transfer-Encoding.
        lengths = self.headers.get_all('Content-Length') or []
        if (len(lengths) != 1 or self.headers.get('Transfer-Encoding') is not None
                or not re.fullmatch(r'[0-9]{1,5}', lengths[0].strip(' \t'))):
            self.close_connection = True
            length = -1
        else:
            length = int(lengths[0].strip(' \t'))
        if length <= 0 or length > MAXIMUM_BODY_BYTES:
            self.close_connection = True
            self.send_json(400, {'error': 'Yêu cầu không hợp lệ.'})
            return
        try:
            body = self.rfile.read(length)
            if len(body) != length:
                self.close_connection = True
                raise ValueError  # phần thân thiếu byte so với Content-Length
            data = json.loads(body.decode('utf-8'))
            if not isinstance(data, dict):
                raise ValueError
        except (ValueError, UnicodeDecodeError, RecursionError, OSError):
            self.send_json(400, {'error': 'Yêu cầu không hợp lệ.'})
            return
        try:
            if path == '/recommend':
                self.send_json(200, recommend(data.get('text', ''), data.get('choices', [])))
            else:
                save_lead(data)
                self.send_json(200, {'status': 'saved'})
        except InputError as error:
            self.send_json(400, {'error': str(error)})
        except (OSError, ValueError):
            self.send_json(500, {'error': 'Chưa lưu được thông tin. Vui lòng thử lại sau.'})


def main():
    parser = argparse.ArgumentParser(description='Máy chủ trang thiết kế giải pháp')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8794)
    parser.add_argument('--leads-file', default='',
                        help='tệp lưu thông tin khách để lại, đặt ngoài repo (mặc định ~/Documents/1-career/solution-designer/data/leads.jsonl)')
    parser.add_argument('--allowed-host', action='append', default=[],
                        help='tên miền công khai được phép (ví dụ thietkegiaiphap.david.vn), lặp lại được')
    arguments = parser.parse_args()
    global LEADS_FILE
    if arguments.leads_file:
        LEADS_FILE = Path(arguments.leads_file).expanduser().resolve()
    repository_folder = FOLDER.parent.parent
    if LEADS_FILE.is_relative_to(repository_folder):
        sys.exit('Tệp dữ liệu khách không được nằm trong repo bộ não; hãy chọn thư mục ngoài repo.')
    ALLOWED_HOSTS.update({f'127.0.0.1:{arguments.port}', f'localhost:{arguments.port}'})
    ALLOWED_HOSTS.update(host.strip().lower() for host in arguments.allowed_host)
    server = LimitedServer((arguments.host, arguments.port), Handler)
    sys.stderr.write(f'Trang thiết kế giải pháp chạy ở http://{arguments.host}:{arguments.port}\n')
    server.serve_forever()


if __name__ == '__main__':
    main()
