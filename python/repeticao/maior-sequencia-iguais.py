# Maior sequência de valores iguais
# ---------------------------------------------------------------------------
# Objetivo : encontrar o comprimento da maior sequência CONSECUTIVA de valores
#            iguais (não é a quantidade total de repetições).
# Entrada  : a quantidade N (1 a 10000) e depois N inteiros, um por linha.
# Saída    : o comprimento da maior sequência.
# Exemplo  : Entrada:
#            5
#            7
#            7
#            3
#            7
#            7
#            Saída:
#            2

quantidade = int(input())

anterior = int(input())
atual = 1
maior = 1

for i in range(quantidade - 1):
    valor = int(input())

    if valor == anterior:
        atual += 1
    else:
        atual = 1  # uma nova sequência começa aqui

    if atual > maior:
        maior = atual

    anterior = valor

print(maior)
