#!/bin/bash
# Roda todos os exemplos (ou só os que casam com o padrão: bash ferramentas/rodar.sh cap02) e grava as saídas.
# Python primeiro (ele grava os CSVs que o Rust lê). Tudo roda de dentro de codigo/.
set -e
cd "$(dirname "$0")/../codigo"
padrao="${1:-}"
PY=../.venv/bin/python
$PY preparar/dados.py && $PY preparar/figuras.py
for f in python/*${padrao}*.py; do
  [ -e "$f" ] || continue
  n=$(basename "$f" .py)
  case "$n" in _*) continue;; esac   # _estilo.py é módulo, não exemplo
  MPLBACKEND=Agg PYTHONHASHSEED=0 $PY "$f" > "saida/$n.py.txt" 2>&1 || { echo "FALHOU: $f"; cat "saida/$n.py.txt"; exit 1; }
done
(cd rust && cargo build -q --release 2>&1)
for f in rust/src/bin/*${padrao}*.rs; do
  [ -e "$f" ] || continue
  n=$(basename "$f" .rs)
  rust/target/release/$n > "saida/$n.rs.txt" 2>&1 || { echo "FALHOU: $f"; cat "saida/$n.rs.txt"; exit 1; }
done
# linhas largas demais: 86 caracteres em largura total; 46 nas caixas lado a lado (\\compararlado)
$PY - "$padrao" <<'PYEOF'
import glob, re, sys
p = sys.argv[1]
lado = set()
for tex in glob.glob("../capitulos/*.tex"):
    lado |= set(re.findall(r"\\compararlado\{([^}]+)\}", open(tex).read()))
for f in glob.glob(f"python/*{p}*.py") + glob.glob(f"rust/src/bin/*{p}*.rs") + glob.glob(f"saida/*{p}*.txt"):
    nome = f.split("/")[-1].split(".")[0]
    lim = 46 if nome in lado else 86
    for i, l in enumerate(open(f).read().splitlines(), 1):
        if len(l) > lim:
            print(f"LONGA ({len(l)} > {lim}): {f}:{i}")
PYEOF
echo "rodar.sh: ok"
