echo "primeira" > saida.txt
echo "segunda" >> saida.txt
cat saida.txt
ls poema.txt nao_existe > lista.txt
cat lista.txt
ls poema.txt nao_existe > lista.txt 2> erros.txt
cat erros.txt
ls poema.txt nao_existe > tudo.txt 2>&1
cat tudo.txt
ls nao_existe 2> /dev/null
echo $?
wc -l < poema.txt
rm saida.txt lista.txt erros.txt tudo.txt
