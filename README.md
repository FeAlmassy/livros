# Livros

PDFs e fontes LaTeX dos livros da pasta `modelagens/`, no estado de 26/12/2026.

| Pasta | Livro | PDFs |
|---|---|---|
| `livro_rust/` | **Computação Científica do Zero** — da linguagem à rede neural: modelagem, alto desempenho e dados, em Rust (95 capítulos em 7 partes, 2 apêndices, 1059 páginas; completo) | `livro.pdf` |
| `livro_algebra/` | **Álgebra Linear do Zero** — vetores, matrizes, sistemas, espaços vetoriais, ortogonalidade, autovalores, SVD e pseudoinversa; só contas à mão, tudo demonstrado (18 capítulos, 2 apêndices, 176 páginas; completo) | `livro.pdf` |
| `livro_cuda/` | **CUDA** — a linguagem e como usá-la (complemento) | `livro_cuda.pdf`, `livro_cuda_escuro.pdf` |
| `livro_terminal/` | **O terminal** — Linux e macOS: história, comandos e como trabalhar com eles (complemento) | `livro_terminal.pdf`, `livro_terminal_escuro.pdf` |
| `livro_c_cpp_cuda/` | Livro de C, C++ e CUDA | `livro.pdf`, `livro_escuro.pdf` |
| `livro_rust_anthropic/` | Versão anterior de um livro de Rust | `livro.pdf`, `sumario.pdf` |
| `livro_rust_estetica/` | Testes de estética (prévias) | vários |

Os arquivos `*_escuro.pdf` são as versões com fundo escuro, para ler à noite.

## Compilar

Com o [tectonic](https://tectonic-typesetting.github.io/) (XeLaTeX), dentro da pasta de cada livro:

```sh
tectonic -X compile livro.tex          # ou livro_cuda.tex, livro_terminal.tex
tectonic -X compile livro_escuro.tex   # versão escura
```

As figuras (`figuras/`) e as transcrições de terminal do livreto do terminal (`livro_terminal/blocos/`) estão incluídas,
para que as fontes compilem sozinhas. O código dos exemplos (as pastas `codigo/`) não está neste repositório. No livro de álgebra, `conferencia/capNN.py`
confere com frações exatas todas as contas dos exemplos e das respostas (`python3 conferencia/cap01.py` imprime OK).
