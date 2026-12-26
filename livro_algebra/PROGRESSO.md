# Álgebra Linear do Zero (livro_algebra/)

Pedido do autor (26/12/2026): livro de álgebra linear "bem do básico", **só contas à mão** (sem código no texto),
~150–250 páginas, **tudo demonstrado**, sem matemática avançada (o leitor não fez cálculo avançado nem análise real),
construindo os argumentos passo a passo, **muitos exemplos** e **muitas figuras desenhadas** (TikZ).
Cobrir vetores, matrizes e todas as operações com matrizes, os assuntos centrais de AL, e também pseudoinversa,
autovalores e autovetores.

## Regras
- Toda conta de exemplo e toda resposta de exercício é conferida com aritmética exata (frações) em
  `conferencia/capNN.py` (`python3 conferencia/capNN.py` deve imprimir só "OK"). O código não aparece no livro.
- Demonstrações só com álgebra do ensino médio, indução e somatórios (revisados no apêndice). Quando um fato
  precisa de algo além disso (teorema fundamental da álgebra), ele é enunciado, explicado e marcado como não demonstrado.
- Ambientes: definicao, teorema, proposicao, exemplo (numeração comum por capítulo), demonstracao, \solucao,
  caixas porque/atencao/nota/resumo. Vetores em negrito: \vet{v}. Figuras: estilos vetor, eixo, grade, \plano.
- Respostas dos exercícios no apêndice B.

## Como compilar
    cd livro_algebra && tectonic -X compile livro.tex
Conferir páginas: `swift ferramentas/renderizar_paginas.swift livro.pdf prefixo ini fim` (olhar as figuras!).

## Plano (17 capítulos + 2 apêndices)
- Parte I Vetores: 1 Vetores · 2 Produto escalar, comprimento e ângulo (produto vetorial, retas e planos)
- Parte II Matrizes e sistemas: 3 Sistemas lineares e eliminação · 4 Matrizes e todas as operações (soma, escalar,
  produto, transposta, traço, potências, blocos, Hadamard, Kronecker, matrizes especiais) · 5 Inversa, matrizes
  elementares e LU · 6 Determinantes
- Parte III Espaços vetoriais: 7 Espaços e subespaços · 8 Independência, base e dimensão · 9 Posto e os quatro
  subespaços · 10 Transformações lineares (matriz de uma transformação, mudança de base)
- Parte IV Ortogonalidade: 11 Projeções, Gram–Schmidt e QR · 12 Mínimos quadrados
- Parte V Autovalores: 13 Autovalores e autovetores · 14 Diagonalização e aplicações · 15 Matrizes simétricas e formas quadráticas
- Parte VI Decomposições: 16 SVD · 17 Pseudoinversa
- Apêndices: A Ferramentas (somatório, indução, números complexos, polinômios) · B Respostas dos exercícios

## Estado
- [x] estrutura, cap. 0 (como ler), 1 (vetores), 2 (produto escalar), apêndice B parcial: 32 páginas (26/12/2026);
      conferencia/cap01.py e cap02.py OK; figuras revisadas renderizando as páginas.
- [x] estilo aprovado pelo autor ("perfeito pode continuar").
- [x] cap. 3 (sistemas) e 4 (matrizes e operações): conferencia/cap03.py e cap04.py OK, figuras revisadas.
- [x] cap. 5 (inversa, elementares, LU, PA=LU): conferencia/cap05.py OK. Ambiente `corolario` criado em estilo.tex.
- [x] cap. 6 (determinantes: permutações/inversões, Leibniz, propriedades D1–D7, produto, Laplace, volume, adjunta, Cramer, Vandermonde no exercício 6.7): conferencia/cap06.py OK.
- [x] cap. 7 (espaços, subespaços, ger, C(A) e Nuc A, soluções especiais, interseção/soma): cap07.py OK. Notação: $\mathcal{C}(A)$ (\col é vetor coluna!).
- [x] cap. 8 (independência, lema da troca via teo:mais-incognitas, base, dimensão, coordenadas, completar/reduzir, bases de C(A) e Nuc A): cap08.py OK.
- [x] cap. 9 (posto, quatro subespaços, ortogonalidade dos pares, A=CR, quatro casos, posto do produto): cap09.py OK.
- [x] cap. 10 (linear, matriz canônica, rotação/projeção/reflexão, soma de ângulos, núcleo-imagem, matriz numa base, mudança de base, semelhantes): cap10.py OK.
- [x] cap. 11 (ortonormais, Q, complemento ortogonal, projeção/equações normais, Gram–Schmidt, QR): cap11.py OK.
- [x] cap. 12 (equações normais sem cálculo, reta, erros somam zero, tempos centrados, parábola exata, QR, colunas dependentes): cap12.py OK.
- [x] cap. 13 (autovalores, polinômio car. com coef. via Leibniz, complexos, TFA único não demonstrado, traço/det, funções de A, distintos⇒indep.): cap13.py OK.
- [x] cap. 14 (XΛX⁻¹, potências, Binet, Markov, geo≤alg via Laplace, critério): cap14.py OK.
- [x] cap. 15 (autovalores reais via conjugado, espectral por indução, soma de projeções, formas quadráticas/cônicas, positiva definida, Rayleigh): cap15.py OK.
- [x] cap. 16 (SVD via AᵀA, exemplos 2×2 e 2×3, girar-esticar-girar, quatro subespaços, norma=σ1, Eckart–Young demonstrado): cap16.py OK.
- [x] cap. 17 (A⁺ por SVD, projeções AA⁺/A⁺A, menor norma, posto cheio, Penrose com unicidade, instabilidade, fechamento): cap17.py OK.
- [x] apêndice A (somatório, indução, complexos, polinômios): conferido.
- ESTADO (2026-12-26): LIVRO COMPLETO, caps. 0–17 + apêndices A e B, 176 páginas; teorema fundamental da álgebra DEMONSTRADO na seção A.5 (completude dos reais como axioma, mínimo de |p| por quadrados encaixados, lema de d'Alembert) — agora nada fica sem prova; 17 scripts de conferência OK; compila sem erro/undefined/overfull; todas as figuras renderizadas e inspecionadas.
- NOTA: não existe cor `cinza` (use `gray`, redefinida no tema escuro). `cm={...}` do TikZ não aceita macro vinda de \foreach: use \newcommand com argumentos. apêndice A (somatório, indução, complexos) ainda não escrito.
- IMPORTANTE numeração: as caixas usam o contador LaTeX `enunciado` com `code={\refstepcounter{enunciado}}`.
  NÃO usar `auto counter`/`use counter from` do tcolorbox nem `before=`: os \label pegavam o número anterior.
- Cuidado com substituições em massa (python replace) no .tex: conferir que não atingiram o texto corrido.
- Rótulos dos capítulos futuros (\capnum) já têm número planejado em estilo.tex.
