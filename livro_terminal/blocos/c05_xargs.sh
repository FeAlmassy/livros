find projeto -name "*.rs" | xargs wc -l
find projeto -name "*.rs" -print0 | xargs -0 grep -l main
echo poema.txt | xargs -I{} cp {} {}.bak
ls *.bak
rm poema.txt.bak
ls projeto/src | tee lista.txt | wc -l
cat lista.txt
rm lista.txt
