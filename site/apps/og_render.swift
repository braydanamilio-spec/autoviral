// Renders OG cards (1200x630 PNG) from a JSON spec with macOS CoreText, which shapes
// Arabic, Devanagari, Thai and CJK correctly (Pillow without raqm cannot).
// Called by make_og.py:  swift og_render.swift spec.json outdir
import AppKit

struct Card: Decodable { let name, kicker, title, sub, foot, badge: String; let big: String?; let rtl: Bool }
let a = CommandLine.arguments
let cards = try! JSONDecoder().decode([Card].self, from: Data(contentsOf: URL(fileURLWithPath: a[1])))
let out = a[2]
let W: CGFloat = 1200, H: CGFloat = 630
func hex(_ s: String) -> NSColor {
    var v: UInt64 = 0; Scanner(string: String(s.dropFirst())).scanHexInt64(&v)
    return NSColor(srgbRed: CGFloat((v >> 16) & 255) / 255, green: CGFloat((v >> 8) & 255) / 255, blue: CGFloat(v & 255) / 255, alpha: 1)
}
func attrs(_ size: CGFloat, _ bold: Bool, _ color: String, _ rtl: Bool) -> [NSAttributedString.Key: Any] {
    let p = NSMutableParagraphStyle()
    p.alignment = rtl ? .right : .left
    p.baseWritingDirection = rtl ? .rightToLeft : .leftToRight
    p.lineBreakMode = .byWordWrapping
    return [.font: bold ? NSFont.boldSystemFont(ofSize: size) : NSFont.systemFont(ofSize: size), .foregroundColor: hex(color), .paragraphStyle: p]
}
// Draws text in a box starting at y (top-down), at most `lines` lines; returns the height used.
func text(_ s: String, _ y: CGFloat, _ size: CGFloat, _ bold: Bool, _ color: String, _ rtl: Bool, lines: Int = 1, x: CGFloat = 64, w: CGFloat = W - 140) -> CGFloat {
    let at = NSAttributedString(string: s, attributes: attrs(size, bold, color, rtl))
    let maxH = ceil(size * 1.32) * CGFloat(lines)
    let r = at.boundingRect(with: NSSize(width: w, height: maxH), options: [.usesLineFragmentOrigin, .truncatesLastVisibleLine])
    let h = min(ceil(r.height), maxH)
    let bx = rtl ? W - x - w : x
    at.draw(with: NSRect(x: bx, y: y, width: w, height: h), options: [.usesLineFragmentOrigin, .truncatesLastVisibleLine])
    return h
}
for c in cards {
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: Int(W), pixelsHigh: Int(H), bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
    let ctx = NSGraphicsContext(bitmapImageRep: rep)!
    let flipped = NSGraphicsContext(cgContext: ctx.cgContext, flipped: true)
    flipped.cgContext.translateBy(x: 0, y: H); flipped.cgContext.scaleBy(x: 1, y: -1)
    NSGraphicsContext.current = flipped
    hex("#0a0e1a").setFill(); NSRect(x: 0, y: 0, width: W, height: H).fill()
    hex("#0e1a2c").setFill()
    for x in stride(from: CGFloat(0), to: W, by: 48) { NSRect(x: x, y: 0, width: 1, height: H).fill() }
    for y in stride(from: CGFloat(0), to: H, by: 48) { NSRect(x: 0, y: y, width: W, height: 1).fill() }
    hex("#22d3ee").setFill(); NSRect(x: c.rtl ? W - 14 : 0, y: 0, width: 14, height: H).fill()
    _ = text(c.kicker, 52, 30, true, "#22d3ee", c.rtl)
    var y: CGFloat = c.big == nil ? 120 : 110
    y += text(c.title, y, c.title.count < 40 ? 62 : 50, true, "#e8edf8", c.rtl, lines: c.big == nil ? 3 : 2) + 12
    if let b = c.big { y += text(b, y + 8, 100, true, "#facc15", c.rtl) + 20 }
    _ = text(c.sub, y + 16, 30, false, "#a3b0cb", c.rtl, lines: c.big == nil ? 3 : 2)
    // footer + badge
    let bt = NSAttributedString(string: c.badge, attributes: attrs(22, false, "#4ade80", false))
    let bw = ceil(bt.size().width) + 36
    let bx = c.rtl ? 64 : W - 64 - bw
    let path = NSBezierPath(roundedRect: NSRect(x: bx, y: H - 84, width: bw, height: 44), xRadius: 22, yRadius: 22)
    hex("#4ade80").setStroke(); path.lineWidth = 2; path.stroke()
    bt.draw(at: NSPoint(x: bx + 18, y: H - 84 + (44 - bt.size().height) / 2))
    _ = text(c.foot, H - 72, 24, false, "#7d8bab", c.rtl, x: 64, w: W - 140 - bw - 24)
    NSGraphicsContext.current = nil
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: out + "/" + c.name + ".png"))
}
print("rendered", cards.count)
