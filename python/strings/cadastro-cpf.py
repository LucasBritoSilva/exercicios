# Cadastro de CPF
# ---------------------------------------------------------------------------
# Objetivo : aceitar um CPF digitado apenas com números e com 11 caracteres.
# Entrada  : o CPF.
# Saída    : o CPF aceito ou o pedido para digitar corretamente.
# Exemplo  : Entrada:
#            12345678901
#            Saída:
#            12345678901

cpf = input("Insira seu CPF (digite apenas números): ")

if len(cpf) == 11 and cpf.isdigit():
    print(cpf)
else:
    print("Digite seu CPF corretamente e digite apenas números")
