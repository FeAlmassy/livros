mkdir -p "minha pasta"
arquivo="minha pasta"
ls -d $arquivo
bash -c 'arquivo="minha pasta"; ls -d $arquivo'
bash -c 'arquivo="minha pasta"; ls -d "$arquivo"'
rmdir "minha pasta"
PASTA=""
echo rm -rf "$PASTA"/*
echo rm -rf "${PASTA:?}"/*
echo $?
bash -c 'set -u; echo "$NAO_DEFINIDA"'
