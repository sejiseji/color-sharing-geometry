import AppKit
import Foundation

let args = CommandLine.arguments
guard args.count == 3 else { fatalError("usage: swift generate.swift <repository root> <output directory>") }
let repo = URL(fileURLWithPath: args[1])
let output = URL(fileURLWithPath: args[2])
let W = 1200
var H = 1400
let ink = color("233A32"), muted = color("526357"), forest = color("315F46"), ochre = color("946333"), blue = color("3C6370")
let paper = color("F7F5EE"), card = color("FFFEFA"), border = color("D7DCD2"), graybg = color("ECEFE9"), soilbg = color("F2EAE0"), bluebg = color("E6EEF0")
func color(_ hex:String)->NSColor {
    let v=Int(hex,radix:16)!
    return NSColor(srgbRed:CGFloat((v>>16)&255)/255,green:CGFloat((v>>8)&255)/255,blue:CGFloat(v&255)/255,alpha:1)
}
func r(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat)->NSRect { NSRect(x:x,y:CGFloat(H)-y-h,width:w,height:h) }
func p(_ x:CGFloat,_ y:CGFloat)->NSPoint { NSPoint(x:x,y:CGFloat(H)-y) }
func fill(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ c:NSColor,rad:CGFloat=0) {
    c.setFill(); NSBezierPath(roundedRect:r(x,y,w,h),xRadius:rad,yRadius:rad).fill()
}
func box(_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,_ bg:NSColor=card,stroke:NSColor=border,rad:CGFloat=18,dashed:Bool=false) {
    let path=NSBezierPath(roundedRect:r(x,y,w,h),xRadius:rad,yRadius:rad); bg.setFill();path.fill(); stroke.setStroke();path.lineWidth=2
    if dashed { path.setLineDash([10,9],count:2,phase:0) }; path.stroke()
}
func line(_ a:CGPoint,_ b:CGPoint,_ c:NSColor,width:CGFloat=3,dashed:Bool=false) {
    let z=NSBezierPath(); z.move(to:p(a.x,a.y));z.line(to:p(b.x,b.y));z.lineWidth=width;z.lineCapStyle = .round
    if dashed { z.setLineDash([9,9],count:2,phase:0) };c.setStroke();z.stroke()
}
func arrow(_ x1:CGFloat,_ y1:CGFloat,_ x2:CGFloat,_ y2:CGFloat,_ c:NSColor=forest, width:CGFloat=4) {
    line(CGPoint(x:x1,y:y1),CGPoint(x:x2,y:y2),c,width:width)
    let a=atan2(y2-y1,x2-x1); let u:CGFloat=15
    line(CGPoint(x:x2,y:y2),CGPoint(x:x2-u*cos(a-0.55),y:y2-u*sin(a-0.55)),c,width:width)
    line(CGPoint(x:x2,y:y2),CGPoint(x:x2-u*cos(a+0.55),y:y2-u*sin(a+0.55)),c,width:width)
}
func dot(_ x:CGFloat,_ y:CGFloat,_ radius:CGFloat,_ c:NSColor) { c.setFill(); NSBezierPath(ovalIn:r(x-radius,y-radius,radius*2,radius*2)).fill() }
func label(_ s:String,_ x:CGFloat,_ y:CGFloat,_ maxW:CGFloat,_ size:CGFloat,_ c:NSColor=ink,_ weight:NSFont.Weight = .regular,_ align:NSTextAlignment = .left) {
    var fs=size
    var attrs:[NSAttributedString.Key:Any] = [:]
    var sz=NSSize.zero
    repeat {
        attrs=[.font:NSFont.systemFont(ofSize:fs,weight:weight),.foregroundColor:c]
        sz=(s as NSString).size(withAttributes:attrs)
        if sz.width <= maxW+0.001 { break }
        fs-=1
    } while fs >= 24
    if sz.width>maxW+0.1 || fs < 24 { fatalError("label overflow: \(s) width=\(sz.width), target=\(maxW)") }
    if fs < size { print("fit \(Int(size))→\(Int(fs)): \(s)") }
    let xx = align == .center ? x+(maxW-sz.width)/2 : align == .right ? x+maxW-sz.width : x
    (s as NSString).draw(at: NSPoint(x:xx,y:CGFloat(H)-y-sz.height), withAttributes:attrs)
}
func lines(_ ss:[String],_ x:CGFloat,_ y:CGFloat,_ maxW:CGFloat,_ size:CGFloat,_ c:NSColor=muted,_ step:CGFloat=46,_ weight:NSFont.Weight = .regular) {
    for (i,s) in ss.enumerated(){label(s,x,y+CGFloat(i)*step,maxW,size,c,weight)}
}
func image(_ path:String,_ x:CGFloat,_ y:CGFloat,_ w:CGFloat,_ h:CGFloat,rad:CGFloat=12) {
    let url=repo.appendingPathComponent(path)
    guard let im=NSImage(contentsOf:url) else { fatalError("Missing source: \(path)") }
    NSGraphicsContext.saveGraphicsState()
    NSBezierPath(roundedRect:r(x,y,w,h),xRadius:rad,yRadius:rad).addClip()
    let ratio=min(w/im.size.width,h/im.size.height)
    let dw=im.size.width*ratio, dh=im.size.height*ratio
    im.draw(in:r(x+(w-dw)/2,y+(h-dh)/2,dw,dh),from:.zero,operation:.sourceOver,fraction:1,respectFlipped:false,hints:[.interpolation:NSImageInterpolation.high])
    NSGraphicsContext.restoreGraphicsState()
}
func head(_ title:String,_ subtitle:String,_ section:String) {
    label("CSG   v0.2-R + v0.3-C6   /   \(section)",56,34,1088,33,forest,.semibold)
    label(title,56,83,1088,57,ink,.bold)
    label(subtitle,56,155,1088,35,muted)
    line(CGPoint(x:56,y:214),CGPoint(x:1144,y:214),border,width:2)
}
func footer(_ s:String,_ y:CGFloat) { label(s,56,y,1088,30,muted) }
func render(_ name:String,_ height:Int,_ draw:()->Void) {
    H=height
    guard let bmp=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:W,pixelsHigh:H,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:W*4,bitsPerPixel:32) else {fatalError("bitmap")}
    guard let ctx=NSGraphicsContext(bitmapImageRep:bmp) else{fatalError("context")}
    NSGraphicsContext.saveGraphicsState();NSGraphicsContext.current=ctx
    ctx.imageInterpolation = .high
    fill(0,0,CGFloat(W),CGFloat(H),paper)
    draw()
    ctx.flushGraphics();NSGraphicsContext.restoreGraphicsState()
    try! bmp.representation(using:.png,properties:[:])!.write(to:output.appendingPathComponent(name+".png"))
}
let sand=color("C5AB77"), sea=color("4388A8"), foam=color("CCD9DE")
let duskSand=color("746C74"), duskSea=color("3C567D"), duskFoam=color("8B92BA")
for ja in [true,false] {
 let lang=ja ? "ja":"en"
 func t(_ j:String,_ e:String)->String { ja ? j:e }
 render("01-shared-state-\(lang)",1600) {
  head(t("同じ状態から、異なる色へ","One state, different colors"),t("表示色ではなく、色の生成情報を共有する","Share the information that generates colors"),t("基礎","FOUNDATION"))
  box(56,247,1088,135,graybg)
  label(t("共通状態 z = 昼 ／ 夕","Shared state z = day / dusk"),78,266,1044,46,forest,.bold,.center)
  label(t("2状態の因子 = 1 bit の識別容量","A factor with two states has 1 bit of distinguishing capacity"),78,327,1044,32,muted,.regular,.center)
  let names=[t("海","Sea"),t("砂","Sand"),t("泡","Foam")]
  for i in 0..<3 {
   let x=56+CGFloat(i)*370
   arrow(600,382,x+174,477,forest,width:3)
   box(x,484,348,110,card)
   label(names[i]+"  f"+["₁","₂","₃"][i],x+16,501,316,42,ink,.semibold,.center)
   label(t("材質別の色写像","Material-specific map"),x+10,554,328,29,muted,.regular,.center)
   arrow(x+174,596,x+174,640)
   box(x,646,348,154,card)
   fill(x+21,663,149,80,[sea,sand,foam][i],rad:10)
   fill(x+178,663,149,80,[duskSea,duskSand,duskFoam][i],rad:10)
   label(t("昼","Day"),x+21,751,149,30,ink,.medium,.center)
   label(t("夕","Dusk"),x+178,751,149,30,ink,.medium,.center)
  }
  label(t("概念図：色見本は説明用。実ゲームの色測定値ではない。","Diagram: illustrative swatches, not measured game colors."),56,823,1088,30,muted)
  label(t("実装例：港町の海岸","Example: harbor-town coast"),56,888,1088,44,forest,.bold)
  image("examples/kamito-weather/media/wet-sand-after.png",56,955,1088,485)
  label(t("Godot実画面：日没後の濡れた砂（修正後）","Actual Godot frame: wet sand after sunset (corrected)"),56,1450,1088,33,ink,.medium)
  lines([t("共通入力：雲量・太陽高度。砂、浅瀬、沖、泡、空などが個別応答。","Inputs: cloud cover and sun elevation; sand, sea, foam and sky respond separately."),
         t("実装例は幾何費用の最適化を実行していない。","The example does not optimize the geometric cost.")],56,1496,1088,30,muted,40)
 }
 render("02-definition-map-\(lang)",1950) {
  head(t("定義体系の見取り図","Map of definitions"),t("統合基礎体系 v0.2-R と複素因子拡張 v0.3-C1–C6","Consolidated foundation v0.2-R and complex extension v0.3-C1–C6"),t("系統図","DEFINITIONS"))
  box(56,246,1088,132,graybg)
  label(t("有限の地点・因子・支持・局所色写像","Finite sites · factors · support · local color maps"),76,264,1048,42,forest,.bold,.center)
  label("Ω = ∏ Lₑ     Cₓ = fₓ(zₓ)     G = Σ W(Sₑ) log₂ qₑ",76,319,1048,37,ink,.medium,.center)
  arrow(600,381,600,426)
  let f:[(String,String,String,String)]=[
   ("F / F3D",t("幾何幅・費用","Geometry & cost"),t("平均幅、等長埋込み不変性","Mean width; embedding invariance"),t("宣言した共有構成の比較","Compare declared sharing structures")),
   ("FR",t("応答縮約","Response reduction"),t("実効支持・応答同値","Effective support; response classes"),t("固定因子分解内の厳密保存","Exact within fixed factorization")),
   ("FO1 / FO2 / FP / FL",t("構造演算","Structural operations"),t("独立・同期・制限・部分同期","Independent/sync/restrict/partial sync"),t("分布・応答・構成を区別","Distinguish distribution, response, structure")),
   ("FA / FOPT / FE / FE1",t("近似・最適化・実証","Approximation & evaluation"),t("距離・誤差・限定最適化","Distance, bounds, restricted optimization"),t("反射率からの照明比較","Illuminant calculations from reflectance"))
  ]
  for(i,a) in f.enumerated() {
   let x=56+CGFloat(i%2)*558, y=430+CGFloat(i/2)*235
   box(x,y,530,215,card)
   label(a.0,x+20,y+14,490,30,forest,.semibold)
   label(a.1,x+20,y+53,490,41,ink,.bold)
   label(a.2,x+20,y+112,490,30,muted)
   label(a.3,x+20,y+156,490,28,muted)
  }
  arrow(600,883,600,935)
  fill(56,940,1088,72,bluebg,rad:12)
  label(t("v0.3-C1–C6：有限の複素因子（潜在座標）","v0.3-C1–C6: finite complex factors (latent coordinates)"),71,954,1058,38,blue,.bold,.center)
  let c=[
   (t("C1 有限複素状態","C1 Finite complex state"),t("旧体系を回収","Recovers the previous model")),
   (t("C2 位相と強度復号","C2 Phase and intensity decoding"),t("内点の追加","Interior points")),
   (t("C3 合成演算","C3 Composition"),t("三参照復元","Three-reference reconstruction")),
   (t("C4 有限位相","C4 Finite phase"),t("量子化誤差上界","Quantization error bound")),
   (t("C5 複数位相因子","C5 Multiple phase factors"),t("有限最適化","Finite optimization")),
   (t("C6 実数ペア比較","C6 Real-pair comparison"),t("可逆表現・費用一致","Equivalent representation & cost"))
  ]
  for(i,a) in c.enumerated() {
   let y=1040+CGFloat(i)*118
   box(56,y,1088,101,card)
   label(a.0,78,y+12,500,37,blue,.semibold)
   label(a.1,590,y+22,530,33,muted)
   if i<5 { arrow(600,y+102,600,y+116,blue,width:3) }
  }
  lines([t("複素座標は新しい標準表色系でも、物理的な波や確率振幅でもない。","Complex coordinates are not a standard color space, physical waves or amplitudes."),
         t("定義の関係を整理した概念図。査読・形式証明の範囲は本文を参照。","Conceptual index; see the specification for review and formal proof scope.")],56,1779,1088,30,muted,44)
 }
 render("03-evidence-limits-\(lang)",1950) {
  head(t("費用が表すもの・表さないもの","What the cost measures"),t("有限モデルの例・比較・反例","Finite-model examples, comparisons and counterexamples"),t("検証","EVIDENCE"))
  label(t("幾何費用は距離×bit。実行時間や保存容量ではない。","Geometric cost is distance × bit, not time or storage."),56,246,1088,38,forest,.bold)
  box(56,310,1088,420,card)
  label(t("同じ結合出力、異なる共有構成（概念図）","Same joint output, different factorization (diagram)"),78,326,1040,36,ink,.semibold,.center)
  for i in 0..<2 {
   let x=CGFloat(i)*550+56
   let a=CGPoint(x:x+135,y:605), b=CGPoint(x:x+285,y:605), c=CGPoint(x:x+135,y:405)
   if i==0 {line(a,c,forest,width:7);line(b,c,blue,width:7)}
   else {line(a,b,ochre,width:5);line(a,c,ochre,width:5);line(b,c,ochre,width:5)}
   for (k,p) in [a,b,c].enumerated(){dot(p.x,p.y,14,ink);label(["a","b","c"][k],p.x+18,p.y-20,35,28,ink,.bold)}
   if i == 0 {
     label("u · 1 bit",x+8,498,125,29,forest,.medium)
     label("v · 1 bit",x+222,466,170,29,blue,.medium)
   } else {
     label("(u, v) · 2 bit",x+296,438,190,29,ochre,.medium)
   }
   label(i==0 ? "G = 4 + 5 = 9":"G = 6 × 2 = 12",x+20,650,500,39,i==0 ? forest:ochre,.bold,.center)
  }
  label(t("3–4–5三角形、出力 (u, v, u XOR v)。9が全分解の最小値とは限らない。","3–4–5 triangle; output (u, v, u XOR v). Nine is not proven globally minimal."),56,744,1088,29,muted)
  label(t("反射率からの照明計算：36ケース","Illuminant calculations from reflectance: 36 cases"),56,815,1088,39,forest,.bold)
  box(56,877,1088,372,card)
  fill(83,925,280,70,forest,rad:8)
  fill(365,925,729,70,color("D9DEDA"),rad:8)
  label("10 / 36",90,939,260,40,.white,.bold,.center)
  label("26 / 36",370,939,716,40,ink,.bold,.center)
  label(t("宣言費用が減少","Lower declared cost"),83,1010,280,29,forest,.medium,.center)
  label(t("費用は同じ","Same cost"),365,1010,729,29,muted,.medium,.center)
  lines([t("減少した10例はすべて平均色差が悪化。","All 10 lower-cost cases worsened mean color difference."),
         t("厳しい上限 ΔE76 ≤ 3 の16例では削減なし。","No reduction in 16 cases with ΔE76 ≤ 3."),
         t("幾何なしの固定色除外＋コードブックと36/36一致。","All 36 selections match fixed-site removal + codebook control.")],85,1070,1030,34,ink,48)
  label(t("複素形式と実数2成分：同じモデルを比較","Complex notation versus real pairs: same model"),56,1310,1088,39,blue,.bold)
  box(56,1375,1088,388,bluebg)
  label("6,144",80,1396,480,64,blue,.bold,.center)
  label(t("色チャンネル比較","Channel computations"),80,1479,480,35,ink,.semibold,.center)
  label("< 10⁻¹²",640,1396,480,64,blue,.bold,.center)
  label(t("差は丸めの範囲","Rounding-level difference"),640,1479,480,35,ink,.semibold,.center)
  line(CGPoint(x:80,y:1545),CGPoint(x:1120,y:1545),border,width:2)
  lines([t("宣言費用は双方 64 距離単位×bit。複素化だけでは優位なし。","Both cost 64 distance units × bit; complex notation alone adds no advantage."),
         t("個別強度のみの模型は相対位相を失い、最大差 0.64。","An intensity-only model loses relative phase; maximum difference is 0.64."),
         t("これは弱い復号方式の反例で、実数ペアの限界ではない。","This is a counterexample to weaker decoding, not to real pairs.")],78,1570,1044,31,ink,48)
  lines([t("新規性・色調和・一般高速化・実物理の優位は未確立。","Novelty, color harmony, general speedups and physical superiority are unestablished."),
         t("36ケースは独立した36標本ではない。測定条件と数値刻みに依存。","The 36 cases are not independent samples; results depend on data and integration grid.")],56,1800,1088,30,muted,44)
 }
}
