echo $$
ps -o pid,ppid,stat,command -p $$
sleep 30 &
jobs
ps -o pid,stat,etime,command -p $!
kill $!
sleep 0.2; jobs
true; echo $?
false; echo $?
ls nao_existe && echo "deu certo" || echo "deu errado"
kill -l
