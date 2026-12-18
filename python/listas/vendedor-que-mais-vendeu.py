# Vendedor que mais vendeu
# ---------------------------------------------------------------------------
# Objetivo : descobrir qual vendedor vendeu mais unidades. Cada lista interna
#            guarda as quantidades vendidas por um vendedor; como não há nomes,
#            eles são numerados.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o total de cada vendedor e quem vendeu mais.
# Exemplo  : Saída:
#            Vendedor 1: 1599 unidades
#            Vendedor 2: 1714 unidades
#            Vendedor 2 vendeu mais

vendas = [
    [
        10, 20, 100, 80, 90, 100, 20, 30, 44, 55, 33, 34, 100, 90, 80, 39,
        87, 45, 50, 50, 50, 50, 40, 30, 3, 93, 39, 49, 88,
    ],
    [
        100, 1, 1, 4, 5, 90, 100, 20, 4, 5, 100, 100, 100, 100, 100, 93, 20,
        15, 40, 90, 90, 90, 90, 90, 90, 33, 22, 44, 43, 34,
    ],
]

totais = []

for vendas_do_vendedor in vendas:
    totais.append(sum(vendas_do_vendedor))

for posicao in range(len(totais)):
    print(f"Vendedor {posicao + 1}: {totais[posicao]} unidades")

melhor = totais.index(max(totais))

print(f"Vendedor {melhor + 1} vendeu mais")
