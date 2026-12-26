# Probabilidade e Estatística do Zero — progresso

## Pedido do usuário (26/12/2026)
- Nunca viu probabilidade/estatística (nem no ensino médio): começar pelos princípios e aprofundar.
- Usar livros-guia como base do roteiro; foco nos conceitos de ciência de dados.
- Explicações com desenhos, diagramas e figuras onde couber.
- Quando couber, código Python (bibliotecas principais: numpy, pandas, scipy, statsmodels, scikit-learn, matplotlib/seaborn)
  e Rust lado a lado, para comparar.
- Respostas do questionário: **já sabe cálculo** (usar derivada/integral livremente); **~300–450 páginas**;
  **mais intuição, menos prova** (demonstrar só o que for curto e esclarecedor; o resto por simulação).

## Livros-guia (roteiro e escopo; não copiar texto)
- Bussab & Morettin, *Estatística Básica* (descritiva, probabilidade, inferência; referência brasileira).
- Blitzstein & Hwang, *Introduction to Probability* (probabilidade com histórias e simulação).
- Wasserman, *All of Statistics* (inferência, bootstrap, verossimilhança: visão de ciência de dados).
- Bruce, Bruce & Gedeck, *Practical Statistics for Data Scientists* (o que o cientista de dados usa).
- Downey, *Think Stats* (estatística computacional, com Python).
- James, Witten, Hastie & Tibshirani, *An Introduction to Statistical Learning* (regressão, classificação, validação).

## Regras
- Todo código no livro é lido de arquivo (`\py{nome}`, `\rs{nome}`, `\comparar{py}{rs}`) e toda saída vem de
  `codigo/saida/<nome>.txt`, gravada por `bash ferramentas/rodar.sh` (nada digitado à mão).
- Python: `.venv/` (numpy 2.5.5, scipy 1.18.1, pandas 3.1.2, matplotlib 3.11.2, seaborn 0.13.2, statsmodels 0.15.0,
  scikit-learn 1.10.0). Rust: `codigo/rust` (rand 0.9, rand_distr 0.5, statrs 0.18), um binário por exemplo.
- Dados: só conjuntos que vêm embutidos nas bibliotecas (sem download) ou simulados com semente fixa, sempre dito no texto.
  Os CSVs que o Rust lê são gravados pelo Python em `codigo/dados/`.
- Gráficos: pgfplots (estilo `livro`) lendo CSVs de `figuras/dados/`, gerados pelos scripts; diagramas em TikZ.
- Números citados no texto devem sair das saídas. Contas à mão conferidas em `conferencia/`.
- Depois de cada capítulo: rodar, compilar, `grep -iE "error|undefined|Overfull"`, renderizar as páginas com figura e olhar.
- Cores: acento, azul, verde, vermelho, amarelo, gray (não existe `cinza`).

## Plano (22 capítulos + apêndices)
Parte I — Dados: 0 como ler; 1 dados, variáveis e amostras; 2 resumos (centro, dispersão, quantis); 3 gráficos;
4 duas variáveis (covariância, correlação, tabelas, Simpson).
Parte II — Probabilidade: 5 probabilidade e contagem; 6 condicional, independência, Bayes; 7 discretas;
8 contínuas; 9 conjuntas (inclui normal multivariada); 10 LGN e TCL; 11 simulação e Monte Carlo.
Parte III — Inferência: 12 estimadores e distribuições amostrais; 13 máxima verossimilhança; 14 intervalos
(inclui bootstrap); 15 testes de hipótese; 16 testes A/B, permutação, comparações múltiplas; 17 inferência bayesiana.
Parte IV — Modelos: 18 regressão simples; 19 regressão múltipla; 20 logística e classificação;
21 validação, sobreajuste, regularização; 22 armadilhas e projeto completo.
Apêndices: A Python e Rust (instalação, bibliotecas); B respostas.

## Estado
- [x] infraestrutura: estilo.tex (base da álgebra + listagens do livro de Rust), `\py`, `\rs`, `\comparar` (código
  empilhado em largura total, saídas lado a lado) e `\compararlado` (tudo lado a lado, só com linhas ≤ 46 caracteres);
  ferramentas/rodar.sh (roda preparar/dados.py, preparar/figuras.py, todo Python, cargo build, todo Rust; avisa linha longa).
- [x] caps. 0–2 escritos, 29 páginas, figuras olhadas; enviados para aprovação de estilo em 26/12/2026.
  conferencia/cap02.py OK (contas à mão dos caps. 1 e 2).
