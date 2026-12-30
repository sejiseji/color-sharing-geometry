import Foundation
import AVFoundation
import CoreMedia
let source=URL(fileURLWithPath:CommandLine.arguments[1])
let target=URL(fileURLWithPath:CommandLine.arguments[2])
let bits=Int(CommandLine.arguments[3])!
let asset=AVURLAsset(url:source)
let track=asset.tracks(withMediaType:.video).first!
guard asset.tracks(withMediaType:.audio).isEmpty else {fatalError("This preview script is for this silent source only")}
let reader=try AVAssetReader(asset:asset)
let output=AVAssetReaderTrackOutput(track:track,outputSettings:[kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange])
reader.add(output)
let size=track.naturalSize
let writer=try AVAssetWriter(outputURL:target,fileType:.mp4)
writer.shouldOptimizeForNetworkUse=true
let input=AVAssetWriterInput(mediaType:.video,outputSettings:[AVVideoCodecKey:AVVideoCodecType.h264,AVVideoWidthKey:Int(size.width),AVVideoHeightKey:Int(size.height),AVVideoCompressionPropertiesKey:[AVVideoAverageBitRateKey:bits,AVVideoExpectedSourceFrameRateKey:30,AVVideoMaxKeyFrameIntervalKey:60,AVVideoProfileLevelKey:AVVideoProfileLevelH264HighAutoLevel]])
input.expectsMediaDataInRealTime=false
writer.add(input);guard reader.startReading(),writer.startWriting() else{fatalError("start")}
writer.startSession(atSourceTime:.zero)
var n=0
while let sample=output.copyNextSampleBuffer(){
 while !input.isReadyForMoreMediaData {if writer.status == .failed{fatalError(String(describing:writer.error))};Thread.sleep(forTimeInterval:0.001)}
 guard input.append(sample) else{fatalError(String(describing:writer.error))}
 n+=1
}
guard reader.status == .completed else{fatalError(String(describing:reader.error))}
input.markAsFinished();let sem=DispatchSemaphore(value:0);writer.finishWriting{sem.signal()};sem.wait()
guard writer.status == .completed else{fatalError(String(describing:writer.error))}
print("encoded",n,"frames",bits,"bps")
