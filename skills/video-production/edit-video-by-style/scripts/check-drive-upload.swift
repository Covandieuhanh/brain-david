import Foundation
// Đầu vào: thư mục. Đầu ra: một dòng "total=<số tệp> pending=<số tệp chưa tải lên xong> [tên vài tệp]".
let root = URL(fileURLWithPath: CommandLine.arguments[1])
var pending = 0, total = 0, sample: [String] = []
let keys: [URLResourceKey] = [.isRegularFileKey, .ubiquitousItemIsUploadedKey, .ubiquitousItemIsUploadingKey]
if let enumerator = FileManager.default.enumerator(at: root, includingPropertiesForKeys: keys) {
  for case let fileURL as URL in enumerator {
    let values = try? fileURL.resourceValues(forKeys: Set(keys))
    guard values?.isRegularFile == true else { continue }
    total += 1
    if values?.ubiquitousItemIsUploaded != true { pending += 1; if sample.count < 3 { sample.append(fileURL.lastPathComponent) } }
  }
}
print("total=\(total) pending=\(pending) \(sample)")
