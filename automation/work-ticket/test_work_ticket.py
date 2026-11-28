#!/usr/bin/env python3
"""Bài kiểm phiếu việc (lá A10): python3 -I automation/work-ticket/test_work_ticket.py
Các ca: làm đúng thứ tự thì đạt · nhảy bước bị chặn · thiếu bằng chứng bị chặn · bước cần mắt xem phải có ghi chú ·
bỏ bước bắt buộc bị chặn · sửa bằng chứng sau khi đánh dấu thì bước đó và các bước sau hết hiệu lực · cổng giao chặn video
chưa qua phiếu và nhận đúng file đã kiểm · file đổi sau khi kiểm thì cổng giao chặn · mọi lá có sẵn đọc được và đúng khung."""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PV = HERE / 'work-ticket.py'
LA = {"la": "THU", "ten": "lá thử", "skill": ".", "dau_ra": ["ra.mp4"], "buoc": [
    {"id": "a", "ten": "bước a", "bang_chung": ["a.txt"]},
    {"id": "b", "ten": "bước b", "bang_chung": ["b.txt"], "kiem": ["test -s {P}/b.txt"], "bo_duoc": "khi không cần b"},
    {"id": "c", "ten": "bước c", "bang_chung": ["ra.mp4"], "mat": "xem ra.mp4"},
    {"id": "d", "ten": "giao", "sau_dat": True, "ghi": "tên"}]}


