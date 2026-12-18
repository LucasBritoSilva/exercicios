# Usuário e senha diferentes
# ---------------------------------------------------------------------------
# Objetivo : ler o nome de usuário e a senha, sem aceitar uma senha igual ao
#            nome.
# Entrada  : o usuário e a senha, um por linha, repetidos até serem diferentes.
# Saída    : a mensagem de erro a cada tentativa inválida e a confirmação do
#            cadastro.
# Exemplo  : Entrada:
#            maria
#            maria
#            maria
#            azul123
#            Saída:
#            A senha não pode ser igual ao nome de usuário
#            Cadastro realizado

usuario = input("Usuário: ")
senha = input("Senha: ")

while usuario == senha:
    print("A senha não pode ser igual ao nome de usuário")
    usuario = input("Usuário: ")
    senha = input("Senha: ")

print("Cadastro realizado")
