sed 's/pedra/PEDRA/' poema.txt
sed 's/pedra/PEDRA/g' poema.txt | head -2
sed -n '2,3p' poema.txt
sed '/^tinha/d' poema.txt
cp poema.txt copia.txt
sed -i '' 's/caminho/trilho/g' copia.txt
cat copia.txt
sed -i 's/trilho/estrada/g' copia.txt
ls copia*
rm copia*
