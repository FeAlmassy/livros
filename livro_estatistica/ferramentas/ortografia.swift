// Lista as palavras do texto corrido (sem código, terminais, fórmulas e comandos) que o corretor pt_BR do macOS não reconhece.
// Uso: swift ferramentas/ortografia.swift capitulos/*.tex
import AppKit
var contagem: [String: (Int, Set<String>)] = [:]
let ambientes = ["codigo", "codigopy", "codigoc", "codigotoml", "terminal", "errado", "certo", "tikzpicture", "equation", "align"]
for caminho in CommandLine.arguments.dropFirst() {
    var s = try! String(contentsOfFile: caminho, encoding: .utf8)
    for a in ambientes {
        s = s.replacingOccurrences(of: "\\\\begin\\{\(a)\\*?\\}.*?\\\\end\\{\(a)\\*?\\}", with: " ", options: [.regularExpression], range: nil)
    }
    let regras = ["(?s)\\\\\\[.*?\\\\\\]", "\\$[^$]*\\$", "%[^\n]*", "\\\\(code|capnum|label|ref|input|emph|termo|textit|includegraphics|figura|begin|end|addcontentsline|section\\*?|cite)\\{[^}]*\\}", "\\\\[a-zA-Z]+", "\\\\.", "[{}\\[\\]~]"]
    for r in regras { s = s.replacingOccurrences(of: r, with: " ", options: .regularExpression) }
    let arquivo = (caminho as NSString).lastPathComponent
    s.enumerateSubstrings(in: s.startIndex..., options: .byWords) { w, _, _, _ in
        guard let w = w, w.count > 2, w.allSatisfy({ $0.isLetter }), !w.contains(where: { $0.isUppercase }) else { return }
        var e = contagem[w] ?? (0, []); e.0 += 1; e.1.insert(arquivo); contagem[w] = e
    }
}
let sc = NSSpellChecker.shared
sc.setLanguage("pt_BR")
var desconhecidas: [(String, Int, Set<String>)] = []
for (w, (n, arqs)) in contagem {
    let r = sc.checkSpelling(of: w, startingAt: 0, language: "pt_BR", wrap: false, inSpellDocumentWithTag: 0, wordCount: nil)
    if r.location != NSNotFound {
        // também em inglês? então é termo técnico
        let en = sc.checkSpelling(of: w, startingAt: 0, language: "en", wrap: false, inSpellDocumentWithTag: 0, wordCount: nil)
        if en.location != NSNotFound { desconhecidas.append((w, n, arqs)) }
    }
}
for (w, n, arqs) in desconhecidas.sorted(by: { $0.1 < $1.1 }) {
    print("\(n)\t\(w)\t\(arqs.sorted().prefix(3).joined(separator: ","))")
}
