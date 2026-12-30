# Web video previews / 動画プレビュー
Original source: public [fixed revision](https://github.com/sejiseji/color-sharing-geometry/tree/b334e23ebb13dddb7d6d185c1673a60816d0a026) of the original game prototype, at the existing example media paths. The originals remain unchanged. These are re-encoded previews, not new experiments or altered gameplay footage.

公開済み原版の軽量プレビューのみで、新規の研究結果・映像素材は含みません。原版と同じ1168×540、30fps、24秒、720フレーム、無音です。MacのAVFoundationでH.264・平均900kbps指定・fast-startで書き出し、全4動画の全フレームを復号しました。

| Source basename | Original bytes | Preview bytes | Reduction | Original SHA-256 | Preview SHA-256 |
| --- | ---: | ---: | ---: | --- | --- |
| coast-normal.mp4 | 12,652,001 | 2,777,948 | 78.0% | 595c9075c91234759c0b2fb829da01f14896ce1c7e5ed3a1681562ca563ebfd9 | 9aa3d4bf17751a73e569f1eb0288033857ac651582311f76c6f72c8bb5915fc3 |
| coast-horizon.mp4 | 12,543,876 | 2,730,922 | 78.2% | 61680bf97847231871d18c07a34e5179c84ab1e50839f09d49d36163733ca472 | 6592effb96608a3af8a82b1bd8e1a052785a6cd2d2f47a80fd02ad63605cb6b7 |

## Reproduce

Run from the repository root on macOS. Use a fresh output directory; the writer refuses existing files. Actual encoded bitrate and file hashes can vary by OS/encoder version.

```sh
mkdir -p /tmp/csg-watch-reproduce
swiftc docs/media/watch/encode-light.swift -o /tmp/csg-watch-reproduce/encode
for k in normal horizon; do
  /tmp/csg-watch-reproduce/encode "examples/kamito-weather/media/coast-$k.mp4" "/tmp/csg-watch-reproduce/coast-$k-preview.mp4" 900000
done
swift docs/media/watch/verify-and-poster.swift /tmp/csg-watch-reproduce \
  examples/kamito-weather/media/coast-normal.mp4 \
  examples/kamito-weather/media/coast-horizon.mp4 \
  /tmp/csg-watch-reproduce/coast-normal-preview.mp4 \
  /tmp/csg-watch-reproduce/coast-horizon-preview.mp4
```

AVAssetReader decoded exactly 720 frames from each source and preview. All four were AVC1, 1168×540, 30 fps, 24 s, zero audio tracks. Each preview has a top-level `moov` before `mdat` (fast-start). JPEG posters are decoded from eight seconds into each preview. Existing source, images and licensing policy are unchanged.
