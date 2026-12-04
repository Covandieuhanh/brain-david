#!/usr/bin/env python3
"""Máy chủ của trang tutruongso.nhanviec.vn (Từ trường số).

Chạy: python3 -I server.py [--host 0.0.0.0] [--port 80]
- Mặc định nghe mọi địa chỉ ở cổng 80: tên miền trỏ thẳng vào địa chỉ IP công khai, router chuyển cổng 80 về máy này.
- GET /            trang index.html
- GET /app.js      mã JavaScript của trang (tách riêng để chính sách bảo mật nội dung chặn mọi mã nội tuyến)
- POST /calculate  nhận JSON {"name", "day", "month", "year", "adult"}, trả kết quả JSON
- GET /health      trả "ok" để kiểm máy chủ còn chạy
Bảo vệ: thời hạn đọc và thời hạn tuyệt đối mỗi kết nối, trần số kết nối cùng lúc, giới hạn số yêu cầu mỗi phút theo địa chỉ người gọi cho mọi tuyến rồi mới tới trần tổng, giới hạn riêng cho phép tính,
giới hạn kích thước phần thân, kiểm kiểu từng trường.
Không ghi tên, ngày sinh, đường dẫn do người gọi gửi hay nội dung yêu cầu vào nhật ký hay tệp nào. Chỉ dùng thư viện chuẩn của Python.
"""
import argparse
import collections
import ipaddress
import json
import re
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from calculation import InputError, calculate  # noqa: E402

FOLDER = Path(__file__).resolve().parent
STATIC_FILES = {
    '/': ((FOLDER / 'index.html').read_bytes(), 'text/html; charset=utf-8'),
    '/index.html': ((FOLDER / 'index.html').read_bytes(), 'text/html; charset=utf-8'),
    '/app.js': ((FOLDER / 'app.js').read_bytes(), 'text/javascript; charset=utf-8'),
}
MAXIMUM_BODY_BYTES = 2048
MAXIMUM_CONNECTIONS = 32
READ_TIMEOUT_SECONDS = 10
CONNECTION_DEADLINE_SECONDS = 20
ALL_REQUESTS_PER_MINUTE = 1200
PAGE_REQUESTS_PER_MINUTE = 120
KNOWN_METHODS = {'GET', 'HEAD', 'POST'}
REQUESTS_PER_MINUTE = 30
TRACKED_ADDRESSES = 5000
NUMBER_PATTERN = re.compile(r'^\d{1,4}$')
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


def clean_number(value):
    """Ngày, tháng, năm chỉ nhận số nguyên dương tối đa bốn chữ số, dạng chuỗi hoặc số nguyên."""
    if isinstance(value, bool):
        raise InputError('Ngày sinh không hợp lệ. Hãy nhập đúng ngày, tháng, năm dương lịch.')
    if isinstance(value, int):
        value = str(value)
    if not isinstance(value, str) or not NUMBER_PATTERN.match(value.strip()):
        raise InputError('Ngày sinh không hợp lệ. Hãy nhập đúng ngày, tháng, năm dương lịch.')
    return int(value.strip())


class Handler(BaseHTTPRequestHandler):
    server_version = 'number-field'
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
            self.refuse(429, 'Bạn tải trang hơi nhiều trong một phút. Hãy thử lại sau ít phút.')
            return False
        if not total_limiter.allow('all'):
            self.refuse(503, 'Trang đang quá tải. Hãy thử lại sau ít phút.')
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
        if self.path.split('?')[0] != '/calculate':
            self.send_json(404, {'error': 'Không có trang này.'})
            return
        self.route_name = '/calculate'
        if not rate_limiter.allow(self.caller_address()):
            self.refuse(429, 'Bạn tra hơi nhiều trong một phút. Hãy thử lại sau ít phút.')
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
        if data.get('adult') is not True:
            self.send_json(400, {'error': 'Hãy xác nhận bạn từ 18 tuổi trở lên.'})
            return
        name = data.get('name')
        try:
            if not isinstance(name, str):
                raise InputError('Hãy nhập họ và tên đầy đủ như trong giấy khai sinh.')
            result = calculate(name, clean_number(data.get('day')), clean_number(data.get('month')), clean_number(data.get('year')))
        except InputError as error:
            self.send_json(400, {'error': str(error)})
            return
        self.send_json(200, result)


def main():
    parser = argparse.ArgumentParser(description='Máy chủ trang Từ trường số')
    parser.add_argument('--host', default='0.0.0.0')
    parser.add_argument('--port', type=int, default=80)
    arguments = parser.parse_args()
    server = LimitedServer((arguments.host, arguments.port), Handler)
    sys.stderr.write(f'Trang Từ trường số chạy ở http://{arguments.host}:{arguments.port}\n')
    server.serve_forever()


if __name__ == '__main__':
    main()
