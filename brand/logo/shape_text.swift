// CoreText text rasteriser (Pillow here has no raqm, so Devanagari/Japanese would not shape).
// stdin: one "size<TAB>fontName<TAB>pngPath<TAB>text" per line; stdout: "x0 y0 x1 y1 advance" in PIL coords (y from ascender top).
import Foundation
import CoreText
import CoreGraphics
import ImageIO

while let line = readLine() {
    let p = line.components(separatedBy: "\t")
    let font = CTFontCreateWithName(p[1] as CFString, CGFloat(Double(p[0])!), nil)
    let attr = NSAttributedString(string: p[3], attributes: [
        NSAttributedString.Key(kCTFontAttributeName as String): font,
        NSAttributedString.Key(kCTForegroundColorFromContextAttributeName as String): true])
    let ct = CTLineCreateWithAttributedString(attr)
    var asc: CGFloat = 0, desc: CGFloat = 0, lead: CGFloat = 0
    let adv = CGFloat(CTLineGetTypographicBounds(ct, &asc, &desc, &lead))
    let ink = CTLineGetBoundsWithOptions(ct, .useGlyphPathBounds)
    let x0 = floor(ink.minX), x1 = ceil(ink.maxX), y0 = floor(asc - ink.maxY), y1 = ceil(asc - ink.minY)
    let w = max(1, Int(x1 - x0)), h = max(1, Int(y1 - y0))
    let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
    ctx.textPosition = CGPoint(x: -x0, y: CGFloat(h) - (asc - y0))
    CTLineDraw(ct, ctx)
    let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: p[2]) as CFURL, "public.png" as CFString, 1, nil)!
    CGImageDestinationAddImage(dst, ctx.makeImage()!, nil)
    CGImageDestinationFinalize(dst)
    print("\(Int(x0)) \(Int(y0)) \(Int(x1)) \(Int(y1)) \(adv)")
    fflush(stdout)
}
