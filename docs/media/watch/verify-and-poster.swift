import Foundation
import AVFoundation
import CoreMedia
import CoreGraphics
import ImageIO
let folder=URL(fileURLWithPath:CommandLine.arguments[1])
for p in CommandLine.arguments.dropFirst(2) {
 let u=URL(fileURLWithPath:p); let a=AVURLAsset(url:u)
 guard let t=a.tracks(withMediaType:.video).first else { fatalError("No video") }
 let d=t.formatDescriptions.first as! CMFormatDescription
 let c=CMFormatDescriptionGetMediaSubType(d)
 let code=String(bytes:[UInt8((c>>24)&255),UInt8((c>>16)&255),UInt8((c>>8)&255),UInt8(c&255)],encoding:.ascii)!
 let audio=a.tracks(withMediaType:.audio).count
 let reader=try AVAssetReader(asset:a)
 let output=AVAssetReaderTrackOutput(track:t,outputSettings:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange])
 guard reader.canAdd(output) else { fatalError("read track") }
 reader.add(output)
 guard reader.startReading() else { fatalError("decode start") }
 var n=0
 while let f=output.copyNextSampleBuffer() {
  guard CMSampleBufferGetImageBuffer(f) != nil else { fatalError("no decoded image") }
  n+=1
 }
 guard reader.status == .completed else { fatalError("decode failure") }
 guard t.naturalSize.width==1168 && t.naturalSize.height==540 && abs(t.nominalFrameRate-30)<0.01 && abs(a.duration.seconds-24)<0.01 && audio==0 && n==720 else { fatalError("unexpected video: \(p)") }
 print(u.lastPathComponent, t.naturalSize, t.nominalFrameRate, a.duration.seconds, code, "audio:",audio,"decoded frames:",n)
 if u.lastPathComponent.hasSuffix("-preview.mp4") {
  guard code=="avc1" else { fatalError("not AVC") }
  let generator=AVAssetImageGenerator(asset:a)
  generator.appliesPreferredTrackTransform=true
  let im=try generator.copyCGImage(at:CMTime(seconds:8,preferredTimescale:600),actualTime:nil)
  let dst=folder.appendingPathComponent(u.deletingPathExtension().lastPathComponent+".jpg")
  let enc=CGImageDestinationCreateWithURL(dst as CFURL,"public.jpeg" as CFString,1,nil)!
  CGImageDestinationAddImage(enc,im,[kCGImageDestinationLossyCompressionQuality:0.82] as CFDictionary)
  guard CGImageDestinationFinalize(enc) else { fatalError("poster write") }
 }
}
