import Foundation
import AVFoundation
import CoreGraphics
import ImageIO
let args=CommandLine.arguments
guard args.count == 3 else {fatalError("usage: swift generate-loop.swift original-video.mp4 output.gif")}
let asset=AVURLAsset(url:URL(fileURLWithPath:args[1]))
let target=URL(fileURLWithPath:args[2])
let g=AVAssetImageGenerator(asset:asset)
g.appliesPreferredTrackTransform=true
g.requestedTimeToleranceBefore = .zero
g.requestedTimeToleranceAfter = .zero
g.maximumSize=CGSize(width:560,height:259)
let start=13.0, fps=6, count=24
guard let d=CGImageDestinationCreateWithURL(target as CFURL,"com.compuserve.gif" as CFString,count,nil) else {fatalError("GIF output")}
CGImageDestinationSetProperties(d,[kCGImagePropertyGIFDictionary:[kCGImagePropertyGIFLoopCount:0]] as CFDictionary)
let props=[kCGImagePropertyGIFDictionary:[kCGImagePropertyGIFDelayTime:1.0/Double(fps),kCGImagePropertyGIFUnclampedDelayTime:1.0/Double(fps)]] as CFDictionary
for i in 0..<count {
 let f=try g.copyCGImage(at:CMTime(seconds:start+Double(i)/Double(fps),preferredTimescale:600),actualTime:nil)
 CGImageDestinationAddImage(d,f,props)
}
guard CGImageDestinationFinalize(d) else {fatalError("GIF finalization")}
print("GIF",count,"frames",fps,"fps, 13–17 s, looping")
