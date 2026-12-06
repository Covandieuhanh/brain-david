#!/usr/bin/env python3
"""Bài kiểm phiếu việc (quy trình phiếu việc, mã A10): python3 -I automation/work-ticket/test_work_ticket.py
Các ca: làm đúng thứ tự thì đạt · nhảy bước bị chặn · thiếu bằng chứng bị chặn · bước cần mắt xem phải có ghi chú ·
bỏ bước bắt buộc bị chặn · sửa bằng chứng sau khi đánh dấu thì bước đó và các bước sau hết hiệu lực · cổng giao chặn video
chưa qua phiếu và nhận đúng file đã kiểm · file đổi sau khi kiểm thì cổng giao chặn · mọi quy trình có sẵn đọc được và đúng khung · báo cáo giao phải có phiếu chấm ba phạm trù · ghi chú có ký tự đặc biệt không chạy thành lệnh."""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK_TICKET_SCRIPT = HERE / 'work-ticket.py'
TEST_LEAF = {"code": "TEST", "name": "quy trình thử", "skill": ".", "outputs": ["output.mp4"], "steps": [
    {"id": "a", "name": "bước a", "evidence": ["a.txt"]},
    {"id": "b", "name": "bước b", "evidence": ["b.txt"], "checks": ["test -s {PROJECT}/b.txt"], "skippable_when": "khi không cần b"},
    {"id": "c", "name": "bước c", "evidence": ["output.mp4"], "visual_review": "xem output.mp4"},
    {"id": "d", "name": "giao", "after_pass": True, "note": "tên"}]}


