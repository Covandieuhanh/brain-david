"""Ai nói lúc nào bằng pyannote (speaker-diarization-3.1) — chạy bằng ~/.venvs/pyannote/bin/python.
split-speaker-turns-pyannote.py <file tiếng> <ra.json> [số người: 0 = tự đếm]
Ra: {"count": n, "turns": [{"start", "end", "speaker"}]} — speaker đánh số theo thứ tự xuất hiện (người nói đầu = 0).
split-speaker-turns.py gọi script này trước; lỗi (thiếu venv, thiếu mô hình) thì split-speaker-turns.py quay về cách đoán theo giọng cũ."""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
os.environ.setdefault("HF_HUB_OFFLINE", "1")          # mô hình đã tải sẵn ở ~/.cache/torch/pyannote — không cần mạng
import torch
# torch ≥ 2.6 chỉ nạp các lớp được cho phép; mô hình pyannote 3.x lưu kèm vài lớp siêu dữ liệu → cho phép đúng các lớp đó
from torch.torch_version import TorchVersion
from pyannote.audio.core.task import Specifications, Problem, Resolution
torch.serialization.add_safe_globals([TorchVersion, Specifications, Problem, Resolution])
from pyannote.audio import Pipeline

audio_path, output_path = sys.argv[1], sys.argv[2]
speaker_count = int(sys.argv[3]) if len(sys.argv) > 3 else 0
pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization-3.1")
if pipeline is None:
    sys.exit("không nạp được pyannote/speaker-diarization-3.1")
if torch.backends.mps.is_available():
    pipeline.to(torch.device("mps"))
annotation = pipeline(audio_path, **({"num_speakers": speaker_count} if speaker_count > 0 else {}))
order, turns = [], []
for segment, _, label in annotation.itertracks(yield_label=True):
    if label not in order: order.append(label)
    turns.append({"start": round(segment.start, 2), "end": round(segment.end, 2), "speaker": order.index(label)})
json.dump({"count": len(order), "turns": turns}, open(output_path, "w"))
print(f"pyannote: {len(order)} người · {len(turns)} lượt")
