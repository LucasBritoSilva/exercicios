# Cadastro de CPF com formatação
# ---------------------------------------------------------------------------
# Objetivo : aceitar um CPF digitado com pontos, traços e espaços, retirar
#            esses caracteres e só então validar os 11 números.
# Entrada  : o CPF.
# Saída    : o CPF só com números ou o pedido para digitar corretamente.
# Exemplo  : Entrada:
#             123.456.789 - 01
#            Saída:
#            12345678901

cpf = input("Insira seu CPF: ")

cpf = cpf.replace(".", "").replace("-", "").replace(" ", "")

if len(cpf) == 11 and cpf.isdigit():
    print(cpf)
else:
    print("Digite seu CPF corretamente e digite apenas números")
