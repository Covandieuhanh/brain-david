import Foundation
// Giải phóng bản lưu tạm trên Mac của tệp Drive đã lên mây (tệp vẫn còn trên Drive).
// In ra một dòng "freed=<số tệp đã giải phóng> failed=<số tệp lỗi>".
var freedCount = 0, failedCount = 0
for argument in CommandLine.arguments.dropFirst() {
  let enumerator = FileManager.default.enumerator(at: URL(fileURLWithPath: argument), includingPropertiesForKeys: [.isRegularFileKey, .ubiquitousItemIsUploadedKey])
  while let fileURL = enumerator?.nextObject() as? URL {
    let values = try? fileURL.resourceValues(forKeys: [.isRegularFileKey, .ubiquitousItemIsUploadedKey])
    guard values?.isRegularFile == true, values?.ubiquitousItemIsUploaded == true else { continue }
    do { try FileManager.default.evictUbiquitousItem(at: fileURL); freedCount += 1 } catch { failedCount += 1 }
  }
}
print("freed=\(freedCount) failed=\(failedCount)")