class WorkTicketTest(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        root = Path(self.temporary_directory.name)
        (root / 'leaves').mkdir(); (root / 'leaves/TEST.json').write_text(json.dumps(TEST_LEAF), encoding='utf-8')
        self.env = {**os.environ, 'WORK_TICKET_TEST': '1', 'WORK_TICKET_LEAVES': str(root / 'leaves'), 'WORK_TICKET_STORE': str(root / 'store')}
        self.project = root / 'projects'

    def tearDown(self):
        self.temporary_directory.cleanup()

    def run_ticket(self, *arguments):
        return subprocess.run([sys.executable, '-I', str(WORK_TICKET_SCRIPT), *map(str, arguments)], capture_output=True, text=True, env=self.env)

    def write_file(self, name, content='x'):
        (self.project / name).write_text(content)

    def test_correct_order_passes_and_delivery_gate(self):
        self.assertEqual(self.run_ticket('open', 'TEST', self.project).returncode, 0)
        self.write_file('a.txt'); self.assertEqual(self.run_ticket('done', self.project, 'a').returncode, 0)
        self.write_file('b.txt'); self.assertEqual(self.run_ticket('done', self.project, 'b').returncode, 0)
        self.write_file('output.mp4', 'video')
        self.assertEqual(self.run_ticket('done', self.project, 'c').returncode, 1)                      # thiếu ghi chú mắt xem
        self.assertEqual(self.run_ticket('done', self.project, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ').returncode, 0)
        self.assertEqual(self.run_ticket('done', self.project, 'd', '--note', 'tap').returncode, 1)     # bước sau khi đạt: chưa kiểm phiếu
        result = self.run_ticket('check', self.project); self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('Còn bước sau khi đạt', result.stdout)
        delivery = Path(self.temporary_directory.name) / 'delivery'; delivery.mkdir()
        (delivery / 'copy.mp4').write_text('video')
        self.assertEqual(self.run_ticket('delivery-check', delivery).returncode, 0)                       # đúng file đã kiểm (đổi tên vẫn nhận)
        (delivery / 'leaves.mp4').write_text('video khác')
        self.assertEqual(self.run_ticket('delivery-check', delivery).returncode, 1)                       # video chưa qua phiếu

    def test_skipping_ahead_is_blocked(self):
        self.run_ticket('open', 'TEST', self.project)
        self.write_file('a.txt'); self.write_file('b.txt')
        result = self.run_ticket('done', self.project, 'b')
        self.assertEqual(result.returncode, 1); self.assertIn('bước nền "a"', result.stdout)

    def test_missing_evidence_is_blocked(self):
        self.run_ticket('open', 'TEST', self.project)
        result = self.run_ticket('done', self.project, 'a')
        self.assertEqual(result.returncode, 1); self.assertIn('thiếu bằng chứng', result.stdout)

    def test_skip_step(self):
        self.run_ticket('open', 'TEST', self.project)
        self.write_file('a.txt'); self.run_ticket('done', self.project, 'a')
        self.assertEqual(self.run_ticket('skip', self.project, 'a', '--reason', 'không muốn làm bước này').returncode, 1)   # bắt buộc
        self.assertEqual(self.run_ticket('skip', self.project, 'b', '--reason', 'ngắn').returncode, 1)                       # lý do quá ngắn
        self.assertEqual(self.run_ticket('skip', self.project, 'b', '--reason', 'video dài, không cần làm sạch').returncode, 0)

    def test_changed_evidence_expires_steps(self):
        self.run_ticket('open', 'TEST', self.project)
        self.write_file('a.txt'); self.run_ticket('done', self.project, 'a')
        self.write_file('b.txt'); self.run_ticket('done', self.project, 'b')
        self.write_file('output.mp4', 'video'); self.run_ticket('done', self.project, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.write_file('a.txt', 'đổi điểm cắt')
        result = self.run_ticket('check', self.project)
        self.assertEqual(result.returncode, 1)
        self.assertIn('a · bước a · expired', result.stdout)
        self.assertIn('c · bước c · expired', result.stdout)      # bước phụ thuộc cũng hết hiệu lực

    def test_file_changed_after_check_blocked_at_delivery(self):
        self.run_ticket('open', 'TEST', self.project)
        self.write_file('a.txt'); self.run_ticket('done', self.project, 'a'); self.write_file('b.txt'); self.run_ticket('done', self.project, 'b')
        self.write_file('output.mp4', 'video'); self.run_ticket('done', self.project, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.run_ticket('check', self.project).returncode, 0)
        delivery = Path(self.temporary_directory.name) / 'delivery'; delivery.mkdir()
        (delivery / 'copy.mp4').write_text('video sửa thủ công sau khi kiểm')
        self.assertEqual(self.run_ticket('delivery-check', delivery).returncode, 1)

    def make_passed_ticket(self):
        self.run_ticket('open', 'TEST', self.project)
        self.write_file('a.txt'); self.run_ticket('done', self.project, 'a'); self.write_file('b.txt'); self.run_ticket('done', self.project, 'b')
        self.write_file('output.mp4', 'video'); self.run_ticket('done', self.project, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.run_ticket('check', self.project).returncode, 0)
        delivery = Path(self.temporary_directory.name) / 'delivery'; delivery.mkdir(exist_ok=True)
        (delivery / 'copy.mp4').write_text('video')
        return delivery

    def test_edit_after_pass_blocked_at_delivery(self):
        delivery = self.make_passed_ticket()
        self.assertEqual(self.run_ticket('delivery-check', delivery).returncode, 0)
        self.write_file('b.txt', 'sửa phụ đề sau khi đạt')                                     # không làm lại, không xuất lại
        result = self.run_ticket('delivery-check', delivery)
        self.assertEqual(result.returncode, 1); self.assertIn('hết hiệu lực sau khi đạt', result.stdout)

    def test_preview_follows_full_version(self):
        delivery = self.make_passed_ticket()
        (delivery / 'preview-copy.mp4').write_text('nhẹ')
        self.assertEqual(self.run_ticket('delivery-check', delivery).returncode, 0)
        (delivery / 'preview-other.mp4').write_text('nhẹ')
        self.assertEqual(self.run_ticket('delivery-check', delivery).returncode, 1)
        (delivery / 'preview-other.mp4').unlink(); (delivery / '.hidden.mov').write_text('ẩn')
        self.assertEqual(self.run_ticket('delivery-check', delivery).returncode, 1)                      # file ẩn cũng bị kiểm

    def test_changing_leaf_requires_reason(self):
        short_leaf = dict(TEST_LEAF, code='SHORT', steps=[{'id': 'x', 'name': 'một bước'}])
        (Path(self.temporary_directory.name) / 'leaves/SHORT.json').write_text(json.dumps(short_leaf), encoding='utf-8')
        self.run_ticket('open', 'TEST', self.project)
        self.assertEqual(self.run_ticket('open', 'SHORT', self.project, '--fresh').returncode, 1)
        self.assertEqual(self.run_ticket('open', 'SHORT', self.project, '--fresh', '--change-leaf', 'mở nhầm quy trình, việc này là quy trình ngắn').returncode, 0)

    def test_test_leaf_rejected_outside_test(self):
        env = {check: v for check, v in self.env.items() if check != 'WORK_TICKET_TEST'}
        result = subprocess.run([sys.executable, '-I', str(WORK_TICKET_SCRIPT), 'open', 'TEST', self.project], capture_output=True, text=True, env=env)
        self.assertEqual(result.returncode, 2)                                                 # ngoài bài kiểm: không đọc quy trình ở thư mục lạ

    def test_three_category_score_card(self):
        checker = HERE / 'check-three-categories.py'
        run_checker = lambda note: subprocess.run([sys.executable, '-I', str(checker), note], capture_output=True, text=True).returncode
        self.assertEqual(run_checker('Tài chính: Kết quả – tốn 20 phút · Thị trường: Vấn đề – chưa có lời khách · Con người: Kết quả – dùng ngay'), 0)
        self.assertEqual(run_checker('Tài chính: Kết quả · Thị trường: Vấn đề'), 1)                      # thiếu Con người
        self.assertEqual(run_checker('Tài chính: tốt · Thị trường: Kết quả · Con người: Kết quả'), 1)     # Tài chính chưa phán định
        self.assertEqual(run_checker('Tài chính: Kết quả · Thị trường: Vấn đề · Con người: Kết quả'), 1)  # thiếu bằng chứng
        self.assertEqual(run_checker('Tài chính: Kết quả hoặc Vấn đề – … · Thị trường: … · Con người: …'), 1)  # chép nguyên mẫu
        run_content_checker = lambda note: subprocess.run([sys.executable, '-I', str(checker), '--content', note], capture_output=True, text=True).returncode
        sample = 'Tài chính: Không có – video không nói về giao dịch · Thị trường: Kết quả – đoạn 2:10 về tự động hoá · Con người: Kết quả – màn chốt về tự chủ'
        self.assertEqual(run_content_checker(sample), 0)                                                          # nội dung: được ghi Không có
        self.assertEqual(run_checker(sample), 1)                                                              # xử lý vấn đề: phải đủ ba phạm trù
        self.assertEqual(run_content_checker('Tài chính: Không có · Thị trường: Kết quả – đoạn 2:10 về tự động hoá · Con người: Kết quả – màn chốt'), 1)  # Không có phải kèm lý do
        self.assertEqual(run_checker('Tài chính: Kết quả – tốn 20 phút · Tài chính: Vấn đề – sai hết rồi · Thị trường: Vấn đề – chưa có lời khách · Con người: Kết quả – dùng ngay'), 1)  # chấm một phạm trù hai lần
        self.assertEqual(run_content_checker('Tài chính: Không có – Kết quả – đoạn về giao dịch · Thị trường: Kết quả – đoạn về tự động hoá · Con người: Kết quả – màn chốt'), 1)  # hai phán định
        self.assertEqual(run_content_checker('Tài chính: Không có – video chỉ nói về thị trường: cách chăm khách · Thị trường: Kết quả – đoạn về tự động hoá · Con người: Kết quả – màn chốt'), 0)  # tên hướng trong lý do không phải nhãn
        self.assertEqual(run_content_checker('Tài chính: Không có – … … … · Thị trường: Kết quả – đoạn về tự động hoá · Con người: Kết quả – màn chốt'), 1)  # lý do rỗng
        self.assertEqual(run_checker('Nội dung: ' + sample), 0)
        self.assertEqual(run_checker('Đã kiểm: kiểm thử đạt. Tài chính: Kết quả – không chi tiền · Thị trường: Vấn đề – chưa giao thật · Con người: Kết quả – dùng ngay được'), 0)  # nhãn sau dấu chấm hết câu                                               # bài đăng lẻ qua quy trình gốc
        self.assertEqual(run_checker('**Tài chính**: Kết quả – tốn 20 phút · **Thị trường**: Vấn đề – chưa có lời khách · **Con người**: Kết quả – dùng ngay'), 0)
        for name, step_id in [('ROOT', 'deliver'), ('B1', 'write-back'), ('B6', 'write-back'), ('B7', 'write-back'), ('B8', 'write-back')]:
            leaf_data = json.loads((HERE / 'leaves' / f'{name}.json').read_text(encoding='utf-8'))
            step = next(candidate for candidate in leaf_data['steps'] if candidate['id'] == step_id)
            self.assertTrue(any('check-three-categories.py' in check for check in step.get('checks', [])), f'{name}:{step_id} thiếu kiểm phiếu chấm')
            self.assertTrue(step.get('recheck'), f'{name}:{step_id} phải kiểm lại cả phiếu cũ')

    def test_role_assignment(self):
        checker = HERE / 'check-role-assignment.py'
        run_checker = lambda note: subprocess.run([sys.executable, '-I', str(checker), note], capture_output=True, text=True).returncode
        self.assertEqual(run_checker('Dựng video: tự làm vì skill dựng có sẵn · Đọc thử tiêu đề: giao ChatGPT vì cần người xem lạ độc lập'), 0)
        self.assertEqual(run_checker('Soát mã cảnh: giao cho Codex vì cảnh chuyển động phức tạp'), 0)
        self.assertEqual(run_checker('Dựng: tự làm'), 1)                                   # thiếu lý do
        self.assertEqual(run_checker('Ảnh bìa: giao Midjourney vì đẹp hơn nhiều'), 1)      # AI không có trong đội
        self.assertEqual(run_checker('làm hết'), 1)                                        # không ghi ai làm
        self.assertEqual(run_checker('Dựng: tự làm vì … …'), 1)                             # lý do rỗng
        self.assertEqual(run_checker('tự làm vì abcdef ghi gì'), 1)                         # thiếu tên phần việc
        self.assertEqual(run_checker('Dựng: tự làm vì lý do lý do'), 1)                     # lý do giữ chỗ
        self.assertEqual(run_checker('Dựng video: Claude tự làm vì skill dựng có sẵn'), 0)
        self.assertEqual(run_checker('Khuôn ảnh thẻ: tự làm vì ảnh chỉ có chữ dựng bằng HTML'), 1)   # tạo ảnh phải giao ChatGPT
        self.assertEqual(run_checker('Ảnh nền bài đăng: giao ChatGPT vì quy trình tạo ảnh hai lớp · Ghép chữ lên ảnh: tự làm vì chữ tiếng Việt cần font thật'), 0)
        self.assertEqual(run_checker('Xem bài ảnh của hình mẫu: tự làm vì cần mở trang thật trong trình duyệt'), 0)
        self.assertEqual(run_checker('Ảnh bìa dọc từ khung hình thật: tự làm vì phải giữ đúng người trong video'), 0)
        for name in ['ROOT', 'B1', 'B6', 'B7', 'B8', 'B16', 'B17', 'A5', 'A11', 'A16', 'C3', 'C6', 'C7', 'E4', 'E5', 'A2', 'A4', 'A8', 'A12', 'A15', 'A17', 'A18', 'B9', 'B18', 'C4', 'C5', 'C8', 'E1', 'E3']:
            leaf_data = json.loads((HERE / 'leaves' / f'{name}.json').read_text(encoding='utf-8'))
            ids = [candidate['id'] for candidate in leaf_data['steps']]
            self.assertEqual(ids[1], 'assign-roles', f'{name}: bước Phân vai phải nằm ngay sau bước đầu')
            step = leaf_data['steps'][1]
            self.assertTrue(any('check-role-assignment.py' in check for check in step.get('checks', [])), f'{name}: thiếu bộ kiểm phân vai')
            self.assertTrue(step.get('applies_from') and step.get('recheck') and step.get('blocks_new_steps'))
            self.assertEqual(leaf_data['steps'][2].get('depends_on'), [ids[0]], f'{name}: bước sau Phân vai phải dựa vào bước đầu để phiếu đang mở không hết hiệu lực')

    def test_keep_check_and_independent_review(self):
        run = lambda name, note: subprocess.run([sys.executable, '-I', str(HERE / name), note], capture_output=True, text=True).returncode
        self.assertEqual(run('check-keep-check.py', 'Phụ đề: căn cứ hình mẫu Hormozi đo 06/12, còn đúng'), 0)
        self.assertEqual(run('check-keep-check.py', 'Nền tối: căn cứ đã mất vì hình mẫu dưới trung vị kênh, đưa thành điểm David quyết'), 0)
        self.assertEqual(run('check-keep-check.py', 'Đọc lạnh: căn cứ đã mất vì David bác cách này, David đã quyết: "tìm cách khác"'), 0)
        self.assertEqual(run('check-keep-check.py', 'Nền tối: giữ'), 1)                       # không ghi căn cứ
        self.assertEqual(run('check-keep-check.py', 'Nền tối: căn cứ đã mất vì kết quả thấp'), 1)   # căn cứ mất mà không đưa David quyết
        self.assertEqual(run('check-independent-review.py', 'người soát: tác tử phụ đọc lạnh · đã soát: bảy tệp luật · kết quả sau lần sửa cuối: Đạt'), 0)
        self.assertEqual(run('check-independent-review.py', 'người soát: Codex · đã soát: bảy tệp luật · kết quả sau lần sửa cuối: Chưa đạt'), 1)
        self.assertEqual(run('check-independent-review.py', 'đã soát xong, ổn'), 1)

    def test_role_model_samples(self):
        checker = HERE / 'check-role-model-samples.py'
        run_checker = lambda note: subprocess.run([sys.executable, '-I', str(checker), str(self.project), note], capture_output=True, text=True).returncode
        self.assertEqual(run_checker('đã đọc working-standards · hình mẫu bài viết dài'), 0)            # không có sản phẩm nhìn thấy được
        self.assertEqual(run_checker('hình mẫu ảnh bài đăng: Simon Sinek'), 1)                            # làm ảnh mà không có ảnh chụp mẫu
        samples = Path(self.project) / 'samples'; samples.mkdir(parents=True, exist_ok=True)
        for index in range(5): (samples / f'{index}.jpg').write_bytes(b'x')
        self.assertEqual(run_checker('hình mẫu ảnh bài đăng · mẫu chụp: samples'), 1)                    # thiếu bằng chứng kết quả của chính sản phẩm
        self.assertEqual(run_checker('hình mẫu ảnh bài đăng · mẫu chụp: samples · bằng chứng: 2,7 nghìn lượt bày tỏ cảm xúc'), 0)
        self.assertEqual(run_checker('hình mẫu ảnh bài đăng, việc lớn · mẫu chụp: samples · bằng chứng: 2,7 nghìn lượt'), 1)  # việc lớn cần ít nhất 10 ảnh

    def test_inserted_step_keeps_passed_ticket(self):
        self.run_ticket('open', 'TEST', self.project)
        self.write_file('a.txt'); self.run_ticket('done', self.project, 'a')
        self.write_file('b.txt'); self.run_ticket('done', self.project, 'b')
        self.write_file('output.mp4', 'video'); self.run_ticket('done', self.project, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.run_ticket('check', self.project).returncode, 0)
        import time
        new_step = {"id": "m", "name": "bước mới", "note": "note", "applies_from": time.time() + 5}
        leaf = {**TEST_LEAF, "steps": [TEST_LEAF['steps'][0], new_step, {**TEST_LEAF['steps'][1], "depends_on": ["a"]}, *TEST_LEAF['steps'][2:]]}
        (Path(self.temporary_directory.name) / 'leaves/TEST.json').write_text(json.dumps(leaf), encoding='utf-8')
        self.assertEqual(self.run_ticket('check', self.project).returncode, 0)                    # phiếu đã đạt trước mốc: không đòi làm lại
        (self.project / 'checks/ticket-passed.json').unlink()
        result = self.run_ticket('check', self.project); self.assertEqual(result.returncode, 1)              # phiếu đang dở: phải làm bước mới
        self.assertNotIn('expired', (self.project / 'checks/work-ticket.md').read_text(encoding='utf-8'))  # bước cũ không hết hiệu lực
        self.assertEqual(self.run_ticket('done', self.project, 'm', '--note', 'đã ghi phân vai đủ').returncode, 0)
        self.assertEqual(self.run_ticket('check', self.project).returncode, 0)
        first_passed = json.loads((self.project / 'checks/ticket-passed.json').read_text())['first_passed_at']
        self.assertEqual(self.run_ticket('check', self.project).returncode, 0)                     # kiểm lại không đổi mốc đạt lần đầu
        self.assertEqual(json.loads((self.project / 'checks/ticket-passed.json').read_text())['first_passed_at'], first_passed)

    def test_reopened_ticket_ignores_old_pass_and_blocking_step(self):
        import time
        self.run_ticket('open', 'TEST', self.project)
        self.write_file('a.txt'); self.run_ticket('done', self.project, 'a')
        self.write_file('b.txt'); self.run_ticket('done', self.project, 'b')
        self.write_file('output.mp4', 'video'); self.run_ticket('done', self.project, 'c', '--seen', 'đã xem đầu giữa cuối, mặt rõ')
        self.assertEqual(self.run_ticket('check', self.project).returncode, 0)
        new_step = {"id": "m", "name": "bước mới", "note": "note", "applies_from": time.time() + 5, "blocks_new_steps": True}
        leaf = {**TEST_LEAF, "steps": [TEST_LEAF['steps'][0], new_step, {**TEST_LEAF['steps'][1], "depends_on": ["a"]}, *TEST_LEAF['steps'][2:]]}
        (Path(self.temporary_directory.name) / 'leaves/TEST.json').write_text(json.dumps(leaf), encoding='utf-8')
        self.run_ticket('open', 'TEST', self.project, '--fresh')
        self.run_ticket('done', self.project, 'a')
        self.assertEqual(self.run_ticket('done', self.project, 'b').returncode, 1)                 # bước chặn: chưa phân vai thì không làm bước mới
        self.assertEqual(self.run_ticket('check', self.project).returncode, 1)                     # dấu đạt của lần mở trước không miễn trừ

    def test_note_is_not_executed(self):
        leaf = {**TEST_LEAF, "steps": [{"id": "a", "name": "giao", "note": "báo cáo", "checks": ['test "{NOTE}" = "a \\$HOME \\`id\\`"']}]}
        (Path(self.temporary_directory.name) / 'leaves/TEST.json').write_text(json.dumps(leaf), encoding='utf-8')
        self.run_ticket('open', 'TEST', self.project)
        self.assertEqual(self.run_ticket('done', self.project, 'a', '--note', 'a $HOME `id`').returncode, 0)   # ký tự đặc biệt giữ nguyên chữ

    def test_every_leaf_has_valid_structure(self):
        for leaf_file in sorted((HERE / 'leaves').glob('*.json')):
            leaf_data = json.loads(leaf_file.read_text(encoding='utf-8'))
            self.assertEqual(leaf_data['code'], leaf_file.stem, leaf_file.name)
            ids = [step['id'] for step in leaf_data['steps']]
            self.assertEqual(len(ids), len(set(ids)), leaf_file.name)
            for step in leaf_data['steps']:
                self.assertTrue(step.get('name'), f'{leaf_file.name}:{step["id"]}')
                for dependency in step.get('depends_on', []):
                    self.assertIn(dependency, ids, f'{leaf_file.name}:{step["id"]} dựa vào bước không có')


if __name__ == '__main__':
    unittest.main(verbosity=1)
