import PDFKit
import AppKit
let d = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
for i in 0..<d.pageCount {
    guard let a = d.page(at: i)?.attributedString else { continue }
    var brancos = 0, total = 0
    a.enumerateAttribute(.foregroundColor, in: NSRange(location: 0, length: a.length)) { v, r, _ in
        let txt = (a.string as NSString).substring(with: r)
        let letras = txt.filter { $0.isLetter }.count
        total += letras
        if let c = (v as? NSColor)?.usingColorSpace(.deviceRGB), c.redComponent > 0.95, c.greenComponent > 0.95, c.blueComponent > 0.95 { brancos += letras }
    }
    if brancos > 0 { print(i + 1, brancos, total) }
}
