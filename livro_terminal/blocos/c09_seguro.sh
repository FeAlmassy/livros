cat seguro.sh
chmod +x seguro.sh
./seguro.sh
echo $?
sed 's/^set -euo pipefail$/# (sem set -e)/' seguro.sh > inseguro.sh
chmod +x inseguro.sh
./inseguro.sh
echo $?
rm inseguro.sh
