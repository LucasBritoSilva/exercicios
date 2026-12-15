# Jornada nas estrelas: roubo de carneiros
# ---------------------------------------------------------------------------
# Objetivo : simular a viagem entre sítios, começando no primeiro. Em cada
#            visita um carneiro é roubado (se houver). Se a quantidade ANTES do
#            roubo era ímpar, o personagem avança; se era par, volta. A viagem
#            termina quando ele sai dos limites.
# Entrada  : a quantidade de sítios N (1 a 100) e, na linha seguinte, os N
#            números de carneiros.
# Saída    : quantidade de sítios atacados e total de carneiros restantes.
# Exemplo  : Entrada:
#            8
#            1 3 5 7 11 13 17 19
#            Saída:
#            8 68

n = int(input())
carneiros = list(map(int, input().split()))

visitados = [False] * n  # cada sítio conta uma única vez
posicao = 0

while 0 <= posicao < n:
    antes = carneiros[posicao]  # a paridade é avaliada antes do roubo
    visitados[posicao] = True

    if carneiros[posicao] > 0:
        carneiros[posicao] -= 1

    if antes % 2 == 1:
        posicao += 1
    else:
        posicao -= 1

print(visitados.count(True), sum(carneiros))
