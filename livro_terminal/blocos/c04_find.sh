find projeto -name "*.rs"
find projeto -type d
find projeto -type f -size +10k
touch novo.txt
find . -name "*.txt" -newer projeto/README.md
rm novo.txt
find projeto -type f -exec wc -l {} +
du -sh projeto
du -h -d 1 projeto
df -h / | head -2
stat -f "%N: %z bytes, modificado em %Sm" poema.txt
