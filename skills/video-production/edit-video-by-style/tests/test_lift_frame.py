#!/usr/bin/env python3
"""Bài kiểm tọa độ nâng khung (quy trình phiếu việc, mã A10): python3 -I tests/test_lift_frame.py
Khung 1080×1920, mặt chuẩn hoá {x, y, width, height} gốc trên-trái. Kiểm hợp đồng: chỉ dịch lên (scale luôn 1), mức tối đa 400 px,
mặt nhỏ (trên màn hình điện thoại, người hậu cảnh) không là chủ thể, hai người thì giữ cả hai, không đủ mặt thì không nâng."""
import importlib.util, os, sys, unittest

HERE = os.path.dirname(os.path.realpath(__file__))
spec = importlib.util.spec_from_file_location('lift_frame', os.path.join(HERE, '../scripts/lift-frame.py'))
lift_frame = importlib.util.module_from_spec(spec)
sys.argv = ['lift-frame.py']
spec.loader.exec_module(lift_frame)
FRAME_HEIGHT = 1920


def face_box(center_y_pixels, width=0.3, height=0.17, x=0.35):
    """Mặt có tâm ở center_y_pixels (điểm ảnh trên khung dọc)."""
    return {'x': x, 'y': center_y_pixels / FRAME_HEIGHT - height / 2, 'width': width, 'height': height}


class LiftFrameTests(unittest.TestCase):
    def test_high_face_no_lift(self):
        y, scale, _, subject = lift_frame.lift_needed([[face_box(700)]] * 8)
        self.assertEqual((y, scale, subject), (0, 1.0, 'speakers'))

    def test_low_face_lifts_correct_amount(self):
        y, scale, _, _ = lift_frame.lift_needed([[face_box(1050)]] * 8)
        # cần ít nhất tâm − 800 = 250, cằm (1050 + 0.56·0.17·1920 ≈ 1233) chưa quá 1240 → 250
        self.assertEqual(scale, 1.0)
        self.assertTrue(240 <= y <= 260, y)
        self.assertTrue(1050 - y <= 810)   # sau dịch, tâm mặt về khoảng 800

    def test_very_low_face_capped_at_400_no_shrink(self):
        y, scale, note, _ = lift_frame.lift_needed([[face_box(1300)]] * 8)
        self.assertEqual(y, 400)
        self.assertEqual(scale, 1.0)            # trước đây công thức "phóng" cho 0,923 (thu nhỏ hình)
        self.assertIn('xem bằng mắt', note)

    def test_face_on_phone_screen_not_subject(self):
        small_face = {'x': 0.45, 'y': 0.7, 'width': 0.05, 'height': 0.03}
        self.assertIsNone(lift_frame.lift_needed([[small_face]] * 8))

    def test_two_people_keeps_both(self):
        upper_face, lower_face = face_box(900, x=0.1), face_box(1150, x=0.6)
        y, _, _, subject = lift_frame.lift_needed([[upper_face, lower_face]] * 8)
        self.assertEqual(subject, 'two-people')
        # đỉnh đầu người cao (900 − 0.4·0.17·1920 − 0.085·1920 ≈ 606) phải còn ≥ 230 sau dịch
        self.assertTrue(606 - y >= 230 - 10, y)

    def test_few_samples_no_lift(self):
        self.assertIsNone(lift_frame.lift_needed([[face_box(1300)]] + [[]] * 9))


if __name__ == '__main__':
    unittest.main(verbosity=1)
