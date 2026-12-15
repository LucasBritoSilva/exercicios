# Costa da Nlogônia
# ---------------------------------------------------------------------------
# Objetivo : contar as células de terra que pertencem à costa, ou seja, que
#            tocam água em pelo menos um dos quatro lados (sem diagonais). Tudo
#            que está fora do mapa é água. Cada célula é contada uma única vez.
# Entrada  : M e N (1 a 1000) e M linhas com N caracteres: "." é água e "#" é
#            terra.
# Saída    : a quantidade de células na costa.
# Exemplo  : Entrada:
#            5 5
#            .....
#            ..#..
#            .###.
#            ..#..
#            .....
#            Saída:
#            4

m, n = map(int, input().split())
mapa = [input() for i in range(m)]

costa = 0

for i in range(m):
    for j in range(n):
        if mapa[i][j] == "#":
            # A borda é testada primeiro, o que evita índices fora do mapa
            if (
                i == 0 or mapa[i - 1][j] == "."
                or i == m - 1 or mapa[i + 1][j] == "."
                or j == 0 or mapa[i][j - 1] == "."
                or j == n - 1 or mapa[i][j + 1] == "."
            ):
                costa += 1

print(costa)
