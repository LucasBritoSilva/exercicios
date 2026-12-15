# Padrão da paisagem
# ---------------------------------------------------------------------------
# Objetivo : verificar se as alturas alternam estritamente entre subidas e
#            descidas. Alturas vizinhas iguais invalidam o padrão.
# Entrada  : a quantidade N (2 a 100) e, na linha seguinte, as N alturas.
# Saída    : 1 se o padrão for válido, 0 caso contrário.
# Exemplo  : Entrada:
#            3
#            1 4 -2
#            Saída:
#            1

n = int(input())
alturas = list(map(int, input().split()))

valido = 1

for i in range(1, n):
    diferenca = alturas[i] - alturas[i - 1]

    if diferenca == 0:
        valido = 0
    elif i > 1:
        diferenca_anterior = alturas[i - 1] - alturas[i - 2]

        # Produto positivo: duas subidas ou duas descidas seguidas
        if diferenca * diferenca_anterior > 0:
            valido = 0

print(valido)
