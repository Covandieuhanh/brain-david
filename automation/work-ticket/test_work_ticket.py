#!/usr/bin/env python3
"""Bài kiểm phiếu việc (quy trình phiếu việc, mã A10): python3 -I automation/work-ticket/test_work_ticket.py
Các ca: làm đúng thứ tự thì đạt · nhảy bước bị chặn · thiếu bằng chứng bị chặn · bước cần mắt xem phải có ghi chú ·
bỏ bước bắt buộc bị chặn · sửa bằng chứng sau khi đánh dấu thì bước đó và các bước sau hết hiệu lực · cổng giao chặn video
chưa qua phiếu và nhận đúng file đã kiểm · file đổi sau khi kiểm thì cổng giao chặn · mọi quy trình có sẵn đọc được và đúng khung · báo cáo giao phải có phiếu chấm ba phạm trù · ghi chú có ký tự đặc biệt không chạy thành lệnh."""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PV = HERE / 'work-ticket.py'
LA = {"la": "THU", "ten": "quy trình thử", "skill": ".", "dau_ra": ["ra.mp4"], "buoc": [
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
        (giao / 'ban.mp4').write_text('video sửa thủ công sau khi kiểm')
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
        (giao / 'preview-other.mp4').write_text('nhẹ')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 1)
        (giao / 'preview-other.mp4').unlink(); (giao / '.an.mov').write_text('ẩn')
        self.assertEqual(self.pv('delivery-check', giao).returncode, 1)                      # file ẩn cũng bị kiểm

    def test_doi_la_phai_co_ly_do(self):
        la2 = dict(LA, la='SHORT', buoc=[{'id': 'x', 'ten': 'một bước'}])
        (Path(self.t.name) / 'leaves/SHORT.json').write_text(json.dumps(la2), encoding='utf-8')
        self.pv('open', 'THU', self.P)
        self.assertEqual(self.pv('open', 'SHORT', self.P, '--fresh').returncode, 1)
        self.assertEqual(self.pv('open', 'SHORT', self.P, '--fresh', '--change-leaf', 'mở nhầm quy trình, việc này là quy trình ngắn').returncode, 0)

    def test_la_thu_khong_qua_cong_that(self):
        env = {k: v for k, v in self.env.items() if k != 'PHIEU_VIEC_THU'}
        r = subprocess.run([sys.executable, '-I', str(PV), 'mo', 'THU', self.P], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 2)                                                 # ngoài bài kiểm: không đọc quy trình ở thư mục lạ

    def test_phieu_cham_ba_pham_tru(self):
        kiem = HERE / 'check-three-categories.py'
        chay = lambda ghi: subprocess.run([sys.executable, '-I', str(kiem), ghi], capture_output=True, text=True).returncode
        self.assertEqual(chay('Tài chính: Kết quả – tốn 20 phút · Thị trường: Vấn đề – chưa có lời khách · Con người: Kết quả – dùng ngay'), 0)
        self.assertEqual(chay('Tài chính: Kết quả · Thị trường: Vấn đề'), 1)                      # thiếu Con người
        self.assertEqual(chay('Tài chính: tốt · Thị trường: Kết quả · Con người: Kết quả'), 1)     # Tài chính chưa phán định
        self.assertEqual(chay('Tài chính: Kết quả · Thị trường: Vấn đề · Con người: Kết quả'), 1)  # thiếu bằng chứng
        self.assertEqual(chay('Tài chính: Kết quả hoặc Vấn đề – … · Thị trường: … · Con người: …'), 1)  # chép nguyên mẫu
        noi_dung = lambda ghi: subprocess.run([sys.executable, '-I', str(kiem), '--content', ghi], capture_output=True, text=True).returncode
        mau = 'Tài chính: Không có – video không nói về giao dịch · Thị trường: Kết quả – đoạn 2:10 về tự động hoá · Con người: Kết quả – màn chốt về tự chủ'
        self.assertEqual(noi_dung(mau), 0)                                                          # nội dung: được ghi Không có
        self.assertEqual(chay(mau), 1)                                                              # xử lý vấn đề: phải đủ ba phạm trù
        self.assertEqual(noi_dung('Tài chính: Không có · Thị trường: Kết quả – đoạn 2:10 về tự động hoá · Con người: Kết quả – màn chốt'), 1)  # Không có phải kèm lý do
        self.assertEqual(chay('Tài chính: Kết quả – tốn 20 phút · Tài chính: Vấn đề – sai hết rồi · Thị trường: Vấn đề – chưa có lời khách · Con người: Kết quả – dùng ngay'), 1)  # chấm một phạm trù hai lần
        self.assertEqual(noi_dung('Tài chính: Không có – Kết quả – đoạn về giao dịch · Thị trường: Kết quả – đoạn về tự động hoá · Con người: Kết quả – màn chốt'), 1)  # hai phán định
        self.assertEqual(noi_dung('Tài chính: Không có – video chỉ nói về thị trường: cách chăm khách · Thị trường: Kết quả – đoạn về tự động hoá · Con người: Kết quả – màn chốt'), 0)  # tên hướng trong lý do không phải nhãn
        self.assertEqual(noi_dung('Tài chính: Không có – … … … · Thị trường: Kết quả – đoạn về tự động hoá · Con người: Kết quả – màn chốt'), 1)  # lý do rỗng
        self.assertEqual(chay('Nội dung: ' + mau), 0)
        self.assertEqual(chay('Đã kiểm: kiểm thử đạt. Tài chính: Kết quả – không chi tiền · Thị trường: Vấn đề – chưa giao thật · Con người: Kết quả – dùng ngay được'), 0)  # nhãn sau dấu chấm hết câu                                               # bài đăng lẻ qua quy trình gốc
        self.assertEqual(chay('**Tài chính**: Kết quả – tốn 20 phút · **Thị trường**: Vấn đề – chưa có lời khách · **Con người**: Kết quả – dùng ngay'), 0)
        for ten, bid in [('ROOT', 'deliver'), ('B1', 'write-back'), ('B6', 'write-back'), ('B7', 'write-back'), ('B8', 'write-back')]:
            d = json.loads((HERE / 'leaves' / f'{ten}.json').read_text(encoding='utf-8'))
            b = next(x for x in d['buoc'] if x['id'] == bid)
            self.assertTrue(any('check-three-categories.py' in k for k in b.get('kiem', [])), f'{ten}:{bid} thiếu kiểm phiếu chấm')
            self.assertTrue(b.get('kiem_lai'), f'{ten}:{bid} phải kiểm lại cả phiếu cũ')

    def test_phan_vai(self):
        kiem = HERE / 'check-role-assignment.py'
        chay = lambda ghi: subprocess.run([sys.executable, '-I', str(kiem), ghi], capture_output=True, text=True).returncode
        self.assertEqual(chay('Dựng video: tự làm vì skill dựng có sẵn · Đọc thử tiêu đề: giao ChatGPT vì cần người xem lạ độc lập'), 0)
        self.assertEqual(chay('Soát mã cảnh: giao cho Codex vì cảnh chuyển động phức tạp'), 0)
        self.assertEqual(chay('Dựng: tự làm'), 1)                                   # thiếu lý do
        self.assertEqual(chay('Ảnh bìa: giao Midjourney vì đẹp hơn nhiều'), 1)      # AI không có trong đội
        self.assertEqual(chay('làm hết'), 1)                                        # không ghi ai làm
        self.assertEqual(chay('Dựng: tự làm vì … …'), 1)                             # lý do rỗng
        self.assertEqual(chay('tự làm vì abcdef ghi gì'), 1)                         # thiếu tên phần việc
        self.assertEqual(chay('Dựng: tự làm vì lý do lý do'), 1)                     # lý do giữ chỗ
        self.assertEqual(chay('Dựng video: Claude tự làm vì skill dựng có sẵn'), 0)
        for ten in ['ROOT', 'B1', 'B6', 'B7', 'B8']:
            d = json.loads((HERE / 'leaves' / f'{ten}.json').read_text(encoding='utf-8'))
            ids = [x['id'] for x in d['buoc']]
            self.assertEqual(ids[1], 'assign-roles', f'{ten}: bước Phân vai phải nằm ngay sau bước đầu')
            b = d['buoc'][1]
            self.assertTrue(any('check-role-assignment.py' in k for k in b.get('kiem', [])), f'{ten}: thiếu bộ kiểm phân vai')
            self.assertTrue(b.get('ap_dung_tu') and b.get('kiem_lai') and b.get('chan_buoc_moi'))
            self.assertEqual(d['buoc'][2].get('can'), [ids[0]], f'{ten}: bước sau Phân vai phải dựa vào bước đầu để phiếu đang mở không hết hiệu lực')

    def test_chen_buoc_moi_khong_pha_phieu(self):
        self.pv('open', 'THU', self.P)
        self.viet('a.txt'); self.pv('done', self.P, 'a')
        self.viet('b.txt'); self.pv('done', self.P, 'b')
        self.viet('ra.mp4', 'video'); self.pv('done', self.P, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.pv('check', self.P).returncode, 0)
        import time
        moi = {"id": "m", "ten": "bước mới", "ghi": "ghi", "ap_dung_tu": time.time() + 5}
        la = {**LA, "buoc": [LA['buoc'][0], moi, {**LA['buoc'][1], "can": ["a"]}, *LA['buoc'][2:]]}
        (Path(self.t.name) / 'leaves/THU.json').write_text(json.dumps(la), encoding='utf-8')
        self.assertEqual(self.pv('check', self.P).returncode, 0)                    # phiếu đã đạt trước mốc: không đòi làm lại
        (self.P / 'checks/ticket-passed.json').unlink()
        r = self.pv('check', self.P); self.assertEqual(r.returncode, 1)              # phiếu đang dở: phải làm bước mới
        self.assertNotIn('expired', (self.P / 'checks/work-ticket.md').read_text(encoding='utf-8'))  # bước cũ không hết hiệu lực
        self.assertEqual(self.pv('done', self.P, 'm', '--note', 'đã ghi phân vai đủ').returncode, 0)
        self.assertEqual(self.pv('check', self.P).returncode, 0)
        lan_dau = json.loads((self.P / 'checks/ticket-passed.json').read_text())['dat_lan_dau']
        self.assertEqual(self.pv('check', self.P).returncode, 0)                     # kiểm lại không đổi mốc đạt lần đầu
        self.assertEqual(json.loads((self.P / 'checks/ticket-passed.json').read_text())['dat_lan_dau'], lan_dau)

    def test_phieu_mo_lai_khong_dung_dau_dat_cu_va_buoc_chan(self):
        import time
        self.pv('open', 'THU', self.P)
        self.viet('a.txt'); self.pv('done', self.P, 'a')
        self.viet('b.txt'); self.pv('done', self.P, 'b')
        self.viet('ra.mp4', 'video'); self.pv('done', self.P, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.pv('check', self.P).returncode, 0)
        moi = {"id": "m", "ten": "bước mới", "ghi": "ghi", "ap_dung_tu": time.time() + 5, "chan_buoc_moi": True}
        la = {**LA, "buoc": [LA['buoc'][0], moi, {**LA['buoc'][1], "can": ["a"]}, *LA['buoc'][2:]]}
        (Path(self.t.name) / 'leaves/THU.json').write_text(json.dumps(la), encoding='utf-8')
        self.pv('open', 'THU', self.P, '--fresh')
        self.pv('done', self.P, 'a')
        self.assertEqual(self.pv('done', self.P, 'b').returncode, 1)                 # bước chặn: chưa phân vai thì không làm bước mới
        self.assertEqual(self.pv('check', self.P).returncode, 1)                     # dấu đạt của lần mở trước không miễn trừ

    def test_ghi_chu_khong_chay_lenh(self):
        la = {**LA, "buoc": [{"id": "a", "ten": "giao", "ghi": "báo cáo", "kiem": ['test "{GHI}" = "a \\$HOME \\`id\\`"']}]}
        (Path(self.t.name) / 'leaves/THU.json').write_text(json.dumps(la), encoding='utf-8')
        self.pv('open', 'THU', self.P)
        self.assertEqual(self.pv('done', self.P, 'a', '--note', 'a $HOME `id`').returncode, 0)   # ký tự đặc biệt giữ nguyên chữ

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