class PhieuViec(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        r = Path(self.t.name)
        (r / 'leaves').mkdir(); (r / 'leaves/THU.json').write_text(json.dumps(LA), encoding='utf-8')
        self.env = {**os.environ, 'PHIEU_VIEC_THU': '1', 'PHIEU_VIEC_LA': str(r / 'leaves'), 'PHIEU_VIEC_SO': str(r / 'so')}
        self.P = r / 'projects'

    def tearDown(self):
        self.t.cleanup()

    def pv(self, *a):
        return subprocess.run([sys.executable, '-I', str(PV), *map(str, a)], capture_output=True, text=True, env=self.env)

    def viet(self, ten, noi='x'):
        (self.P / ten).write_text(noi)

    def test_dung_thu_tu_thi_dat_va_cong_giao(self):
        self.assertEqual(self.pv('open', 'THU', self.P).returncode, 0)
        self.viet('a.txt'); self.assertEqual(self.pv('done', self.P, 'a').returncode, 0)
        self.viet('b.txt'); self.assertEqual(self.pv('done', self.P, 'b').returncode, 0)
        self.viet('ra.mp4', 'video')
        self.assertEqual(self.pv('done', self.P, 'c').returncode, 1)                      # thiếu ghi chú mắt xem
        self.assertEqual(self.pv('done', self.P, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ').returncode, 0)
        self.assertEqual(self.pv('done', self.P, 'd', '--note', 'tap').returncode, 1)     # bước sau khi đạt: chưa kiem
        r = self.pv('check', self.P); self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn('Còn bước sau khi đạt', r.stdout)
        giao = Path(self.t.name) / 'giao'; giao.mkdir()
        (giao / 'ban.mp4').write_text('video')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 0)                       # đúng file đã kiểm (đổi tên vẫn nhận)
        (giao / 'leaves.mp4').write_text('video khác')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 1)                       # video chưa qua phiếu

    def test_nhay_buoc_bi_chan(self):
        self.pv('open', 'THU', self.P)
        self.viet('a.txt'); self.viet('b.txt')
        r = self.pv('done', self.P, 'b')
        self.assertEqual(r.returncode, 1); self.assertIn('bước nền "a"', r.stdout)

    def test_thieu_bang_chung_bi_chan(self):
        self.pv('open', 'THU', self.P)
        r = self.pv('done', self.P, 'a')
        self.assertEqual(r.returncode, 1); self.assertIn('thiếu bằng chứng', r.stdout)

    def test_bo_buoc(self):
        self.pv('open', 'THU', self.P)
        self.viet('a.txt'); self.pv('done', self.P, 'a')
        self.assertEqual(self.pv('skip', self.P, 'a', '--reason', 'không muốn làm bước này').returncode, 1)   # bắt buộc
        self.assertEqual(self.pv('skip', self.P, 'b', '--reason', 'ngắn').returncode, 1)                       # lý do quá ngắn
        self.assertEqual(self.pv('skip', self.P, 'b', '--reason', 'video dài, không cần làm sạch').returncode, 0)

    def test_doi_bang_chung_thi_het_hieu_luc(self):
        self.pv('open', 'THU', self.P)
        self.viet('a.txt'); self.pv('done', self.P, 'a')
        self.viet('b.txt'); self.pv('done', self.P, 'b')
        self.viet('ra.mp4', 'video'); self.pv('done', self.P, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.viet('a.txt', 'đổi điểm cắt')
        r = self.pv('check', self.P)
        self.assertEqual(r.returncode, 1)
        self.assertIn('a · bước a · expired', r.stdout)
        self.assertIn('c · bước c · expired', r.stdout)      # bước phụ thuộc cũng hết hiệu lực

    def test_file_doi_sau_khi_kiem_thi_cong_giao_chan(self):
        self.pv('open', 'THU', self.P)
        self.viet('a.txt'); self.pv('done', self.P, 'a'); self.viet('b.txt'); self.pv('done', self.P, 'b')
        self.viet('ra.mp4', 'video'); self.pv('done', self.P, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.pv('check', self.P).returncode, 0)
        giao = Path(self.t.name) / 'giao'; giao.mkdir()
        (giao / 'ban.mp4').write_text('video sửa tay sau khi kiểm')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 1)

    def lam_dat(self):
        self.pv('open', 'THU', self.P)
        self.viet('a.txt'); self.pv('done', self.P, 'a'); self.viet('b.txt'); self.pv('done', self.P, 'b')
        self.viet('ra.mp4', 'video'); self.pv('done', self.P, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.pv('check', self.P).returncode, 0)
        giao = Path(self.t.name) / 'giao'; giao.mkdir(exist_ok=True)
        (giao / 'ban.mp4').write_text('video')
        return giao

    def test_sua_sau_khi_dat_thi_cong_giao_chan(self):
        giao = self.lam_dat()
        self.assertEqual(self.pv('delivery-check', giao).returncode, 0)
        self.viet('b.txt', 'sửa phụ đề sau khi đạt')                                     # không làm lại, không xuất lại
        r = self.pv('delivery-check', giao)
        self.assertEqual(r.returncode, 1); self.assertIn('hết hiệu lực sau khi đạt', r.stdout)

    def test_ban_xem_nhe_theo_ban_dai(self):
        giao = self.lam_dat()
        (giao / 'preview-ban.mp4').write_text('nhẹ')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 0)
        (giao / 'preview-khac.mp4').write_text('nhẹ')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 1)
        (giao / 'preview-khac.mp4').unlink(); (giao / '.an.mov').write_text('ẩn')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 1)                      # file ẩn cũng bị kiểm

    def test_doi_la_phai_co_ly_do(self):
        la2 = dict(LA, la='NGAN', buoc=[{'id': 'x', 'ten': 'một bước'}])
        (Path(self.t.name) / 'leaves/NGAN.json').write_text(json.dumps(la2), encoding='utf-8')
        self.pv('open', 'THU', self.P)
        self.assertEqual(self.pv('open', 'NGAN', self.P, '--fresh').returncode, 1)
        self.assertEqual(self.pv('open', 'NGAN', self.P, '--fresh', '--change-leaf', 'mở nhầm lá, việc này là lá ngắn').returncode, 0)

    def test_ten_lenh_cu_van_chay(self):
        self.assertEqual(self.pv('open', 'THU', self.P).returncode, 0)                      # lệnh trước lá A11 vẫn nhận
        self.viet('a.txt'); self.assertEqual(self.pv('done', self.P, 'a').returncode, 0)
        self.assertEqual(self.pv('trang-thai', self.P).returncode, 0)  # keep-old-name

    def test_phieu_truoc_doi_ten_doc_theo_ten_moi(self):
        import importlib.util
        sp = importlib.util.spec_from_file_location('wt', PV); wt = importlib.util.module_from_spec(sp); sp.loader.exec_module(wt)
        ph = wt.chuan({'la': 'GOC', 'buoc': {'muc-tieu': {}, 'giao': {}, 'x': {}}})  # keep-old-name
        self.assertEqual(ph['la'], 'ROOT')
        self.assertEqual(sorted(ph['buoc']), ['deliver', 'goals', 'x'])

    def test_la_thu_khong_qua_cong_that(self):
        env = {k: v for k, v in self.env.items() if k != 'PHIEU_VIEC_THU'}
        r = subprocess.run([sys.executable, '-I', str(PV), 'mo', 'THU', self.P], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 2)                                                 # ngoài bài kiểm: không đọc lá ở thư mục lạ

    def test_moi_la_dung_khung(self):
        for f in sorted((HERE / 'leaves').glob('*.json')):
            d = json.loads(f.read_text(encoding='utf-8'))
            self.assertEqual(d['la'], f.stem, f.name)
            ids = [b['id'] for b in d['buoc']]
            self.assertEqual(len(ids), len(set(ids)), f.name)
            for b in d['buoc']:
                self.assertTrue(b.get('ten'), f'{f.name}:{b["id"]}')
                for k in b.get('can', []):
                    self.assertIn(k, ids, f'{f.name}:{b["id"]} dựa vào bước không có')


if __name__ == '__main__':
    unittest.main(verbosity=1)
