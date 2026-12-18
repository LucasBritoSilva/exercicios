# Registro de hóspedes de um hotel
# ---------------------------------------------------------------------------
# Objetivo : perguntar quantas pessoas ficarão no quarto (1 a 4) e, com um laço
#            for, registrar o nome e o CPF de cada uma em uma lista.
# Entrada  : a quantidade de pessoas e, para cada uma, o CPF e o nome, um por
#            linha.
# Saída    : a lista do quarto, em que cada item tem o nome e o CPF.
# Exemplo  : Entrada:
#            2
#            00000000000
#            João
#            11111111111
#            Julia
#            Saída:
#            [['João', 'cpf:00000000000'], ['Julia', 'cpf:11111111111']]

quantidade = int(input("Quantas pessoas ficarão no quarto (1 a 4)? "))
quarto = []

for pessoa in range(1, quantidade + 1):
    cpf = input(f"CPF da pessoa {pessoa}: ")
    nome = input(f"Nome da pessoa {pessoa}: ")
    quarto.append([nome, f"cpf:{cpf}"])

print(quarto)