- Pendente nos caps. 1–2: respostas dos exercícios (apêndice B) e apêndice A (instalação, `ler_csv`), citados no texto.
- Armadilhas: `\foreach` dentro de `axis` não funciona com coordenadas (usar `\pgfplotsinvokeforeach`); histograma
  `ybar interval` precisa de uma linha final (fim da última classe) e `x tick label as interval=false`; saídas Python e
  Rust têm nomes `<nome>.py.txt` / `<nome>.rs.txt`; numeros de sorteio diferem entre numpy e rand (explicar no texto).

## Atualização (2026-12-26)
- Caps. 3 (gráficos) e 4 (duas variáveis) escritos, rodados e conferidos visualmente. Parte I completa (57 págs.).
- conferencia/cap04.py imprime OK.
- _estilo.py agora usa locale pt_BR (vírgula nos eixos). Rótulos de heatmap: passar strings com vírgula (annot=..., fmt="").
- Galeria de correlações: dados em figuras/dados/cap04_p*.csv, gerados por preparar/figuras.py (semente 10).
- Próximo: cap. 5 (probabilidade), início da Parte II. Lembrar de inserir \part{Probabilidade} em livro.tex.
- Caps. 5 (probabilidade) e 6 (condicional/Bayes) escritos, rodados, conferidos (conferencia/cap05.py, cap06.py OK). \part{Probabilidade} inserido.
- Próximo: cap. 7 (variáveis aleatórias discretas).
- Cap. 7 (discretas) pronto; conferencia/cap07.py OK. Próximo: cap. 8 (contínuas).
- Cap. 8 (contínuas) pronto; conferencia/cap08.py OK. Macro \Normal (mathcal N) adicionada; \N é naturais. Próximo: cap. 9 (conjuntas).
- Cap. 9 (conjuntas) pronto; conferencia/cap09.py OK. Próximo: cap. 10 (limites: LGN, TCL).
- Cap. 10 (limites) pronto; conferencia/cap10.py OK. Próximo: cap. 11 (simulação), depois \part{Inferência} antes do 12.
- Cap. 11 (simulação) pronto; conferencia/cap11.py OK. Desktop: Probabilidade_Estatistica_previa_caps0-10.pdf (prévias antigas 0-2 e 0-4 ainda lá). Próximo: \part{Inferência} + cap. 12 (estimadores).
- Cap. 12 (estimadores) pronto, com \part{Inferência} antes; conferencia/cap12.py OK. Próximo: cap. 13 (verossimilhança).
- Cap. 13 (verossimilhança) pronto; conferencia/cap13.py OK.
- Cap. 14 (intervalos) pronto; conferencia/cap14.py OK.
- Cap. 15 (testes) pronto; conferencia/cap15.py OK.
- Cap. 16 (testes A/B) pronto; dados/ab.csv gerado em preparar/dados.py; conferencia/cap16.py OK.
- Cap. 17 (bayes) pronto; conferencia/cap17.py OK. Próximo: \part{Modelos} + cap. 18 (regressão).
- Cap. 18 (regressão simples) pronto, com \part{Modelos}; lib.rs ganhou resolver e minimos_quadrados; conferencia/cap18.py OK.
- Cap. 19 (regressão múltipla) pronto; dados/diabetes_completo.csv; conferencia/cap19.py OK.
- Cap. 20 (logística) pronto; conferencia/cap20.py OK.
- Cap. 21 (validação) pronto; dados cap21_treino/teste.csv gerados pelo cap21_grau.py; conferencia/cap21.py OK.
- Cap. 22 (armadilhas) pronto; conferencia/cap22.py OK. Próximo: apêndices A (Python/Rust) e B (respostas).
- Apêndices A (instalação Python/Rust, lib.rs, como rodar) e B (respostas de todos os exercícios, números conferidos
  em Python) prontos. \appendix inserido em livro.tex.
## LIVRO COMPLETO (2026-12-26): 22 capítulos + 2 apêndices, 256 páginas, compila sem erros nem Overfull.
- Todos os conferencia/cap*.py dão OK; rodar.sh completo ok (4 avisos LONGA antigos, de 87–92 caracteres, em
  _estilo.py, cap18_previsao.py, cap12_vies.rs e cap12_amostral.rs; as listagens cabem na página).
- PDF final no Desktop: Probabilidade_e_Estatistica_do_Zero.pdf (as prévias antigas caps0-2/0-4/0-10 continuam lá).
- Não foi enviado ao GitHub (só a pedido).
