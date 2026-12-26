import PDFKit
import AppKit
let args = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: args[1]))!
let out = args[2]
// argumentos opcionais: primeira e última página (1-based)
let ini = args.count > 3 ? Int(args[3])! - 1 : 0
let fim = args.count > 4 ? Int(args[4])! : doc.pageCount
for i in ini..<fim {
    let page = doc.page(at: i)!
    let r = page.bounds(for: .mediaBox)
    let scale: CGFloat = 1.4
    let img = NSImage(size: NSSize(width: r.width*scale, height: r.height*scale))
    img.lockFocus()
    NSColor.white.set(); NSRect(x:0,y:0,width:r.width*scale,height:r.height*scale).fill()
    let ctx = NSGraphicsContext.current!.cgContext
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    img.unlockFocus()
    let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(out)-\(i+1).png"))
}
print(doc.pageCount)
