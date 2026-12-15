# Transformação circular de strings
# ---------------------------------------------------------------------------
# Objetivo : contar o mínimo de operações para transformar a string A na B,
#            sabendo que cada operação avança uma letra (depois de z vem a).
# Entrada  : a quantidade de casos T e, para cada caso, as strings A e B na
#            mesma linha (mesmo tamanho, letras minúsculas).
# Saída    : um inteiro por caso.
# Exemplo  : Entrada:
#            1
#            ab bd
#            Saída:
#            3

t = int(input())

for caso in range(t):
    origem, destino = input().split()
    operacoes = 0

    for i in range(len(origem)):
        # O % 26 trata a volta de z para a
        operacoes += (ord(destino[i]) - ord(origem[i])) % 26

    print(operacoes)
