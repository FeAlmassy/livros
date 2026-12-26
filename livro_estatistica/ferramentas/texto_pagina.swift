import PDFKit
let d = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
let p = Int(CommandLine.arguments[2])!
print(d.page(at: p - 1)!.string ?? "")
