# Divisão do território de Tombólia
# ---------------------------------------------------------------------------
# Objetivo : encontrar a seção k em que a soma das k primeiras é igual à soma
#            das demais. É garantido que essa divisão existe.
# Entrada  : a quantidade N (1 a 1000) e, na linha seguinte, N inteiros
#            positivos.
# Saída    : a posição k, contando a partir de 1.
# Exemplo  : Entrada:
#            4
#            5 3 2 10
#            Saída:
#            3

n = int(input())
secoes = list(map(int, input().split()))

total = sum(secoes)
acumulado = 0

for k in range(n):
    acumulado += secoes[k]

    # Metade do total antes do corte, metade depois
    if acumulado * 2 == total:
        print(k + 1)
        break
