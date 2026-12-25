cd projeto/dados
head -1 heart.csv | tr ',' '\n' | cat -n
cut -d, -f2 heart.csv | sort | uniq -c
cut -d, -f12 heart.csv | tail -n +2 | sort | uniq -c
cut -d, -f5 heart.csv | grep -c '^0$'
awk -F, 'NR > 1 && $5 == 0 { n[$12]++ } END { for (k in n) print k, n[k] }' heart.csv | sort
awk -F, 'NR > 1 { soma += $1; n++ } END { printf "idade média: %.2f\n", soma / n }' heart.csv
sort -t, -k1,1n heart.csv | head -3
tail -n +2 heart.csv | sort -t, -k8,8nr | head -3 | cut -d, -f1,2,8
cut -d, -f3 heart.csv | tail -n +2 | sort | uniq -c | sort -rn
