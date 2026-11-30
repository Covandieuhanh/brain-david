"""Dò mặt cho máy không phải Mac (Windows qua WSL2, Linux): cùng cách gọi, cùng định dạng ra với face-recognition.swift (Vision).
  python face-recognition.py <thư mục khung .jpg> <file json ra>
Mỗi khung: [{x, y, w, h (0–1, gốc trên-trái), m (độ mở miệng / chiều cao mặt)}].
Hai bước: (1) YuNet (OpenCV) tìm khung mặt, bắt được cả mặt nhỏ trong khung 360 px; (2) MediaPipe Face Landmarker đọc viền môi
trên phần mặt đã phóng to → độ mở miệng. Mô hình ở ~/.cache/edit-video-by-style/ (install-video-tools.sh tải).
Khung mặt quy đổi theo thước của Vision bằng face-coefficients.json (đo trên Mac bằng cùng bộ khung: measure-face-coefficients.py cạnh file này)
để bố cục tránh mặt ra giống máy Mac. Gọi qua detect-faces.sh (tự chọn Vision trên Mac, file này ở máy khác)."""
import json, os, sys

import cv2
try:
    import mediapipe       # đo độ mở miệng; máy Windows / Linux chip ARM chưa có bản MediaPipe → chỉ dò khung mặt (m = 0)
except ImportError:
    mediapipe = None

CACHE = os.path.expanduser("~/.cache/edit-video-by-style")
YUNET = os.path.join(CACHE, "face_detection_yunet_2023mar.onnx")
LANDMARK = os.path.join(CACHE, "face_landmarker.task")
COEFFICIENTS = {"center_x_offset": 0.0, "center_y_offset": 0.0, "width_scale": 1.0, "height_scale": 1.0, "mouth_scale": 1.0, "threshold": 0.9}
coefficients_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "face-coefficients.json")
if os.path.exists(coefficients_path):
    COEFFICIENTS.update({key: value for key, value in json.load(open(coefficients_path, encoding="utf-8")).items() if key in COEFFICIENTS})
INNER_LIP_POINTS = [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 324, 318, 402, 317, 14, 87, 178, 88, 95]   # viền môi trong
UPSCALE = 2          # phóng khung lên 2 lần trước khi dò (mặt 20 px → 40 px)
# ngưỡng 0.9 (khoá threshold): đo trên 255 khung, khớp Vision ~90% (Vision bỏ sót mặt nghiêng, YuNet vẫn bắt; ngưỡng thấp hơn thì thêm mặt giả)


def mouth_opening(landmarker, image, x, y, width, height):
    """Độ mở miệng / chiều cao mặt, đọc trên phần mặt phóng to 256 px (khung vuông, chừa lề 40%)."""
    image_height, image_width = image.shape[:2]
    crop_size = max(width, height) * 1.8
    x0, y0 = int(max(0, x + width / 2 - crop_size / 2)), int(max(0, y + height / 2 - crop_size / 2))
    x1, y1 = int(min(image_width, x + width / 2 + crop_size / 2)), int(min(image_height, y + height / 2 + crop_size / 2))
    if x1 - x0 < 4 or y1 - y0 < 4:
        return 0.0
    crop = cv2.resize(image[y0:y1, x0:x1], (256, 256), interpolation=cv2.INTER_CUBIC)
    result = landmarker.detect(mediapipe.Image(image_format=mediapipe.ImageFormat.SRGB, data=cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)))
    if not result.face_landmarks:
        return 0.0
    points = result.face_landmarks[0]
    lip_y = [points[i].y for i in INNER_LIP_POINTS]
    face_y = [point.y for point in points]
    return (max(lip_y) - min(lip_y)) / max(1e-6, max(face_y) - min(face_y))


def main(frames_dir, output_path):
    files = sorted(file_name for file_name in os.listdir(frames_dir) if file_name.endswith(".jpg"))
    detector = None
    results = []
    if mediapipe is None:
        print("⚠ thiếu MediaPipe: chỉ dò khung mặt, không đo độ mở miệng (đoán người nói kém hơn)", file=sys.stderr)
    landmarker = mediapipe.tasks.vision.FaceLandmarker.create_from_options(mediapipe.tasks.vision.FaceLandmarkerOptions(
        base_options=mediapipe.tasks.BaseOptions(model_asset_path=LANDMARK), num_faces=1)) if mediapipe else None
    try:
        for file_name in files:
            image = cv2.imread(os.path.join(frames_dir, file_name))
            image_height, image_width = image.shape[:2]
            enlarged = cv2.resize(image, (image_width * UPSCALE, image_height * UPSCALE), interpolation=cv2.INTER_CUBIC)
            if detector is None:
                detector = cv2.FaceDetectorYN.create(YUNET, "", (image_width * UPSCALE, image_height * UPSCALE), COEFFICIENTS["threshold"], 0.3, 50)
            detector.setInputSize((image_width * UPSCALE, image_height * UPSCALE))
            _, found = detector.detect(enlarged)
            faces = []
            for row in (found if found is not None else []):
                x, y, width, height = [float(value) / UPSCALE for value in row[:4]]
                center_x, center_y = x + width / 2 + COEFFICIENTS["center_x_offset"] * width, y + height / 2 + COEFFICIENTS["center_y_offset"] * height
                scaled_width, scaled_height = width * COEFFICIENTS["width_scale"], height * COEFFICIENTS["height_scale"]
                mouth = mouth_opening(landmarker, image, x, y, width, height) * COEFFICIENTS["mouth_scale"] if landmarker else 0.0
                faces.append({"x": (center_x - scaled_width / 2) / image_width, "y": (center_y - scaled_height / 2) / image_height, "width": scaled_width / image_width, "height": scaled_height / image_height, "mouthOpening": mouth})
            results.append(faces)
    finally:
        if landmarker: landmarker.close()
    json.dump(results, open(output_path, "w"))
    print(f"{len(files)} khung")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
