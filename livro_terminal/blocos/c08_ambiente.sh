echo $HOME
echo $USER $SHELL
nome="Maria"
echo "Olá, $nome"
echo 'Olá, $nome'
zsh -c 'echo "no filho: [$nome]"'
export nome
zsh -c 'echo "no filho: [$nome]"'
echo $PATH
echo $PATH | tr ':' '\n'
which ls cargo python3
type -a python3
export PATH="/opt/homebrew/opt/rustup/bin:$PATH"
which cargo
alias ll='ls -lh'
ll poema.txt
alias ll
unalias ll
echo ~
echo {1..5}
echo arquivo{A,B,C}.txt
echo $((7 * 6))
echo "hoje é $(date +%d/%m/%Y)"
