// Tách nền ảnh chân dung bằng bộ thị giác có sẵn của macOS (Vision), xuất PNG nền trong suốt.
// Cách dùng: swift remove-background.swift <ảnh vào> <ảnh PNG ra>
import Foundation
import Vision
import CoreImage
import AppKit

let arguments = CommandLine.arguments
guard arguments.count == 3 else {
    print("Cách dùng: swift remove-background.swift <ảnh vào> <ảnh PNG ra>")
    exit(2)
}
let inputUrl = URL(fileURLWithPath: arguments[1])
let outputUrl = URL(fileURLWithPath: arguments[2])
guard let inputImage = CIImage(contentsOf: inputUrl) else {
    print("Không đọc được ảnh vào.")
    exit(1)
}
let request = VNGenerateForegroundInstanceMaskRequest()
let handler = VNImageRequestHandler(ciImage: inputImage)
try handler.perform([request])
guard let observation = request.results?.first else {
    print("Không tìm thấy người trong ảnh.")
    exit(1)
}
let maskBuffer = try observation.generateScaledMaskForImage(forInstances: observation.allInstances, from: handler)
let maskImage = CIImage(cvPixelBuffer: maskBuffer)
let blendFilter = CIFilter(name: "CIBlendWithMask")!
blendFilter.setValue(inputImage, forKey: kCIInputImageKey)
blendFilter.setValue(CIImage.empty(), forKey: kCIInputBackgroundImageKey)
blendFilter.setValue(maskImage, forKey: kCIInputMaskImageKey)
let context = CIContext()
let colorSpace = CGColorSpace(name: CGColorSpace.sRGB)!
try context.writePNGRepresentation(of: blendFilter.outputImage!, to: outputUrl, format: .RGBA8, colorSpace: colorSpace)
print("Đã tách nền: \(outputUrl.path)")
