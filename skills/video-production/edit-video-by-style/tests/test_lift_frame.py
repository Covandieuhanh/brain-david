#!/usr/bin/env python3
"""Bài kiểm tọa độ nâng khung (quy trình phiếu việc, mã A10): python3 -I tests/test_lift_frame.py
Khung 1080×1920, mặt chuẩn hoá {x, y, w, h} gốc trên-trái. Kiểm hợp đồng: chỉ dịch lên (s luôn 1), mức tối đa 400 px,
mặt nhỏ (trên màn hình điện thoại, người hậu cảnh) không là chủ thể, hai người thì giữ cả hai, không đủ mặt thì không nâng."""
import importlib.util, os, sys, unittest

HERE = os.path.dirname(os.path.realpath(__file__))
spec = importlib.util.spec_from_file_location('nang_khung', os.path.join(HERE, '../scripts/lift-frame.py'))
nk = importlib.util.module_from_spec(spec)
sys.argv = ['lift-frame.py']
spec.loader.exec_module(nk)
H = 1920


def mat(cy_px, w=0.3, h=0.17, x=0.35):
    """Mặt có tâm ở cy_px (điểm ảnh trên khung dọc)."""
    return {'x': x, 'y': cy_px / H - h / 2, 'w': w, 'h': h}


class NangKhung(unittest.TestCase):
    def test_mat_cao_khong_nang(self):
        y, s, _, ct = nk.need([[mat(700)]] * 8)
        self.assertEqual((y, s, ct), (0, 1.0, 'speakers'))

    def test_mat_thap_dich_len_dung_muc(self):
        y, s, _, _ = nk.need([[mat(1050)]] * 8)
        # cần ít nhất tâm − 800 = 250, cằm (1050 + 0.56·0.17·1920 ≈ 1233) chưa quá 1240 → 250
        self.assertEqual(s, 1.0)
        self.assertTrue(240 <= y <= 260, y)
        self.assertTrue(1050 - y <= 810)   # sau dịch, tâm mặt về khoảng 800

    def test_rat_thap_gioi_han_400_khong_thu_nho(self):
        y, s, note, _ = nk.need([[mat(1300)]] * 8)
        self.assertEqual(y, 400)
        self.assertEqual(s, 1.0)            # trước đây công thức "phóng" cho 0,923 (thu nhỏ hình)
        self.assertIn('xem bằng mắt', note)

    def test_mat_tren_dien_thoai_khong_la_chu_the(self):
        nho = {'x': 0.45, 'y': 0.7, 'w': 0.05, 'h': 0.03}
        self.assertIsNone(nk.need([[nho]] * 8))

    def test_hai_nguoi_giu_ca_hai(self):
        a, b = mat(900, x=0.1), mat(1150, x=0.6)
        y, _, _, ct = nk.need([[a, b]] * 8)
        self.assertEqual(ct, 'two-people')
        # đỉnh đầu người cao (900 − 0.4·0.17·1920 − 0.085·1920 ≈ 606) phải còn ≥ 230 sau dịch
        self.assertTrue(606 - y >= 230 - 10, y)

    def test_it_mau_thi_khong_nang(self):
        self.assertIsNone(nk.need([[mat(1300)]] + [[]] * 9))


if __name__ == '__main__':
    unittest.main(verbosity=1)
