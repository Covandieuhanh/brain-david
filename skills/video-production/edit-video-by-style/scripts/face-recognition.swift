// Dò mặt bằng Vision của macOS (không cần cài gì): faces <thư mục khung .jpg> <tệp json ra>
// Mỗi khung: [{x, y, width, height (0–1, gốc trên-trái), mouthOpening (độ mở miệng theo chiều cao khung)}]
// Thêm 28/11/2026: người ngồi nghiêng hoặc quay đi không dò được mặt thì lấy dáng người (VNDetectHumanRectanglesRequest, nửa thân trên)
// và ước vùng đầu ở phần trên của dáng, ghi kèm "estimated": 1 (ước lượng, mouthOpening = 0). Không có bước này thì hiệu ứng đặt đè lên đầu người đó.
import Foundation
import Vision

let arguments = CommandLine.arguments
let frameDirectory = URL(fileURLWithPath: arguments[1])
let frameFiles = try FileManager.default.contentsOfDirectory(at: frameDirectory, includingPropertiesForKeys: nil)
  .filter { $0.pathExtension == "jpg" }.sorted { $0.lastPathComponent < $1.lastPathComponent }
var output: [[[String: Double]]] = []
for frameFile in frameFiles {
  let faceRequest = VNDetectFaceLandmarksRequest()
  let humanRequest = VNDetectHumanRectanglesRequest()
  humanRequest.upperBodyOnly = true
  try? VNImageRequestHandler(url: frameFile, options: [:]).perform([faceRequest, humanRequest])
  var faces: [[String: Double]] = []
  for observation in faceRequest.results ?? [] {
    let box = observation.boundingBox
    var mouthOpening = 0.0
    if let lips = observation.landmarks?.innerLips?.normalizedPoints, !lips.isEmpty {
      let lipHeights = lips.map { Double($0.y) }
      mouthOpening = (lipHeights.max()! - lipHeights.min()!)
    }
    faces.append(["x": Double(box.minX), "y": Double(1 - box.maxY), "width": Double(box.width), "height": Double(box.height), "mouthOpening": mouthOpening])
  }
  for observation in humanRequest.results ?? [] where observation.confidence > 0.5 {
    let box = observation.boundingBox
    let headWidth = Double(box.width) * 0.42, headHeight = Double(box.height) * 0.36
    let headX = Double(box.midX) - headWidth / 2, headY = Double(1 - box.maxY) + Double(box.height) * 0.04
    let alreadyDetected = faces.contains { face in   // đã có mặt dò được nằm trong dáng này thì bỏ
      let centerX = face["x"]! + face["width"]! / 2, centerY = face["y"]! + face["height"]! / 2
      return centerX > Double(box.minX) && centerX < Double(box.maxX) && centerY > Double(1 - box.maxY) && centerY < Double(1 - box.minY)
    }
    if !alreadyDetected { faces.append(["x": headX, "y": headY, "width": headWidth, "height": headHeight, "mouthOpening": 0, "estimated": 1]) }
  }
  output.append(faces)
}
let data = try JSONSerialization.data(withJSONObject: output)
try data.write(to: URL(fileURLWithPath: arguments[2]))
print("\(frameFiles.count) khung")
